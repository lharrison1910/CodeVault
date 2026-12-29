import asyncio
import json
import logging
import os
import sqlite3
from contextlib import closing
from pathlib import Path

import httpx

from services.database import DatabaseRegistry

logger = logging.getLogger(__name__)

POLL_INTERVAL = int(os.getenv("OUTBOX_POLL_INTERVAL", "10"))
WEBHOOK_URL = os.getenv("OUTBOX_WEBHOOK_URL")
REMOTE_SYNC_URL = os.getenv("OUTBOX_REMOTE_SYNC_URL")


def _fetch_pending(db_path: Path) -> list[tuple]:
    with closing(sqlite3.connect(db_path)) as conn:
        return conn.execute(
            "SELECT id, payload, attempts, max_attempts FROM outbox WHERE status = 'pending'"
        ).fetchall()


def _mark_delivered(db_path: Path, row_id: int) -> None:
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute(
                "UPDATE outbox SET status = 'delivered', last_error = NULL WHERE id = ?",
                (row_id,),
            )


def _mark_failed(db_path: Path, row_id: int, attempts: int, max_attempts: int, error: str) -> None:
    new_status = "failed" if attempts >= max_attempts else "pending"
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            conn.execute(
                "UPDATE outbox SET attempts = ?, status = ?, last_error = ? WHERE id = ?",
                (attempts, new_status, error, row_id),
            )


async def _deliver(client: httpx.AsyncClient, payload: dict) -> None:
    if WEBHOOK_URL:
        response = await client.post(WEBHOOK_URL, json=payload)
        response.raise_for_status()

    if REMOTE_SYNC_URL:
        response = await client.post(REMOTE_SYNC_URL, json=payload)
        response.raise_for_status()


async def _process_library(db_path: Path) -> None:
    loop = asyncio.get_running_loop()
    rows = await loop.run_in_executor(None, _fetch_pending, db_path)

    async with httpx.AsyncClient(timeout=10) as client:
        for row_id, payload_text, attempts, max_attempts in rows:
            try:
                payload = json.loads(payload_text)
                await _deliver(client, payload)
                await loop.run_in_executor(None, _mark_delivered, db_path, row_id)
            except Exception as exc:
                new_attempts = attempts + 1
                await loop.run_in_executor(
                    None, _mark_failed, db_path, row_id, new_attempts, max_attempts, str(exc)
                )
                logger.warning("Outbox delivery failed for row %d in %s: %s", row_id, db_path.name, exc)


async def run(registry: DatabaseRegistry) -> None:
    """Background loop — polls all library DBs every POLL_INTERVAL seconds."""
    if not WEBHOOK_URL and not REMOTE_SYNC_URL:
        logger.info(
            "Outbox worker: no OUTBOX_WEBHOOK_URL or OUTBOX_REMOTE_SYNC_URL set — worker idle"
        )

    while True:
        for repo in registry.databases.values():
            try:
                await _process_library(repo.db_path)
            except Exception as exc:
                logger.error("Outbox worker error for library '%s': %s", repo.name, exc)

        await asyncio.sleep(POLL_INTERVAL)
