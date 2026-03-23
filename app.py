from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"

current_question = ""


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():

    global current_question

    data = request.get_json()
    field = data.get("field")
    level = data.get("level")

    prompt = f"""
    Generate ONE {level} level interview question from the field of {field}.
    Only return the question.
    """

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        }
    )

    current_question = response.json()["response"]

    return jsonify({"question": current_question})


@app.route("/evaluate", methods=["POST"])
def evaluate():

    data = request.get_json()
    answer = data.get("answer")

    prompt = f"""
    Question: {current_question}

    User Answer: {answer}

    Evaluate this answer like an interviewer.
    Give:
    Score out of 10
    Short feedback.
    """

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        }
    )

    feedback = response.json()["response"]

    return jsonify({"feedback": feedback})


if __name__ == "__main__":
    app.run(debug=True)