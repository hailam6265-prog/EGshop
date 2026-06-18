from flask import Blueprint, render_template, request, redirect

from database import db
from models.product import Product

admin = Blueprint("admin", __name__)


# Danh sách sản phẩm
from flask import session

@admin.route("/admin")
def admin_page():

    if "user_id" not in session:
        return redirect("/login")

    if session["role"] != "admin":
        return "Bạn không có quyền truy cập."

    products = Product.query.all()

    return render_template(
        "admin.html",
        products=products
    )

# Thêm sản phẩm
@admin.route("/add-product", methods=["POST"])
def add_product():

    name = request.form["name"]

    price = float(request.form["price"])

    image = request.form["image"]

    description = request.form["description"]

    product = Product(
        name=name,
        price=price,
        image=image,
        description=description
    )

    db.session.add(product)

    db.session.commit()

    return redirect("/admin")


# Xóa sản phẩm
@admin.route("/delete-product/<int:id>")
def delete_product(id):

    product = Product.query.get_or_404(id)

    db.session.delete(product)

    db.session.commit()

    return redirect("/admin")
@admin.route("/edit-product/<int:id>")
def edit_product(id):

    product = Product.query.get_or_404(id)

    return render_template(
        "edit_product.html",
        product=product
    )
@admin.route("/update-product/<int:id>", methods=["POST"])
def update_product(id):

    product = Product.query.get_or_404(id)

    product.name = request.form["name"]

    product.price = float(request.form["price"])

    product.image = request.form["image"]

    product.description = request.form["description"]

    db.session.commit()

    return redirect("/admin")