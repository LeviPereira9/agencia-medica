from flask import Flask, jsonify, request

app = Flask(__name__)

APPOINTMENTS = [
    {
        "paciente": "Mariana Silva",
        "cpf": "123.456.789-00",
        "medico": "Dr. João Souza",
        "especialidade": "Cardiologia",
        "data": "2026-07-25",
        "horario": "14:30",
        "convenio": "Unimed",
        "status": "confirmado"
    },
    {
        "paciente": "Carlos Pereira",
        "cpf": "987.654.321-00",
        "medico": "Dra. Ana Cordeiro",
        "especialidade": "Dermatologia",
        "data": "2026-07-26",
        "horario": "09:00",
        "convenio": "Bradesco Saúde",
        "status": "pendente"
    }
]

@app.route("/agendamentos")
def get_appointments():
    scenario = request.args.get("cenario", "normal", type=str)

    if scenario == "vazio":
        return jsonify([])
    
    if scenario == "indisponivel":
        return jsonify({"erro": "Serviço indisponível"}), 503

    if scenario == "invalido":
        return "JSON inválido", 200

    return jsonify(APPOINTMENTS)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)