from flask import Flask
from flask_migrate import Migrate
from app.models import db
from app.routes import api_bp
from app.config import config_by_name   # ← add this
import os

def create_app(config_name=None):
    app = Flask(__name__)

    # Use FLASK_ENV or default to development
    config_name = config_name or os.getenv("FLASK_ENV", "development")
    app.config.from_object(config_by_name[config_name])

    db.init_app(app)
    Migrate(app, db)
    app.register_blueprint(api_bp)

    return app

# Keep this so `flask` CLI and `python -m app.app` still work
app = create_app()

if __name__ == "__main__":
    app.run(port=5555, debug=True)