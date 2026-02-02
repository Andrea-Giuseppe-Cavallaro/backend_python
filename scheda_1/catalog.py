from book import Book

class Catalog:
    # Costruttore
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
        self.bookList: list[Book] = []
        self.__total_value: float = 0
    
    # Getter
    def get_total_value(self) -> float:
        return self.__total_value
    
    # Setter
    def set_total_value(self, price: float):
        self.__total_value += price

    # Metodi per aggiungere libri
    def add_book(self, book: Book):
        self.bookList.append(book)
        self.__total_value += book.get_price()

    # Metodi per rimuovere libri
    def remove_book(self, book: Book):
        if book in self.bookList:
            self.bookList.remove(book)
            self.__total_value -= book.get_price()

    # Metodi speciali
    def __eq__(self, other) -> bool:
        if not isinstance(other, Catalog):
            return False
        
        return (self.name == other.name and 
                self.description == other.description and
                self.bookList == other.bookList)        
    
    def __add__(self, other) :
        if not isinstance(other, Catalog):
            return NotImplemented
        new_catalog = Catalog(self.name, self.description)
        new_catalog.bookList = self.bookList + other.bookList
        new_catalog.__total_value = self.__total_value + other.__total_value
        return new_catalog

    def __str__(self) -> str:
        return (f"Catalog(Name: {self.name}, "
                f"Description: {self.description}, "
                f"Total Value: {self.__total_value}, "
                f"Books: {[str(book.title ) for book in self.bookList]})")