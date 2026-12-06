from flask import Flask, render_template, request, jsonify

from grammar import Grammar
from parser import Parser
from responses import ResponseGenerator

app = Flask(__name__)

grammar = Grammar()
parser = Parser(grammar)
responses = ResponseGenerator()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():

    data = request.get_json()

    question = data.get("question", "").strip()

    if question == "":
        return jsonify({
            "category": "Unknown",
            "response": "Please enter a question."
        })

    category = parser.parse(question)

    response = responses.get_response(category, question)

    return jsonify({
        "category": category,
        "response": response
    })


if __name__ == "__main__":
    app.run(debug=True)