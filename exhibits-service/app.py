from flask import Flask, jsonify, request

app = Flask(__name__)

exhibits = [
    {"id": 1, "nombre": "Arte Prehispanico", "sala": "A1", "horario": "10:00-18:00", "capacidad": 50},
    {"id": 2, "nombre": "Ciencia y Tecnologia", "sala": "B2", "horario": "10:00-18:00", "capacidad": 80},
    {"id": 3, "nombre": "Historia Colonial", "sala": "C3", "horario": "11:00-17:00", "capacidad": 60},
    {"id": 4, "nombre": "Arte Contemporaneo", "sala": "D4", "horario": "10:00-20:00", "capacidad": 40},
]

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "exhibits-service"})

@app.route("/exhibits", methods=["GET"])
def get_exhibits():
    sala = request.args.get("sala")
    if sala:
        result = [e for e in exhibits if e["sala"] == sala]
        return jsonify(result)
    return jsonify(exhibits)

@app.route("/exhibits/<int:exhibit_id>", methods=["GET"])
def get_exhibit(exhibit_id):
    exhibit = next((e for e in exhibits if e["id"] == exhibit_id), None)
    if exhibit:
        return jsonify(exhibit)
    return jsonify({"error": "Exhibicion no encontrada"}), 404

@app.route("/exhibits", methods=["POST"])
def create_exhibit():
    data = request.get_json()
    new_id = max(e["id"] for e in exhibits) + 1
    exhibit = {
        "id": new_id,
        "nombre": data.get("nombre"),
        "sala": data.get("sala"),
        "horario": data.get("horario", "10:00-18:00"),
        "capacidad": data.get("capacidad", 50)
    }
    exhibits.append(exhibit)
    return jsonify(exhibit), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003, debug=True)
