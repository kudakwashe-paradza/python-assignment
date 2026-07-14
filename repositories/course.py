from database import get_connection
def add_course(name,code,duration,cost,description):
        with get_connection() as connection:
            connection.execute('INSERT INTO courses (name,code,duration,cost,description) VALUES (?,?,?,?,?)',
                                (name,code,duration,cost,description),
                                )





def get_courses():
    with get_connection() as connection:
        return connection.execute('SELECT * FROM courses').fetchall()



def get_course(course_id):
    with get_connection() as connection:
        return connection.execute('SELECT * FROM courses WHERE id = ?',(course_id,)).fetchall()







def update_course(course_id,name,code,duration,cost,description):
    with get_connection() as connection:
        connection.execute(
            'UPDATE courses SET name = ?,code = ? ,duration = ? ,cost = ? , description = ?  WHERE  id = ? ', (name,code,duration,cost,description,course_id),
            )



def delete_course(course_id):
    with get_connection() as connection:
        connection.execute(
        'DELETE FROM courses WHERE id = ?',(course_id,)
            )