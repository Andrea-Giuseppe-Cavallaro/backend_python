from flask import Flask
from model.creature_db import db
from flask_migrate import Migrate
import os

# Creiazione della cartella per il database
try:
    database_dir = os.getcwd() + "/database"
    os.listdir(database_dir)
except FileNotFoundError:
    os.mkdir(database_dir)

# Creazione dell'app Flask
app = Flask(__name__)
app.secret_key = "dev"

# Configurazione del database
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + database_dir + "/creatures.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Registrazione delle rotte
from view.routes import register_routes
db.init_app(app)
migrate = Migrate(app, db)
register_routes(app, db)

app.run(debug=True)
