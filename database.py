import sqlite3
from contextlib import contextmanager

sqlite_file_name="school.db"

@contextmanager
def get_connection():
    connection=sqlite3.connect(sqlite_file_name)
    connection.row_factory=sqlite3.Row # it allows one to access columns by their name instead of just index numbers.
    try:
        yield connection
        connection.commit() ## Saves the changes after the 'with' block finish successfully
    finally:
        connection.close()












            














