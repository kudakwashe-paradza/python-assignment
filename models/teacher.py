from database import get_connection
def create_table():
        with get_connection()as connection:
            connection.execute(
        '''CREATE TABLE IF NOT EXISTS teachers(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        programming_language TEXT NOT NULL,
        experience_years INTEGER NOT NULL,
        github_username TEXT NOT NULL)
        ''')