import os

class Config:
    SECRET_KEY = 'Dummy_Test_project_secret'

    # ── My DB on TIDB (SQL) ────────────────────────────────
    SQLALCHEMY_DATABASE_URI = (
        "mysql+pymysql://17jiKAbgK6WuyND.root:Jl64I6MgyWDDC70I"
        "@gateway01.us-east-1.prod.aws.tidbcloud.com:4000/marketplace"
        "?ssl_ca=isrgrootx1.pem&ssl_verify_cert=true"
    )

    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,
        "pool_recycle": 300,
    }
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # ── Cloudinary (Files Storage) ─────────────────────────────────────────
    CLOUDINARY_CLOUD_NAME = "dy3femza1"
    CLOUDINARY_API_KEY    = "864714859148943"
    CLOUDINARY_API_SECRET = "Fk1tS2G-GPXWrR9BH8mdvWLynnc"
