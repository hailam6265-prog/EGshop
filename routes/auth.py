from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import session
from flask import url_for

from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash

from database import db
from models.user import User

auth = Blueprint("auth", __name__)


# ==========================
# ĐĂNG KÝ
# ==========================

@auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]

        email = request.form["email"]

        password = request.form["password"]

        user = User.query.filter_by(username=username).first()

        if user:
            return "Tên đăng nhập đã tồn tại"

        email_exist = User.query.filter_by(email=email).first()

        if email_exist:
            return "Email đã tồn tại"

        new_user = User(
            username=username,
            email=email,
            password=generate_password_hash(password)
        )

        db.session.add(new_user)

        db.session.commit()

        return redirect("/login")

    return render_template("register.html")


# ==========================
# ĐĂNG NHẬP
# ==========================

@auth.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]

        password = request.form["password"]

        user = User.query.filter_by(username=username).first()

        if user:

            if check_password_hash(user.password, password):

                session["user"] = user.username
                session["user_id"] = user.id
                session["role"] = user.role
                if user.role == "admin":
                    return redirect("/admin")

                return redirect("/profile")

        return "Sai tài khoản hoặc mật khẩu"

    return render_template("login.html")


# ==========================
# PROFILE
# ==========================

@auth.route("/profile")
def profile():

    if "user" not in session:
        return redirect("/login")

    return f"""
    <h2>Xin chào {session['user']}</h2>

    <br>

    <a href='/logout'>Đăng xuất</a>
    """


# ==========================
# LOGOUT
# ==========================

@auth.route("/logout")
def logout():

    session.clear()

    return redirect("/")