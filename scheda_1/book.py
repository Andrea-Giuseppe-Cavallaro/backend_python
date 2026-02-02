class Book:
    # Costruttore
    def __init__(self, title: str, author: str, publisher: str, price: float):
        self.title = title
        self.author = author
        self.publisher = publisher
        self.__price = price

    # Getter
    def get_price(self) -> float:
        return self.__price
    
    # Setter
    def set_price(self, price: float):
        self.__price = price

    # Metodi speciali
    def __eq__(self, other) -> bool:
        if not isinstance(other, Book):
            return False
        return (self.title == other.title and
                self.author == other.author and
                self.publisher == other.publisher and
                self.__price == other.__price)

    # Metodo di stampa
    def __str__(self) -> str:
        return f"Title: {self.title}, Author: {self.author}, Publisher: {self.publisher}, Price: {self.__price}"