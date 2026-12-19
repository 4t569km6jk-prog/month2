import sqlite3

def create_tables(conn):
    conn.execute("""
        CREATE TABLE  IF NOT EXISTS  books (
            id INTEGER PRIMARY KEY,
            name TEXT,
            author TEXT,
            publication_year INTEGER,
            genre TEXT,
            number_of_pages INTEGER,
            number_of_copies INTEGER 
        ) 
        """)

def add_book(connection, name, author, publication_year,
             genre, number_of_pages, number_of_copies):
    connection.execute("""
    INSERT INTO books (name, 
                        author, 
                        publication_year, 
                        genre, 
                        number_of_pages, 
                        number_of_copies) 
                        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, author,
        publication_year,
        genre, number_of_pages,
        number_of_copies)
     )
    connection.commit()

def get_books_by_author(connection, author):
    to_return = connection.execute("""
    SELECT name FROM books WHERE author = ?
    """, (author,)
                       ).fetchall()
    return to_return

def delete_books_by_id(connection, book_id):
    to_delete = connection.execute("""
    DELETE FROM books WHERE id = ?
    """, (book_id,)
                                   )
    connection.commit()


if __name__ == '__main__':
    conn = sqlite3.connect("books.db")
    create_tables(conn)


    add_book(conn, name="Десять негритят",
             author="Агата Кристи", publication_year=1939,
             genre="детектив, психологический триллер",
             number_of_pages=272, number_of_copies=100_000_000)

    add_book(conn, name="Гордость и предупреждение",
             author="Джейн Остин", publication_year=1813,
             genre="любовный роман, классическая литература",
             number_of_pages=432, number_of_copies=20_000_000)

    add_book(conn, name="Шантарам",
             author="Грегори Дэвид Робертс", publication_year=2003,
             genre="приключенческий роман, криминальная проза",
             number_of_pages=944, number_of_copies=7_000_000)

    add_book(conn, name="Дракула",
             author="Брэм Стокер", publication_year=1897,
             genre="готический роман, ужасы",
             number_of_pages=432, number_of_copies=20_000_000)

    add_book(conn, name="P.S. Я люблю тебя",
             author="Сесилия Ахерн", publication_year=2004,
             genre="романтическая драма", number_of_pages=384, number_of_copies=25_000_000)

    add_book(conn, name="Точка зрения всеведущего читателя",
             author="Sing Shong", publication_year=2018,
             genre="фэнтези, приключения, постапокалипсис",
             number_of_pages=25_000, number_of_copies=100_000_000)

    add_book(conn, name="Великий Гэтсби",
             author="Фрэнсис Скотт Фицджеральд", publication_year=1925,
             genre="классическая литература",
             number_of_pages=180, number_of_copies=25_000_000)

    add_book(conn, name="Убийство в Восточном экспрессе",
             author="Агата Кристи", publication_year=1934,
             genre="классический детектив",
             number_of_pages=256, number_of_copies=87_000)

    add_book(conn, name="Убийство Роджера Экройда", author="Агата Кристи",
             publication_year=1926,
             genre="детектив, криминальная литература",
             number_of_pages=312, number_of_copies=55_100)

    add_book(conn, name="Три товарища",
             author="Эрих Мария Ремарк", publication_year=1936,
             genre="романтическая драма, историческая проза",
             number_of_pages=496, number_of_copies=20_000_000)

    result = get_books_by_author(conn, author="Агата Кристи")
    print(result)
    for row in result:
        print(row)


    delete_books_by_id(conn , 5)


    conn.close()
