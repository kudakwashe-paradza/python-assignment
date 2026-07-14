from database import get_connection

def add_teacher(name,email,programming_language,experience_years,github_username):  
    with get_connection() as connection:
        connection.execute('INSERT INTO teachers (name,email,programming_language,experience_years,github_username) VALUES (?,?,?,?,?)',
                    (name,email,programming_language,experience_years,github_username),
                    )



def get_teachers():
    with get_connection() as connection:
        return connection.execute('SELECT * FROM teachers').fetchall()


def get_teacher(teacher_id):
        with get_connection() as connection:
            return connection.execute('SELECT * FROM teachers WHERE id = ?',(teacher_id,)).fetchall()



def update_teacher(teacher_id,name,email,programming_language,experience_years,github_username):
    with get_connection() as connection:
        connection.execute(
        'UPDATE teachers SET name = ?,email = ? ,programming_language = ? ,experience_years = ? , github_username = ?  WHERE  id = ? ', (name,email,programming_language,experience_years,github_username,teacher_id),
        )



def delete_teacher(teacher_id):
    with get_connection() as connection:
        connection.execute(
            'DELETE FROM teachers WHERE id = ?',(teacher_id,)
        )