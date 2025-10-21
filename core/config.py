import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME = "Apartment Management API"
    DATABASE_URL = os.getenv("postgresql+psycopg://neondb_owner:npg_BkUtDCEx1TQ9@ep-falling-bonus-agr6lm0t-pooler.c-2.eu-central-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require")
    SECRET_KEY = os.getenv("201113", "secret")
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 30

settings = Settings()
