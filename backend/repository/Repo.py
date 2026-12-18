from pathlib import Path
from contextlib import closing
import sqlite3

from models.ParsedDocuments import ParsedDocument


class Repo:

    def __init__(self, db_path):
        self.db_path = Path(db_path).resolve()
        self.name = self.db_path.stem

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def get(self):
        with closing(self.get_connection()) as conn:
            cursor = conn.execute(
                """
                SELECT id, title
                FROM documents
                """
            )

            rows = cursor.fetchall()

            return [
                {
                    "id": row[0],
                    "title": row[1]
                }
                for row in rows
            ]

    def get_with_id(self, id):
        with closing(self.get_connection()) as conn:
            cursor = conn.execute(
                """
                SELECT id, title, compressed_html
                FROM documents
                WHERE id = ?
                """,
                (id,)
            )

            row = cursor.fetchone()

            if row is None:
                return None

            return {
                "id": row[0],
                "title": row[1],
                "compressed_html": row[2]
            }

    def post(self, document: ParsedDocument):
        with closing(self.get_connection()) as conn:
            with conn:
                cursor = conn.execute(
                    """
                    INSERT INTO documents (
                        title,
                        compressed_html
                    )
                    VALUES (?, ?)
                    """,
                    (
                        document.title,
                        document.compressed_html
                    )
                )

                document_id = cursor.lastrowid

            return document_id