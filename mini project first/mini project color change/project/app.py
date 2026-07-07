from flask import Flask, render_template, jsonify, request
from election_prediction import run_analysis

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze")
def analyze():
    return jsonify(run_analysis())

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files['file']
    file.save("archive/custom.csv")
    return "Uploaded"

if __name__ == "__main__":
    app.run(debug=True)