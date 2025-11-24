from flask import render_template, redirect, url_for
from app import app
from app.forms import LoginForm

@app.route('/index')
@app.route('/')
def index():
    return render_template('index.html', title='Home', user={'username': 'Kateryna'}, posts=[])

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        return redirect(url_for('index'))
    return render_template('login.html', form=form, title='Login')

@app.route('/recommender')
def recommender():
    #return "Dit is recommender page!"
    return render_template("recommender.html")

@app.route('/products')
def products():
    #get products from db
    products = []
    return render_template("products.html", products = products)