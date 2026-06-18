from flask import Blueprint
from flask import render_template

from models.product import Product

product = Blueprint("product", __name__)


@product.route("/products")
def products():

    data = Product.query.all()

    return render_template(
        "products.html",
        products=data
    )


@product.route("/product/<int:id>")
def detail(id):

    p = Product.query.get_or_404(id)

    return render_template(
        "product_detail.html",
        product=p
    )