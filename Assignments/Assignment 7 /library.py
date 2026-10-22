
import sqlite3

# Connect to the database
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Remove the old books table
cursor.execute("DROP TABLE IF EXISTS books")

# Create the books table
cursor.execute("""
CREATE TABLE books (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    year INTEGER,
    genre TEXT,
    copies INTEGER,
    rating INTEGER
)
""")

# Insert one book using a single INSERT statement
cursor.execute("""
INSERT INTO books (title, author, year, genre, copies, rating)
VALUES (?, ?, ?, ?, ?, ?)
""", ("The Hobbit", "J.R.R. Tolkien", 1937, "Fantasy", 4, 5))

# Insert the remaining books using executemany
books = [
    ("Harry Potter", "J.K. Rowling", 1997, "Fantasy", 5, 5),
    ("Pride and Prejudice", "Jane Austen", 1813, "Fiction", 3, 4),
    ("The Great Gatsby", "F. Scott Fitzgerald", 1925, "Fiction", 4, None),
    ("A Brief History of Time", "Stephen Hawking", 1988, "Science", 2, 5),
    ("The Art of War", "Sun Tzu", -500, "History", 3, None),
    ("Murder on the Orient Express", "Agatha Christie", 1934, "Mystery", 2, 4),
    ("To Kill a Mockingbird", "Harper Lee", 1960, "Fiction", 5, 5),
    ("Cosmos", "Carl Sagan", 1980, "Science", 3, 4)
]

cursor.executemany("""
INSERT INTO books (title, author, year, genre, copies, rating)
VALUES (?, ?, ?, ?, ?, ?)
""", books)

conn.commit()

# Books published after 1990
print("\nBooks published after 1990:")
cursor.execute("SELECT title, author FROM books WHERE year > 1990")
for row in cursor.fetchall():
    print(row[0], "-", row[1])

# Fiction books with more than 2 copies (AND)
print("\nFiction books with more than 2 copies:")
cursor.execute("""
SELECT title FROM books
WHERE genre = 'Fiction' AND copies > 2
""")
for row in cursor.fetchall():
    print(row[0])

# Books published before 1900 OR rated 5
print("\nBooks published before 1900 OR rated 5:")
cursor.execute("""
SELECT title FROM books
WHERE year < 1900 OR rating = 5
""")
for row in cursor.fetchall():
    print(row[0])

# Books NOT in Mystery
print("\nBooks not in the Mystery genre:")
cursor.execute("""
SELECT title FROM books
WHERE NOT genre = 'Mystery'
""")
for row in cursor.fetchall():
    print(row[0])

# Books in Science or History (IN)
print("\nBooks in Science or History:")
cursor.execute("""
SELECT title FROM books
WHERE genre IN ('Science', 'History')
""")
for row in cursor.fetchall():
    print(row[0])

# Search authors by the first letter of their names
letter = input("\nEnter a letter to search author names: ").strip()

print("\nAuthors whose names start with", letter + ":")
cursor.execute("SELECT author FROM books WHERE author LIKE ?", (letter + "%",))
for row in cursor.fetchall():
    print(row[0])

# Books with no rating
print("\nBooks with no rating:")
cursor.execute("SELECT title FROM books WHERE rating IS NULL")
for row in cursor.fetchall():
    print(row[0])

# Close the database
conn.close()