from flask import Flask, request, jsonify
from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = Flask(__name__)

@app.route("/")
def home():
    return "AI Fashion Backend is running!"

@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()
    user_prompt = data.get("prompt")

    if not user_prompt:
        return jsonify({"error": "No prompt provided"}), 400

    ai_prompt = f"Fashion design illustration of {user_prompt}, trendy outfit, high quality fashion sketch"

    result = client.images.generate(
        model="gpt-image-1",
        prompt=ai_prompt,
        size="512x512"
    )

    image_url = result.data[0].url
    return jsonify({"image": image_url})

if __name__ == "__main__":
    app.run(debug=True)
