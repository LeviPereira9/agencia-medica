from flask import Blueprint, jsonify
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
    