from flask import Flask, request, jsonify
from flask_cors import CORS
from logic import analyze_data

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Backend Running!"

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    result = analyze_data(data)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)