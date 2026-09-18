from flask import Blueprint, render_template

main_bp = Blueprint('main', __name__, template_folder='templates') #Vytvoření Blueprintu s názvem main_bp a nastavaení parametrů


@main_bp.route('/')
def index():
    return render_template('main/index.html')