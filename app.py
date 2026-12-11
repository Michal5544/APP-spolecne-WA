from flask import Flask, render_template
from auth import auth_bp
app = Flask(__name__)
from db.db import close_db,init_db,get_db


app = Flask(__name__)
from db.db import close_db, init_db, get_db
from werkzeug.security import generate_password_hash
import click
#Registrace Blue Prints
app.register_blueprint(auth_bp)

app.secret_key = "pokemon-tajny-klic-2026"
@app.route("/")
def index():
    return render_template("index.html")
@app.route("/about")
def about():
    return render_template("about.html")
@app.route("/admin")
def admin():
    return render_template("admin.html")
#app.teardown_appcontext(close_db)
@app.cli.command("/initdb")
def initdb():
    init_db()
    print()
if __name__ == "__main__":
    app.run(debug=True)
    import click


    @app.cli.command("create-admin")
    def create_admin():
        db = get_db()

        email = click.prompt("E-mail administrátora").strip()
        if not email:
            raise click.ClickException("E-mail musí být vyplněný.")

        existujici = db.execute(
            "SELECT id FROM uzivatele WHERE email = ?",
            (email,)
        ).fetchone()

        if existujici is not None:
            raise click.ClickException("Účet s tímto e-mailem už existuje.")

        jmeno = click.prompt("Jméno").strip()
        prijmeni = click.prompt("Příjmení").strip()
        nickname = click.prompt("Přezdívka").strip()
        if not all((jmeno, prijmeni, nickname)):
            raise click.ClickException("Jméno, příjmení a přezdívka musí být vyplněné.")

        heslo = click.prompt(
            "Heslo",
            hide_input=True,
            confirmation_prompt="Zopakuj heslo"
        )

        sql = """
              INSERT INTO uzivatele
                  (jmeno, prijmeni, email, nickname, role, password_hash)
              VALUES (?, ?, ?, ?, 'admin', ?) ON CONFLICT(email) DO NOTHING \
              """

        with db:
            kurzor = db.execute(sql, (
                jmeno, prijmeni, email, nickname, generate_password_hash(heslo)
            ))

        if kurzor.rowcount == 0:
            raise click.ClickException("Účet s tímto e-mailem už existuje.")

        click.echo(f"Administrátor {email} byl vytvořen. ID: {kurzor.lastrowid}")