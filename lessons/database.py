# Базы данных и SQLite

import sqlite3

def create_tables(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT,
            age INTEGER,
            city TEXT
        ) 
        """)

# CRUD - Create=INSERT, Read=SELECT, Update, Delete
def add_student(connection, name, age, city):
    print(f"внутри add student {name}, {age}, {city}")
# добавим данные
    connection.execute("""
    INSERT INTO students (name, age, city) VALUES
    (?, ?, ?)
    """, (name, age, city)
    )

    # connection.execute("""
    #     INSERT INTO students (name, age, city) VALUES
    #     ('Suzy', 25, 'Bishkek')
    #     """)

    # connection.commit()

def get_all_students(connection):
    # to_result = connection.execute(
    #     "SELECT * FROM students"
    # ).fetchall()  # список кортежей:

    to_return = connection.execute("""
    SELECT name, id FROM students
    """).fetchall()
    return to_return

def get_student(connection, student_id):
    to_return = connection.execute("""
    SELECT * FROM students WHERE id = ?
    """, (student_id,)
    ).fetchone()
    return to_return

def get_student_name(connection, name):
    to_return = connection.execute("""
    SELECT name FROM students WHERE name = ?
    """, (name,)
    ).fetchall()
    return to_return

def delete_student(connection, student_id):
    connection.execute("""
    DELETE FROM students WHERE id = ?
    """, (student_id,)
    )
    connection.commit()

def update_student(connection,
                   student_id,
                   name,
                   age,
                   city
):
    connection.execute("""
    UPDATE students 
    SET name = ?, age = ?, city = ? 
    WHERE id = ?
    """, (name, age, city, student_id))
    connection.commit()


if __name__ == '__main__':
    # connect() - открывает соединение (connection) с базой данных;
    conn = sqlite3.connect("database.db") # расширение - db, sqlite3, (txt), (py)
    # для начала нужно создать таблицу
    create_tables(conn)

    add_student(conn, name="Monia", age=18, city="Bishkek")
    add_student(conn, name="Suzy", age=25, city="Bishkek")
    add_student(conn, name="Zalkar", age=25, city="karakol")
    add_student(conn, name="Damir", age=40, city="Kara-Balta")
    add_student(conn, name="Darim", age=20, city="Karakol")

    # получение данных:
    result = get_all_students(conn)
    print(result)
    for row in result:
        print(row) # кортеж можно распаковать:

    my_student = get_student(conn, 2)
    print(my_student)


    my_students = get_student_name(conn,
    name= "Zalkar"
    )
    print(my_students)

    # удаленные данные
    print("=== удаление ===")
    delete_student(conn, 1)
    result = get_all_students(conn)
    print(result)


    # изменение данных
    update_student(conn, student_id=2, name="Ramon", age=37, city="Bishkek" )
    my_student = get_student(conn, 2)
    print(my_student)

    conn.close()


#CREATE TABLE - SQL-запрос создание таблицы
#INSERT INTO - введение данных
# IF NOT EXISTS - спасает от повторного создания таблицы