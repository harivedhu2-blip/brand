from flask import Flask, request, jsonify
from flask_cors import CORS
from groq import Groq
import os

app = Flask(__name__)
CORS(app)

client = Groq(api_key=os.getenv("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"))

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json

    prompt = f"""
    Brand: {data['brand']}
    Tone: {data['tone']}
    Audience: {data['audience']}

    Generate:
    1. Instagram post
    2. Email
    3. Ad copy

    Use CTA: {data['cta']}
    """

    response = client.chat.completions.create(
        model="llama3-70b-8192",
        messages=[{"role": "user", "content": prompt}]
    )

    return jsonify({
        "output": response.choices[0].message.content
    })

@app.route("/")
def home():
    return "AI Backend Running 🚀"
