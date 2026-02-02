import json, os
from creature import Creature

class JSON_Manager:
    path = "data/creatures/"
    __instance = None

    # Costruttore
    def __init__(self):
        try:
            os.listdir(self.path)
        except FileNotFoundError:
            os.makedirs(self.path)

    # Rendo la classe JSON_Manager un singleton
    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
        return cls.__instance

    # Metodo per serializzare e salvare i dati della creatura in un file JSON
    def save(self, creature: dict):
        with open(f"{self.path}{creature['name']}.json", "w") as file:
            json.dump(creature, file)

    # Metodo per deserializzare e caricare i dati della creatura da un file JSON
    def load(self, name: str) -> dict:
        try:
            with open(f"{self.path}{name}.json", "r") as file:
                data = json.load(file)
            Creature(**data)
            return data
        except FileNotFoundError:
            return {"error": "File not found"}
        except json.JSONDecodeError:
            return {"error": "Malformed JSON"}
        except TypeError:
            return {"error": "Invalid data format"}