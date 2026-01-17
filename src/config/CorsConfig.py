from flask import Flask
from flask_cors import CORS


def config_cors(app: Flask) -> None:
    origins = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:12183",
        "http://127.0.0.1:12183",
    ]
    methods = ["GET", "POST", "PUT", "PATCH", "DELETE"]
    CORS(app, resources={r"/*": {"origins": origins, "methods": methods}})
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///.database.db"
