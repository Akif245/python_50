import sqlite3
db = sqlite3.connect("books-collection.db")

cursor = db.cursor()
# cursor.execute("CREATE TABLE books (id INTEGER PRIMARY KEY, title varchar(250) NOT NULL UNIQUE, author varchar(250) NOT NULL, rating FLOAT NOT NULL)")
# cursor.execute("INSERT INTO books VALUES(2, 'Lord of the Rings', 'J. R. R. Tolkien', '9.3')")
# cursor.execute("INSERT INTO books VALUES(3, 'The Wizard of Oz', 'L. Frank Baum', '9.3')")
# cursor.execute("INSERT INTO books VALUES(4, 'The Hobbit', 'J. R. R. Tolkien', '9.3')")
# cursor.execute("INSERT INTO books VALUES(5, 'The Catcher in the Rye', 'J. D. Salinger', '9.3')")
# cursor.execute("INSERT INTO books VALUES(6, 'The Great Gatsby', 'F. Scott Fitzgerald', '9.3')")
# cursor.execute("INSERT INTO books VALUES(11, 'The Great Gatsby', 'F. Scott Fitzgerald', '9.3')")
# cursor.execute("INSERT INTO books VALUES(22, 'The Great Gatsby', 'F. Scott Fitzgerald', '9.3')")
# cursor.execute("INSERT OR IGNORE INTO books VALUES(44, 'The Great Gatsby', 'F. Scott Fitzgerald', '9.3')")
# cursor.execute("INSERT OR IGNORE INTO books VALUES(55, 'The Great Gatsby', 'F. Scott Fitzgerald', '9.3')")
# cursor.execute("INSERT OR IGNORE INTO books VALUES(66, 'The Great Gatsby', 'F. Scott Fitzgerald', '9.3')")
# cursor.execute("INSERT OR IGNORE INTO books VALUES(01, 'akif', 'F. Scott Fitzgerald', '9.3')")
cursor.execute("INSERT OR IGNORE INTO books VALUES(101, 'Akif Story 1', 'F. Scott Fitzgerald', '9.1')")
cursor.execute("INSERT OR IGNORE INTO books VALUES(102, 'Akif Story 2', 'F. Scott Fitzgerald', '9.2')")
cursor.execute("INSERT OR IGNORE INTO books VALUES(103, 'Akif Story 3', 'F. Scott Fitzgerald', '9.3')")



db.commit()