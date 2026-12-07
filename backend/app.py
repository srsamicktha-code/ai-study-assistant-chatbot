from flask import Flask, request, jsonify, send_from_directory, session
from pathlib import Path
from uuid import uuid4

from chatbot import get_chatbot_reply
from memory import ConversationMemory

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

app = Flask(__name__, static_folder=str(FRONTEND_DIR), static_url_path="")
app.secret_key = "ai-study-assistant-secret-key"

memory = ConversationMemory()


@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    if not data or not data.get("message"):
        return jsonify({"error": "Please enter a message."}), 400

    user_message = data["message"]

    if "session_id" not in session:
        session["session_id"] = str(uuid4())

    session_id = session["session_id"]

    history = memory.get_history(session_id)

    response = get_chatbot_reply(user_message, history)

    memory.add_user_message(session_id, user_message)
    memory.add_ai_message(session_id, response)

    return jsonify({"response": response})


if __name__ == "__main__":
    app.run(debug=True)