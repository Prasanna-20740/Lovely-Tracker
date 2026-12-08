
import os

from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv

load_dotenv()

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    @app.route("/")
    def home():
        return jsonify({
            "project": "Lovely Tracker",
            "message": "Welcome to Lovely Tracker API",
            "status": "Running"
        })

    @app.route("/api/health")
    def health():
        try:
            db.session.execute(db.text("SELECT 1"))
            return jsonify({
                "application": "Lovely Tracker",
                "database": "connected",
                "status": "healthy"
            }), 200
        except Exception:
            db.session.rollback()
            return jsonify({
                "application": "Lovely Tracker",
                "database": "disconnected",
                "status": "unhealthy"
            }), 503

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
