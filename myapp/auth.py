from flask import Blueprint, render_template

auth = Blueprint('auth', __name__)

@auth.route('/info')
def info():
    return render_template('podstr.html')