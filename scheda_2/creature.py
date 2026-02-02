class Creature:
    # Costruttore
    def __init__(self, **data_dict):
        self.__id: int | None = data_dict.get('id')
        self.__name: str | None = data_dict.get('name')
        self.__height: int | None = data_dict.get('height')
        self.__weight: int | None = data_dict.get('weight')
        self.__types: list[str] | None = data_dict.get('types')
        self.__stats: dict[str, int] | None = data_dict.get('stats')  

    # Metodi getter
    def get_id(self) -> int | None:
        return self.__id
    def get_name(self) -> str | None:
        return self.__name
    def get_height(self) -> int | None:
        return self.__height
    def get_weight(self) -> int | None:
        return self.__weight
    def get_types(self) -> list[str] | None:
        return self.__types
    def get_stats(self) -> dict[str, int] | None:
        return self.__stats
    
    # Metodi setter
    def set_id(self, id: int):
        self.__id = id
    def set_name(self, name: str):
        self.__name = name 
    def set_height(self, height: int):
        self.__height = height
    def set_weight(self, weight: int):
        self.__weight = weight
    def set_types(self, types: list[str]):
        self.__types = types
    def set_stats(self, stats: dict[str, int]):
        self.__stats = stats

    # Metodo per convertire l'oggetto in un dizionario
    def to_dict(self) -> dict:
        if self.__id is None:
            return {"error": "Creature not found"}
        return {
            'id': self.__id,
            'name': self.__name,
            'height': self.__height,
            'weight': self.__weight,
            'types': self.__types,
            'stats': self.__stats
        }

    # Metodi per la stampa    
    def __str__(self) -> str:
        if self.__id is None:
            return "Creature not found"
        return (
            f"id: {self.__id}\n" 
            f"name: {self.__name}\n"
            f"height: {self.__height}\n"
            f"weight: {self.__weight}\n"
            f"types: {self.__types}\n"
            f"stats: {self.__stats}"
        )
    
    def summary(self) -> str:
        if self.__id is None:
            return "Creature not found"
        return f"(ID: {self.__id}) - {self.__name} - Types: {[typo for typo in self.__types] if self.__types else []}"   