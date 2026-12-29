from repository.Repo import Repo


def search(db: Repo, query: str) -> list[dict]:
    """
    Run a full-text search against a document database.

    Params:
        db: Repo -> the database repository to search
        query: str -> FTS5 query string

    Returns:
        list[dict] -> matched documents with id, title, and snippet fields

    Raises:
        ValueError: If the query is empty or whitespace-only
        RuntimeError: If the FTS query is malformed
    """
    query = query.strip()

    if not query:
        raise ValueError("Search query must not be empty")

    try:
        return db.search(query)
    except Exception as e:
        raise RuntimeError(f"Search failed: {e}") from e
