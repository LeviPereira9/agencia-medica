from flask import Blueprint, request, session, redirect, url_for, render_template

from .services import validate_login

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")
    else:
        login = request.form.get("login")
        password = request.form.get("password")

        user, error = validate_login(login, password)

        if error:
            return render_template("login.html", error=error)
        
        session["user_id"] = user.id

        return redirect(url_for("agenda.appointment_page"))