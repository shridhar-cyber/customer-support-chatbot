from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

RASA_URL = "http://localhost:5005/webhooks/rest/webhook"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")

    payload = {
        "sender": "user",
        "message": user_message
    }

    try:
        response = requests.post(RASA_URL, json=payload)
        rasa_response = response.json()

        if rasa_response:
            bot_reply = rasa_response[0].get("text", "Sorry, I didn't understand.")
        else:
            bot_reply = "No response from Rasa."

        return jsonify({"response": bot_reply})

    except Exception as e:
        return jsonify({"response": f"Error: {str(e)}"})

if __name__ == "__main__":
    app.run(debug=True)
