import cloudinary
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
# it gets the data from config.py For more security ^_^
    cloudinary.config(
        cloud_name = app.config['CLOUDINARY_CLOUD_NAME'],
        api_key    = app.config['CLOUDINARY_API_KEY'],
        api_secret = app.config['CLOUDINARY_API_SECRET'],
        secure     = True
    )

    from .routes.main   import main
    from .routes.auth   import auth_bp
    from .routes.items  import items_bp
    from .routes.orders import orders_bp

    app.register_blueprint(main)
    app.register_blueprint(auth_bp)
    app.register_blueprint(items_bp)
    app.register_blueprint(orders_bp)


    with app.app_context():
        try:
            db.create_all()
        except Exception as e:
            # TiDB / cloud DBs often deny CREATE TABLE to the app user.
            # Tables are managed via schema.sql instead — this is safe to ignore
            # as long as the tables already exist.
            print(f"[WARNING] db.create_all() skipped — {e}")

    return app
