
from flask import Flask, jsonify
from flask_cors import CORS
from routes.hr_routes import hr_bp
import os

app = Flask(__name__)

# =========================
# JWT CONFIGURATION
# =========================

app.config["SECRET_KEY"] = os.environ.get("JWT_SECRET_KEY")

app.config["JWT_SECRET_KEY"] = os.environ.get("JWT_SECRET_KEY")

app.config["JWT_ALGORITHM"] = "HS256"
app.config["JWT_EXPIRATION_HOURS"] = 8

# =========================
# CORS CONFIGURATION
# =========================

frontend_url = os.environ.get(
    "FRONTEND_URL",
    "http://localhost:5173"
)

CORS(
    app,
    resources={
        r"/api/*": {
            "origins": [
                frontend_url,
                "http://localhost:5173",
                "http://127.0.0.1:5173"
            ]
        }
    },
    allow_headers=[
        "Content-Type",
        "Authorization"
    ],
    methods=[
        "GET",
        "POST",
        "PUT",
        "DELETE",
        "OPTIONS"
    ],
    supports_credentials=False,
    max_age=600
)

# =========================
# REGISTER HR BLUEPRINT
# =========================

app.register_blueprint(
    hr_bp,
    url_prefix="/api/hr"
)

# =========================
# HOME ROUTE
# =========================

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "success": True,
        "message": "AKTWINS Employee Management Backend Running"
    }), 200

# =========================
# HEALTH CHECK
# =========================

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "success": True,
        "message": "Backend is working"
    }), 200

# =========================
# RUN APPLICATION
# =========================

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
