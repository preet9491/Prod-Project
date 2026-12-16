
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "SecureLife Insurance Portal"
    }), 200

@app.route("/get-quote", methods=["POST"])
def get_quote():
    name = request.form.get("name")
    insurance_type = request.form.get("insurance_type")

    return f"""
    <h2>Thank you, {name}!</h2>
    <p>Your {insurance_type} insurance quote request has been received.</p>
    <a href="/">Go Back</a>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    