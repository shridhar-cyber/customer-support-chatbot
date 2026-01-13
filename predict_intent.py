import requests

RASA_URL = "http://localhost:5005/model/parse"

def predict_intent_and_response(message):
    payload = {"text": message}
    response = requests.post(RASA_URL, json=payload)
    result = response.json()

    # Extract intent
    intent_name = result['intent']['name']

    # Extract response text (if using Rasa responses via actions)
    try:
        response_text = result['text']  # if directly using text
    except:
        response_text = f"Detected intent: {intent_name}"

    return {"intent": intent_name, "message": response_text}
