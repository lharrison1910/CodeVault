from pathlib import Path
from contextlib import closing
import sqlite3
import json

from models.ParsedDocuments import ParsedDocument


class Repo:
    """
    Repository class for database operations on documents.

    Provides methods to interact with the SQLite database containing
    parsed Markdown documents, including retrieval, insertion, and
    compressed HTML storage.

    Attributes:
        db_path: Path to the SQLite database file
        name: The database filename without extension
    """

    def __init__(self, db_path):
        """
        Initialize the repository with a database path.

        Params:
            db_path: Path or str -> path to the SQLite database file
        """
        self.db_path = Path(db_path).resolve()
        self.name = self.db_path.stem

    def get_connection(self):
        """
        Create a new database connection.

        Returns:
            sqlite3.Connection -> a new SQLite database connection
        """
        return sqlite3.connect(self.db_path)

    def get(self):
        """
        Retrieve all documents from the database.

        Returns:
            list[dict] -> list of documents with id and title fields
        """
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

    def get_with_id(self, id: int):
        """
        Retrieve a specific document by its ID.

        Params:
            id: int -> the document's unique identifier

        Returns:
            dict | None -> a document dict with id, title, and compressed_html,
                          or None if not found
        """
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
        """
        Insert a new document into the database and index it for full-text search.

        Params:
            document: ParsedDocument -> the parsed document to store

        Returns:
            int -> the auto-generated ID of the inserted document
        """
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

                conn.execute(
                    """
                    INSERT INTO documents_fts (slug, title, body_text)
                    VALUES (?, ?, ?)
                    """,
                    (str(document_id), document.title, document.body_text)
                )

                payload = json.dumps({
                    "event_type": "document.created",
                    "library": self.name,
                    "document_id": document_id,
                    "title": document.title,
                })

                conn.execute(
                    """
                    INSERT INTO outbox (payload, status)
                    VALUES (?, 'pending')
                    """,
                    (payload,)
                )

            return document_id

    def search(self, query: str) -> list[dict]:
        """
        Search documents using full-text search.

        Params:
            query: str -> FTS5 query string

        Returns:
            list[dict] -> matched documents with id, title, and a text snippet
        """
        with closing(self.get_connection()) as conn:
            cursor = conn.execute(
                """
                SELECT slug, title,
                       snippet(documents_fts, 2, '<mark>', '</mark>', '...', 20)
                FROM documents_fts
                WHERE documents_fts MATCH ?
                ORDER BY rank
                """,
                (query,)
            )

            rows = cursor.fetchall()

            return [
                {
                    "id": int(row[0]),
                    "title": row[1],
                    "snippet": row[2]
                }
                for row in rows
            ]
