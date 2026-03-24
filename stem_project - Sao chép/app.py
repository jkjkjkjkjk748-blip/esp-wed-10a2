from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO
from datetime import datetime

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

pressed_list = []

# ================== WEB ==================
@app.route("/")
def home():
    return render_template("index.html")


# ================== NHẤN TỪ WEB ==================
@app.route("/press")
def press():
    name = request.args.get("name")

    if name:
        if not any(user["name"] == name for user in pressed_list):
            pressed_list.append({
                "name": name,
                "time": datetime.now().strftime("%H:%M:%S")
            })

            socketio.emit("update", pressed_list)

    return "OK"


# ================== RESET ==================
@app.route("/reset")
def reset():
    pressed_list.clear()
    socketio.emit("update", pressed_list)
    return "OK"


# ================== NHẬN TỪ ESP ==================
@app.route("/api/press", methods=["POST"])
def api_press():
    data = request.get_json(silent=True) or {}

    if not data:
        return jsonify({"error": "No data"}), 400

    name = data.get("name")

    if name:
        if not any(user["name"] == name for user in pressed_list):
            pressed_list.append({
                "name": name,
                "time": datetime.now().strftime("%H:%M:%S")
            })

            socketio.emit("update", pressed_list)

    return jsonify({"status": "ok"})


# ================== RUN ==================
if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000)
