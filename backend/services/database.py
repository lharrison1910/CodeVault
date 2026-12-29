import sqlite3
from repository.Repo import Repo
from pathlib import Path
import re


def initialise(db_path: Path):
    """
    Initialize a new database with the required schema.

    Creates the documents table and Full-Text Search (FTS) structures
    by executing SQL schema files.

    Params:
        db_path: Path -> the path where the database will be created
    """
    BASE_DIR = Path(__file__).resolve().parent.parent

    document_schema_path = BASE_DIR / "sql" / "create_document_table.sql"
    fts_schema_path = BASE_DIR / "sql" / "create_fts.sql"
    outbox_schema_path = BASE_DIR / "sql" / "create_outbox.sql"

    with open(document_schema_path, "r", encoding="utf-8") as f:
        document_schema = f.read()

    with open(fts_schema_path, "r", encoding="utf-8") as f:
        fts_schema = f.read()

    with open(outbox_schema_path, "r", encoding="utf-8") as f:
        outbox_schema = f.read()

    with sqlite3.connect(db_path) as conn:
        conn.executescript(document_schema)
        conn.executescript(fts_schema)
        conn.executescript(outbox_schema)


class DatabaseRegistry:
    """
    Manages multiple database repositories.

    Handles registration, creation, and lookup of database instances.
    Maintains a registry of Repo objects for efficient database access.

    Attributes:
        databases: dict mapping database names to Repo instances
    """

    def __init__(self):
        """Initialize the registry with an empty databases dictionary."""
        self.databases: dict[str, Repo] = {}
        self.database_dir: Path | None = None

    def initialise(self, database_dir: Path):
        """
        Initialize the registry by scanning a directory for existing databases.

        Params:
            database_dir: Path -> directory containing .db files
        """
        self.database_dir = Path(database_dir)

        self.database_dir.mkdir(parents=True, exist_ok=True)

        for db_file in self.database_dir.glob("*.db"):
            self.register(db_file)

    def register(self, db_path: Path):
        """
        Register an existing database with the registry.

        Params:
            db_path: Path -> the path to the database file
        """
        db_path = Path(db_path).resolve()

        name = db_path.stem

        self.databases[name] = Repo(db_path)

        print(f"Registered database: {name}")

    def create(self, name: str) -> Repo:
        """
        Create a new database and register it.

        Params:
            name: str -> the name for the new database

        Returns:
            Repo: the newly created database repository

        Raises:
            RuntimeError: If registry hasn't been initialized
            ValueError: If name is invalid or already exists
        """
        if self.database_dir is None:
            raise RuntimeError(
                "Database registry has not been initialised"
            )

        if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
            raise ValueError("Invalid database name")

        if name in self.databases:
            raise ValueError(
                f"Database '{name}' already exists"
            )

        db_path = self.database_dir / f"{name}.db"

        try:
            with open(db_path, "xb"):
                pass
        except FileExistsError:
            raise ValueError(
                f"Database '{name}' already exists"
            )

        try:
            initialise(db_path)

            self.register(db_path)

        except Exception:
            db_path.unlink(missing_ok=True)
            raise

        return self.get(name)

    def get(self, name: str) -> Repo:
        """
        Retrieve a registered database by name.

        Params:
            name: str -> the database name

        Returns:
            Repo: the database repository

        Raises:
            KeyError: If the database is not found
        """
        if name not in self.databases:
            raise KeyError(f"Database '{name}' not found")

        return self.databases[name]

    def list_databases(self) -> list[str]:
        """
        List all registered database names.

        Returns:
            list[str]: list of database names
        """
        return list(self.databases.keys())


# Global registry instance
registry = DatabaseRegistry()
