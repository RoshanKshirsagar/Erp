import os
from flask import Flask, request, jsonify
from flask_pymongo import PyMongo
from bson import ObjectId
from werkzeug.utils import secure_filename
from datetime import datetime

app = Flask(__name__)

# MongoDB Config
app.config["MONGO_URI"] = "mongodb://localhost:27017/mydb"
mongo = PyMongo(app)

# Upload Config
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "pdf"}


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


# -------------------- EDIT LISTING --------------------
@app.route("/edit_listing/<listing_id>", methods=["PUT"])
def edit_listing(listing_id):
    try:
        listing = mongo.db.listings.find_one({"_id": ObjectId(listing_id)})
        if not listing:
            return jsonify({"error": "Listing not found"}), 404

        updated_data = {}

        # --- 1. Collect text fields ---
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
            "profile_linkedin_url", "profile_instagram_url"
        ]

        for field in text_fields:
            value = request.form.get(field)
            if value is not None:
                updated_data[field] = value

        # --- 2. Handle single file uploads ---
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
                updated_data[field] = filepath

        # --- 3. Handle multiple images ---
        if "multiple_images" in request.files:
            multiple_images = []
            for file in request.files.getlist("multiple_images"):
                if file and allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
                    file.save(filepath)
                    multiple_images.append(filepath)
            updated_data["multiple_images"] = multiple_images

        # --- 4. Update metadata ---
        updated_data["updated_by"] = request.form.get("username", "system")  # pass username
        updated_data["updated_on"] = datetime.utcnow()

        # --- 5. Update in MongoDB ---
        mongo.db.listings.update_one(
            {"_id": ObjectId(listing_id)},
            {"$set": updated_data}
        )

        return jsonify({"message": "Business listing updated successfully!", "updated_data": updated_data}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ---------------- DELETE LISTING ----------------
@app.route("/delete_listing/<listing_id>", methods=["DELETE"])
def delete_listing(listing_id):
    try:
        result = mongo.db.listings.delete_one({"_id": ObjectId(listing_id)})

        if result.deleted_count == 0:
            return jsonify({"error": "Listing not found"}), 404

        return jsonify({"message": "Listing deleted successfully!"}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
