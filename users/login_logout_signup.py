# Flask routes for signup, login, and logout

from flask import Flask, request, jsonify, session
from flask_pymongo import PyMongo
from werkzeug.security import generate_password_hash, check_password_hash
from flask_session import Session
import os

app = Flask(__name__)

# Secret key for sessions
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "supersecretkey")

# MongoDB Configuration (use your MongoDB URI)
app.config["MONGO_URI"] = os.getenv("MONGO_URI", "mongodb://localhost:27017/mydatabase")

# Session config
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Initialize PyMongo
mongo = PyMongo(app)

# --- Signup Route ---
@app.route("/signup", methods=["POST"])
def signup():
    data = request.json
    username = data.get("username")
    password = data.get("password")
    role = data.get("role", "user")  # default role user
    status = data.get("status", "active")

    if not username or not password:
        return jsonify({"error": "Username and password required"}), 400

    user = mongo.db.users.find_one({"username": username})
    if user:
        return jsonify({"error": "User already exists"}), 400

    hashed_pw = generate_password_hash(password)

    mongo.db.users.insert_one({
        "username": username,
        "password": hashed_pw,
        "role": role,
        "status": status,
        "created_at": mongo.db.command("serverStatus")["localTime"]  # DB server time
    })

    return jsonify({"message": "User registered successfully"}), 201

# --- Login Route ---
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "Username and password required"}), 400

    user = mongo.db.users.find_one({"username": username})
    if not user:
        return jsonify({"error": "User not found"}), 404

    if not check_password_hash(user["password"], password):
        return jsonify({"error": "Invalid password"}), 401

    # store in session
    session["user"] = {
        "username": user["username"],
        "role": user["role"],
        "status": user["status"]
    }

    return jsonify({"message": "Login successful", "user": session["user"]}), 200

# --- Logout Route ---
@app.route("/logout", methods=["POST"])
def logout():
    session.pop("user", None)
    return jsonify({"message": "Logged out successfully"})








if __name__ == "__main__":
    app.run(debug=True)
