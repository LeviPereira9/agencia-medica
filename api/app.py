from flask import Flask, jsonify, request
from apidata import APPOINTMENTS, INVALIDS

app = Flask(__name__)

# Imprime os dados ANTES de iniciar o servidor
print("=" * 50)
print("DADOS CARREGADOS")
print("=" * 50)

print(f"\nTotal de agendamentos válidos: {len(APPOINTMENTS)}")
print("\nAgendamentos válidos:")
for i, a in enumerate(APPOINTMENTS, 1):
    print(f"  {i}. {a['paciente']} - {a['data']} {a['horario']} - {a['especialidade']}")

print(f"\nTotal de agendamentos inválidos: {len(INVALIDS)}")
print("\nAgendamentos inválidos:")
for i, inv in enumerate(INVALIDS, 1):
    print(f"  {i}. {inv}")

print("\n" + "=" * 50)
print("Iniciando servidor Flask...")
print("=" * 50 + "\n")

@app.route("/agendamentos")
def get_appointments():
    scenario = request.args.get("cenario", "normal", type=str)

    if scenario == "vazio":
        return jsonify([])
    
    if scenario == "indisponivel":
        return jsonify({"erro": "Serviço indisponível"}), 503

    if scenario == "invalido":
        return "JSON inválido", 200
    
    if scenario == "metade":
        return jsonify(APPOINTMENTS + INVALIDS)

    return jsonify(APPOINTMENTS)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)