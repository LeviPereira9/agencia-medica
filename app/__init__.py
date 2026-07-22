from flask import Flask
from dotenv import load_dotenv
import os

def create_app():
    load_dotenv()

    app = Flask(__name__)

    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

    from app.agenda.routes import agenda_bp
    from app.auth.routes import auth_bp

    app.register_blueprint(agenda_bp)
    app.register_blueprint(auth_bp)

    return app