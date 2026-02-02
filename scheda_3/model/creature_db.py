import json

from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()


class Creature_DB(db.Model):
    # Definizione delle colonne
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    height = db.Column(db.Integer, nullable=False)
    weight = db.Column(db.Integer, nullable=False)
    types = db.Column(db.Text, nullable=False)
    stats = db.Column(db.Text, nullable=False)

    # Metodo per aggiornare l'oggetto dal dizionario
    def update_from_dict(self, data: dict):
        self.id = data["id"]
        self.name = data["name"]
        self.height = int(data["height"])
        self.weight = int(data["weight"])
        self.types = json.dumps(data.get("types", []))
        self.stats = json.dumps(data.get("stats", {}))

    # Metodo per convertire l'oggetto in un dizionario
    def to_creature_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "height": self.height,
            "weight": self.weight,
            "types": json.loads(self.types) if self.types else [],
            "stats": json.loads(self.stats) if self.stats else {},
        }