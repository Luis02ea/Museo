from flask import Flask, jsonify, request
import uuid, os

app = Flask(__name__)

tickets = []

PRICES = {
    "adulto": 150.00,
    "nino": 80.00,
    "estudiante": 100.00,
    "tercera_edad": 70.00
}

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "tickets-service"})

@app.route("/precios", methods=["GET"])
def precios():
    return jsonify(PRICES)

@app.route("/tickets", methods=["GET"])
def get_tickets():
    return jsonify(tickets)

@app.route("/tickets", methods=["POST"])
def create_ticket():
    data = request.get_json()
    tipo = data.get("tipo", "adulto")
    cantidad = data.get("cantidad", 1)
    precio_unitario = PRICES.get(tipo, PRICES["adulto"])
    ticket = {
        "id": str(uuid.uuid4())[:8],
        "tipo": tipo,
        "cantidad": cantidad,
        "precio_unitario": precio_unitario,
        "total": precio_unitario * cantidad,
        "visitante": data.get("nombre", "Anonimo")
    }
    tickets.append(ticket)
    return jsonify(ticket), 201

@app.route("/tickets/<ticket_id>", methods=["GET"])
def get_ticket(ticket_id):
    ticket = next((t for t in tickets if t["id"] == ticket_id), None)
    if ticket:
        return jsonify(ticket)
    return jsonify({"error": "Ticket no encontrado"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)
