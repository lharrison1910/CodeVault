CREATE VIRTUAL TABLE IF NOT EXISTS documents_fts USING fts5(
    slug UNINDEXED,
    title,
    body_text,
    tokenize='porter unicode61'
)