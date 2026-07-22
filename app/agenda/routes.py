from flask import Blueprint, jsonify, render_template, session, redirect, url_for
from dataclasses import asdict
from .services import fetch_appointments

agenda_bp = Blueprint("agenda", __name__)

@agenda_bp.route("/api/agendamentos")
def api_appointments():
    appointments, error = fetch_appointments()

    if appointments is None:
        return jsonify({"erro": error}), 503
    
    response = {
        "agendamentos": [asdict(a) for a in appointments]
    }

    if error:
        response["aviso"] = error

    return jsonify(response), 200

@agenda_bp.route("/agenda")
def appointment_page():

    user_id = session.get("user_id")

    if user_id is None:
        return redirect(url_for("auth.login"))


    return render_template("agenda.html")
    