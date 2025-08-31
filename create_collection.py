from pymongo import MongoClient
from datetime import datetime
import bcrypt

# -----------------------------
# 🔗 Connect to MongoDB Atlas
# -----------------------------
# Replace with your MongoDB Atlas connection string
client = MongoClient("mongodb+srv://roshan1234:roshan12345@cluster0.kkal65f.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
db = client["erp_system"]

# -----------------------------
# 🔒 Helper: Hash Password
# -----------------------------
def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

# -----------------------------
# 📌 Collections
# -----------------------------
users_col = db["users"]
user_mgmt_col = db["user_management"]
lead_mgmt_col = db["lead_management"]

# -----------------------------
# 👑 Insert Super Admin
# -----------------------------
super_admin = {
    "username": "superadmin",
    "email": "superadmin@erp.com",
    "password": hash_password("Super@123"),   # hashed password
    "role": "super_admin",
    "status": "active",
    "created_at": datetime.utcnow(),
    "updated_at": datetime.utcnow()
}

super_admin_id = users_col.insert_one(super_admin).inserted_id
print(f"Super Admin created with ID: {super_admin_id}")

# -----------------------------
# 🏢 Insert Management Admin
# -----------------------------
management_admin = {
    "username": "clientadmin",
    "email": "clientadmin@erp.com",
    "password": hash_password("Client@123"),
    "role": "management_admin",
    "status": "active",
    "created_at": datetime.utcnow(),
    "updated_at": datetime.utcnow()
}

management_admin_id = users_col.insert_one(management_admin).inserted_id
print(f"Management Admin created with ID: {management_admin_id}")

# -----------------------------
# 👤 Insert User
# -----------------------------
user = {
    "username": "user1",
    "email": "user1@erp.com",
    "password": hash_password("User@123"),
    "role": "user",
    "status": "active",
    "created_at": datetime.utcnow(),
    "updated_at": datetime.utcnow()
}

user_id = users_col.insert_one(user).inserted_id
print(f"User created with ID: {user_id}")

# -----------------------------
# 📇 Add User Profile (user_management)
# -----------------------------
user_profile = {
    "user_id": user_id,
    "full_name": "John Doe",
    "phone": "+91-9876543210",
    "department": "Sales",
    "designation": "Executive",
    "reporting_to": management_admin_id,
    "permissions": ["view_leads", "edit_leads"],
    "created_at": datetime.utcnow(),
    "updated_at": datetime.utcnow()
}

user_profile_id = user_mgmt_col.insert_one(user_profile).inserted_id
print(f"User profile created with ID: {user_profile_id}")

# -----------------------------
# 📊 Insert Lead (lead_management)
# -----------------------------
lead = {
    "lead_name": "Ramesh Kumar",
    "company": "ABC Pvt Ltd",
    "email": "ramesh@abc.com",
    "phone": "+91-9988776655",
    "status": "new",  # new | contacted | qualified | won | lost
    "assigned_to": user_profile_id,
    "created_by": management_admin_id,
    "notes": [
        {
            "note": "Spoke with client, interested in demo",
            "created_by": management_admin_id,
            "created_at": datetime.utcnow()
        }
    ],
    "created_at": datetime.utcnow(),
    "updated_at": datetime.utcnow()
}

lead_id = lead_mgmt_col.insert_one(lead).inserted_id
print(f"Lead created with ID: {lead_id}")