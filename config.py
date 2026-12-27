import os
from dotenv import load_dotenv

load_dotenv()

class Config:

    SECRET_KEY = os.getenv("SECRET_KEY")
    DB_USER = os.getenv("POSTGRE_USER")
    DB_PASS = os.getenv("POSTGRE_PASS")
    DB_PORT = os.getenv("POSTGRE_PORT")
    DB_HOST = os.getenv("POSTGRE_HOST")
    DB_NAME = os.getenv("DB")

    SQLALCHEMY_DATABASE_URI = (
        f"postgresql+psycopg://{DB_USER}:{DB_PASS}"
        f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
