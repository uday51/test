from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "Hello from EC2 🚀",
        "status": "running"
    })

@app.route('/health')
def health():
    return "OK", 200