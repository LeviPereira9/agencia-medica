from flask import Blueprint, jsonify, render_template, request, session, redirect, url_for
from dataclasses import asdict
from .services import fetch_appointments, fetch_appointments_by

agenda_bp = Blueprint("agenda", __name__)

@agenda_bp.route("/api/agendamentos")
def api_appointments():
    scenario = request.args.get("cenario", "normal", type=str)
    term = request.args.get("busca", None, type=str)

    if term:
        appointments, error, code = fetch_appointments_by(term, scenario)
    else:
        appointments, error, code = fetch_appointments(scenario)

    if appointments is None:
        return jsonify({"error": error}), code
    
    response = {
        "agendamentos": [asdict(a) for a in appointments]
    }

    if error:
        response["warning"] = error

    return jsonify(response), code

@agenda_bp.route("/agenda")
def appointment_page():

    user_id = session.get("user_id")

    if user_id is None:
        return redirect(url_for("auth.login"))


    return render_template("agenda.html")
    