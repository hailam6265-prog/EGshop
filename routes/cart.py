from flask import Blueprint
from flask import session
from flask import redirect
from flask import render_template
from database import db
from models.cart import Cart
from models.product import Product
cart = Blueprint("cart", __name__)


from models.product import Product


@cart.route("/add-cart/<int:id>")
def add_cart(id):

    if "user_id" not in session:
        return redirect("/login")

    item = Cart.query.filter_by(
        user_id=session["user_id"],
        product_id=id
    ).first()

    if item:

        item.quantity += 1

    else:

        item = Cart(
            user_id=session["user_id"],
            product_id=id,
            quantity=1
        )

        db.session.add(item)

    db.session.commit()

    return redirect("/cart")

    if "user" not in session:
        return redirect("/login")

    item = Cart(

        user_id=1,

        product_id=id,

        quantity=1

    )

    db.session.add(item)

    db.session.commit()

    return redirect("/cart")
@cart.route("/cart")
def cart_page():

    if "user_id" not in session:
        return redirect("/login")

    cart_items = Cart.query.filter_by(
        user_id=session["user_id"]
    ).all()

    data = []

    total = 0

    for item in cart_items:

        product = Product.query.get(item.product_id)

        subtotal = product.price * item.quantity

        total += subtotal

        data.append({
            "id": item.id,
            "product": product,
            "quantity": item.quantity,
            "subtotal": subtotal
        })

    return render_template(
        "cart.html",
        items=data,
        total=total
    )
    return render_template("cart.html")