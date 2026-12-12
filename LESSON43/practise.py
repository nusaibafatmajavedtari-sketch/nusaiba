print("Library book organiser")

books = ['Lolita', 'the Metamorphosis', 'Animal farm', 'pride and prejudice']
print("Books:", len(books), books)
print("First:", books[0], "Last:", books[-1])

books.append("Burmese Days")
books.remove("Lolita")
books.sort()

shelves = ["A1", "B2", "C3", "D4"]

shelf_of = dict(zip(books, shelves))
print("Shelf map:", shelf_of)

def where_is(book):
    """Return the shelf code, or a message if the library does not have the book."""

    return shelf_of.get(book, "book not in this library")

for title in ["Animal farm", "Lolita"]:
    print(title, "->", where_is(title))

librarian = {"name": "Ms.Paula", "desk":"Front"}
#to update things you js take the particular value u wanna update ,put it in sq.bracks and assign it a new vale
#to update desk from front to reading room eg
librarian["desk"]= "reading room"

#append() is used with lists, not dictionaries
#To add a new key-value pair to a dictionary,use []=
librarian["books_today"]= len(books)
print("Librarian:", librarian)