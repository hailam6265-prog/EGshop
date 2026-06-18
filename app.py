from flask import Flask
from config import Config
from database import db
from flask import render_template
from routes.auth import auth
from routes.product import product
from routes.cart import cart
from routes.admin import admin
app = Flask(__name__)

app.config.from_object(Config)
with app.app_context():
    from models.user import User
    from models.product import Product
db.init_app(app)

app.register_blueprint(auth)
app.register_blueprint(product)
app.register_blueprint(cart)
app.register_blueprint(admin)
with app.app_context():
    from models.user import User
    from models.product import Product
    from models.cart import Cart

    db.create_all()


from models.product import Product

@app.route("/")
def home():

    featured = Product.query.limit(8).all()

    return render_template(
        "index.html",
        featured=featured
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)