
from flask import Flask, request
import os
import openai
import requests

app = Flask(__name__)

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
HUGGINGFACE_API_TOKEN = os.getenv("HUGGINGFACE_API_TOKEN")

@app.route("/")
def home():
    return "Muskan Bot is Running!"

@app.route("/reply", methods=["POST"])
def reply():
    data = request.json
    message = data.get("message", "").lower()

    if "muskan" in message and ("who are you" in message or "tum kon ho" in message):
        return {"reply": "I’m Muskan, Hamaad’s assistant here to help you on the stream!"}
    elif "hamaad" in message and ("who is" in message or "kon hai" in message):
        return {"reply": "Hamaad is the owner of The Stranger Unboxing channel."}
    elif message.startswith("muskan"):
        user_query = message.replace("muskan", "").strip()
        headers = {
            "Authorization": f"Bearer {HUGGINGFACE_API_TOKEN}"
        }
        payload = {
            "inputs": user_query
        }
        response = requests.post("https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.1",
                                 headers=headers, json=payload)
        result = response.json()
        if isinstance(result, list):
            return {"reply": result[0].get("generated_text", "Sorry, I didn’t understand that.")}
        return {"reply": "Sorry, I couldn’t fetch a reply."}
    else:
        return {"reply": ""}

if __name__ == "__main__":
    app.run(debug=True)
