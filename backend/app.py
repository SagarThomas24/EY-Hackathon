from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  

@app.route("/api/message", methods=["POST"])
def message():
    user_input = request.json.get("text", "")
    reply = f"I received: {user_input}. (Sample echo reply)"
    return jsonify({"reply": reply})
@app.route("/")
def home():
    return "Welcome to the Chatbot API!"

if __name__ == "__main__":
    app.run(port=5000, debug=True)
