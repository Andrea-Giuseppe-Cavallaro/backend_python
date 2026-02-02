from catalog import Catalog
from book import Book

# Creazione di alcuni libri
book1 = Book("1984", "George Orwell","Mondadori", 15.99)
book2 = Book("To Kill a Mockingbird", "Harper Lee", "Bompiani", 12.99)
book3 = Book("A Brief History of Time", "Stephen Hawking", "Ricciardi", 18.50)
book4 = Book("The Great Gatsby", "F. Scott Fitzgerald", "Einaudi", 10.99)
book5 = Book("Mobydick", "Herman Melville", "Feltrinelli", 14.50)
book6 = Book("War and Peace", "Leo Tolstoy", "Garzanti", 20.00)

# Creazione di due cataloghi
catalog1 = Catalog("Fiction", "A collection of fictional books")
catalog2 = Catalog("Classics", "A collection of classic literature")

# Aggiunta di libri ai cataloghi
catalog1.add_book(book1)
catalog1.add_book(book2)
catalog1.add_book(book4)
catalog2.add_book(book3)
catalog2.add_book(book5)
catalog2.add_book(book6)

# Stampa dei cataloghi
print("Catalog 1:")
print(catalog1)
print("Catalog 2:")
print(catalog2)

# Rimozione di un libro dal catalogo 1
catalog1.remove_book(book2)
print("Catalog 1 after removing a book:")
print(catalog1)

# Confronto tra i due cataloghi
are_equal = catalog1 == catalog2
print(f"Are the two catalogs equal? {are_equal}")
are_equal = catalog1 == catalog1
print(f"Is catalog1 equal to itself? {are_equal}")

# Unione dei due cataloghi
combined_catalog = catalog1 + catalog2
print("Combined Catalog:")
print(combined_catalog)