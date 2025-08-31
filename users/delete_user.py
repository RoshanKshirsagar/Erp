# Flask routes for deleting user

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


# --- Delete Own Account Route ---
@app.route("/delete_user", methods=["DELETE"])
def delete_user():
    # Check if user is logged in
    if "user" not in session:
        return jsonify({"error": "Login required"}), 401

    username = session["user"]["username"]

    user = mongo.db.users.find_one({"username": username})
    if not user:
        return jsonify({"error": "User not found"}), 404

    mongo.db.users.delete_one({"username": username})

    # Clear session after account deletion
    session.pop("user", None)

    return jsonify({"message": f"User '{username}' deleted successfully"}), 200



if __name__ == "__main__":
    app.run(debug=True)
