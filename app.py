import os
from flask import Flask, jsonify, request
from flask_cors import CORS


app = Flask(__name__)
CORS(app) # Allows frontend hosted on another domain to call this API


@app.route("/")
def home():
return "Backend is running"


@app.route("/api/greet", methods=["POST"])
def greet():
data = request.json
name = data.get("name", "Stranger")
return jsonify({"message": f"Hello, {name}!"})


if __name__ == "__main__":
port = int(os.environ.get("PORT", 5000))
app.run(host="0.0.0.0", port=port)

#TEST
