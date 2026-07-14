from database import get_connection
def create_table(): 
        with get_connection()as connection:       
            connection.execute(
        '''CREATE TABLE IF NOT EXISTS courses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,  
        name TEXT NOT NULL,
        code TEXT NOT NULL,
        duration TEXT NOT NULL,
        cost INTEGER NOT NULL,
        description TEXT NOT NULL
        )'''
        )