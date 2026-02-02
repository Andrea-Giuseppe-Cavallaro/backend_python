from flask import abort, request, render_template, redirect, url_for, flash

from model.creature_db import Creature_DB
from model.creature import Creature
from services.reader import Reader


def register_routes(app, db):
    # Inizializzo il reader
    reader = Reader()

    # Aggiungo la rotta per la home page
    @app.route("/")
    def index():
        rows = Creature_DB.query.all()
        creatures = [Creature(**row.to_creature_dict()) for row in rows]
        return render_template("index.html", rows = rows, creatures = creatures)

    # Aggiungo la rotta per la visualizzazione di una creatura
    @app.route("/creature/<int:id>")
    def view_creature(id: int):
        row = Creature_DB.query.get(id)
        if not row:
            abort(404)

        creature = Creature(**row.to_creature_dict())
        return render_template("show.html", row = row, creature = creature)

    # Aggiungo la rotta per l'inserimento di una creatura
    @app.route("/add", methods=["GET", "POST"])
    def add_creature():
        if request.method == "GET":
            return render_template("add.html")

        path_variable = request.form.get("creature_name")
        if not path_variable:
            flash("Insert a creature name or Id")
            return redirect(url_for("add_creature"))

        data = reader.get_data(path_variable)
                
        if "error" in data:
            if data.get("status_code") == 404:
                abort(404)
            else:
                flash(data["error"])
                return redirect(url_for("add_creature"))

        try:
            existing = Creature_DB.query.get(data["id"])

            if existing:
                existing.update_from_dict(data)
            else:
                new_creature = Creature_DB()
                new_creature.update_from_dict(data)
                db.session.add(new_creature)

            db.session.commit()
            flash("Creature saved!")
            return redirect(url_for("index"))

        except Exception:
            db.session.rollback()
            flash("Error saving to the database.")
            return redirect(url_for("add_creature"))

    # Aggiungo la rotta per la modifica di una creatura
    @app.route("/edit/<int:id>", methods=["GET", "POST"])
    def edit_creature(id: int):
        row = Creature_DB.query.get(id)
        if not row:
            abort(404)

        if request.method == "GET":
            creature = Creature(**row.to_creature_dict())
            return render_template("edit.html", row = row, creature = creature)

        try:
            name = request.form.get("name")
            height = request.form.get("height")
            weight = request.form.get("weight")
            
            if name:
                row.name = name
            if height:
                row.height = int(height)
            if weight:
                row.weight = int(weight)

            db.session.commit()
            flash("Creature updated!")
            return redirect(url_for("index"))

        except ValueError:
            db.session.rollback()
            flash("Height and Weight must be integers.")
            return redirect(url_for("edit_creature", id=id))

        except Exception:
            db.session.rollback()
            flash("Error updating the database.")
            return redirect(url_for("edit_creature", id=id))
        
    # Aggiungo la rotta per la cancellazione di una creatura
    @app.route("/delete/<int:id>", methods=["POST"])
    def delete_creature(id: int):
        row = Creature_DB.query.get(id)
        if not row:
            abort(404)

        try:
            db.session.delete(row)
            db.session.commit()
            flash("Creature deleted!")
            return redirect(url_for("index"))

        except Exception:
            db.session.rollback()
        flash("Error deleting from the database.")
        return redirect(url_for("index"))

    @app.errorhandler(404)
    def page_not_found(e):
        return render_template("page404.html")