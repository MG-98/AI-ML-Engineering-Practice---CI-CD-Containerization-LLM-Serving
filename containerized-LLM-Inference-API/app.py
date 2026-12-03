from flask import Flask, request, jsonify
from ollama import chat

app = Flask(__name__)

MODEL = "smollm2:135m"

@app.route("/chat", methods=["POST"])
def chat_endpoint():
    try:
        data = request.get_json()

        prompt = data.get("prompt")
        if not prompt:
            return jsonify({"error": "Missing 'prompt'"}), 400

        response = chat(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return jsonify({
            "response": response["message"]["content"]
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)