import sqlite3
from repository.Repo import Repo
from pathlib import Path
import re

def initialise(db_path: Path):

    BASE_DIR = Path(__file__).resolve().parent.parent

    document_schema_path = BASE_DIR / "sql" / "create_document_table.sql"
    fts_schema_path = BASE_DIR / "sql" / "create_fts.sql"

    with open(document_schema_path, "r", encoding="utf-8") as f:
        document_schema = f.read()

    with open(fts_schema_path, "r", encoding="utf-8") as f:
        fts_schema = f.read()

    with sqlite3.connect(db_path) as conn:
        conn.executescript(document_schema)
        conn.executescript(fts_schema)

class DatabaseRegistry:
    def __init__(self):
        self.databases: dict[str, Repo] = {}

    def initialise(self, database_dir: Path):
        database_dir = Path(database_dir)

        database_dir.mkdir(parents=True, exist_ok=True)

        for db_file in database_dir.glob("*.db"):
            self.register(db_file)
            
    def register(self, db_path: Path):
        db_path = Path(db_path).resolve()

        name = db_path.stem

        self.databases[name] = Repo(db_path)

        print(f"Registered database: {name}")

    def create(self, name: str) -> Repo:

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
        if name not in self.databases:
            raise KeyError(f"Database '{name}' not found")

        return self.databases[name]

    def list_databases(self):
        return list(self.databases.keys())

registry = DatabaseRegistry()