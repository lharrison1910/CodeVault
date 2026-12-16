import sqlite3

from backend.services.parse import ParsedDocument

class Repo ():
    def __init__(self, name:str):
        self.name = name
        self.conn = sqlite3.connect(f'./backend/{self.name}.db')
        self.cursor = self.conn.cursor()


    def get(self):
        self.cursor.execute(
            """
            SELECT * FROM documents
            """
        )

        rows = self.cursor.fetchall()
        return [
            {
                "id": row[0],
                "title": row[1]
            }
            for row in rows
        ]

    def get_with_id(self, id):
        pass

    def post(self, document:ParsedDocument):
        self.cursor.execute(
            """
            INSERT INTO documents (
                title,
                compressed_html
            )
            VALUES (?,?)
            """,
            (
                document.title,
                document.compressed_html
            )
        )

        self.conn.commit()
        document_id = self.cursor.lastrowid
        self.conn.close()

        return document_id

