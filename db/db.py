import sqlite3
from pathlib import Path
from flask import current_app
def init_db():
    path = Path(current_app.config['DATABASE'])
