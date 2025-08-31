import os
from datetime import datetime
from flask import Flask, request, jsonify, session
from flask_pymongo import PyMongo
from werkzeug.utils import secure_filename

app = Flask(__name__)

# --- MongoDB Config ---
app.config["MONGO_URI"] = "mongodb://localhost:27017/mydb"  # Change to your DB
mongo = PyMongo(app)

# --- Upload Config ---
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "pdf"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/add_listing", methods=["POST"])
def add_listing():
    try:
        data = {}

        # --- 1. Auto fields ---
        # Example: get username from session, else fallback
        username = session.get("username", "test_user")  
        data["created_by"] = username
        data["created_on"] = datetime.utcnow().isoformat()
        
        # We have to add "updated_on" when user edit listing details
        # data["updated_on"] = datetime.utcnow().isoformat()

        # --- 2. Collect text fields ---
        text_fields = [
            "name", "slug", "stage", "status", "tagline", "short_description", 
            "description", "product_description", "contact_person", "establishment_year", 
            "working_hours", "type_of_business", "nature_of_business", "num_employees", 
            "annual_turnover", "business_location", "google_verified_link", "address", 
            "pincode", "latitude", "longitude", "whatsapp", "mobile", "phone", 
            "contact_email", "alt_email", "video_link", "website_url", "facebook_url", 
            "twitter_url", "linkedin_url", "instagram_url", "youtube_url", "cert_inc_text", 
            "pan_number", "gstin_number", "title", "tags", "meta_description", 
            "profile_name", "display_name", "profile_description", 
            "profile_facebook_url", "profile_twitter_url", 
            "profile_linkedin_url", "profile_instagram_url", 
        ]

        for field in text_fields:
            data[field] = request.form.get(field)

        # --- 3. Handle single file uploads ---
        file_fields = [
            "cert_inc_file", "pan_card_file", "gstin_doc_file", 
            "cover_image", "logo", "profile_image"
        ]

        for field in file_fields:
            file = request.files.get(field)
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
                file.save(filepath)
                data[field] = filepath
            else:
                data[field] = None

        # --- 4. Handle multiple image uploads ---
        multiple_images = []
        if "multiple_images" in request.files:
            for file in request.files.getlist("multiple_images"):
                if file and allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
                    file.save(filepath)
                    multiple_images.append(filepath)
        data["multiple_images"] = multiple_images

        # --- 5. Insert into MongoDB ---
        mongo.db.listings.insert_one(data)

        return jsonify({
            "message": "Business listing added successfully!", 
            "data": data
        }), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.secret_key = "supersecretkey"  # required for session
    app.run(debug=True)
