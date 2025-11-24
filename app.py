from flask import Flask, render_template
from config import Config

app = Flask(__name__, 
            template_folder='app/templates',
            static_folder='app/static')
app.config.from_object(Config)

@app.route('/')
def index():
    return "Hello from Flask!"

@app.route('/recommender')
def recommender():
    #return "Dit is recommender page!"
    return render_template("recommender.html")

@app.route('/products')
def products():
    #get products from db
    products = []
    return render_template("products.html", products = products)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)