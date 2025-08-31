from pymongo import MongoClient

# MongoDB Connection
client = MongoClient("mongodb+srv://roshan1234:roshan12345@cluster0.kkal65f.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")  # change if needed
db = client["erp_system"]   # database name
collection = db["business_listing"]  # collection name

# Define schema fields with default empty values
business_schema = {
    "created_by": "", 
    "created_on": "", 
    "name": "",
    "slug": "",
    "stage": "",
    "status": "",
    "tagline": "",
    "short_description": "",
    "description": "",
    "product_description": "",
    "contact_person": "",
    "establishment_year": "",
    "working_hours": "",
    "type_of_business": "",
    "nature_of_business": "",
    "num_employees": "",
    "annual_turnover": "",
    "business_location": "",
    "google_verified_link": "",
    "address": "",
    "pincode": "",
    "latitude": "",
    "longitude": "",
    "whatsapp": "",
    "mobile": "",
    "phone": "",
    "contact_email": "",
    "alt_email": "",
    "video_link": "",
    "website_url": "",
    "facebook_url": "",
    "twitter_url": "",
    "linkedin_url": "",
    "instagram_url": "",
    "youtube_url": "",
    "cert_inc_text": "",
    "pan_number": "",
    "gstin_number": "",
    "title": "",
    "tags": [],
    "meta_description": "",
    "profile_name": "",
    "display_name": "",
    "profile_description": "",
    "profile_facebook_url": "",
    "profile_twitter_url": "",
    "profile_linkedin_url": "",
    "profile_instagram_url": ""
}

# Insert schema as an empty document (just to create collection with fields)
result = collection.insert_one(business_schema)

print("Collection created and one schema document inserted with _id:", result.inserted_id)
