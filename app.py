from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Hackathon Honeypot API Running"

@app.route("/honeypot", methods=["POST"])
def honeypot():
    data = request.json
    print("Captured Data:", data)

    return jsonify({
        "status": "captured",
        "message": "Data logged successfully"
    })

if __name__ == "__main__":
    app.run(debug=True)
