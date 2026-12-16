import sqlite3

from backend.models.ParsedDocuments import ParsedDocument


def initialise():

    with open("schema.sql", "r", encoding="utf-8") as f:
        schema = f.read()
    
    with sqlite3.connect('./backend/db/react.db') as conn:
        conn.executescript(schema)


conn = sqlite3.connect("./backend/db/react.db")
cursor = conn.cursor()

def get():
    pass

def get_with_id():
    pass

def post(document: ParsedDocument):

    cursor.execute(
        """
        INSERT INTO documents (
            title,
            compressed_html
        )
        VALUES (?,?)
        """,(
            document.title,
            document.compressed_html
            )
        )
    

def update():
    pass

def delete():
    pass