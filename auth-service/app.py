from flask import Flask, jsonify, request
import jwt, datetime, os

app = Flask(__name__)
SECRET = os.environ.get("JWT_SECRET", "museo_secret_key")

USERS = {
    "admin": "admin123",
    "visitante": "visita456"
}

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "auth-service"})

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")
    if USERS.get(username) == password:
        token = jwt.encode({
            "user": username,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
        }, SECRET, algorithm="HS256")
        return jsonify({"token": token})
    return jsonify({"error": "Credenciales invalidas"}), 401

@app.route("/verify", methods=["POST"])
def verify():
    data = request.get_json()
    token = data.get("token")
    try:
        payload = jwt.decode(token, SECRET, algorithms=["HS256"])
        return jsonify({"valid": True, "user": payload["user"]})
    except jwt.ExpiredSignatureError:
        return jsonify({"valid": False, "error": "Token expirado"}), 401
    except Exception:
        return jsonify({"valid": False, "error": "Token invalido"}), 401

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
