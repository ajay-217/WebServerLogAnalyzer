from flask import Flask, render_template, request
import os
import json
from analyzer.analyzer import analyze_logs
from analyzer.context_manager import LogSession
from flask import jsonify
from flask import send_file

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    if "logfile" not in request.files:
        return "No file uploaded", 400

    file = request.files["logfile"]
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    with LogSession(filepath):
        result = analyze_logs(filepath)

    with open("logs/report.json", "w") as f:
        json.dump(result, f, indent=4)

    return render_template("result.html", result=result)

@app.route("/api/analyze", methods=["POST"])
def api_analyze():
    if "logfile" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["logfile"]
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    with LogSession(filepath):
        result = analyze_logs(filepath)

    return jsonify(result)
@app.route("/download")
def download_report():
    return send_file("logs/report.json", as_attachment=True)
@app.route("/api/latest")
def latest_data():
    try:
        with open("logs/report.json") as f:
            data = json.load(f)
        return jsonify(data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
if __name__ == "__main__":
    app.run(debug=True)
