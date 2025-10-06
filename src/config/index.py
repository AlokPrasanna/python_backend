# ---------- Custom Configuration Module ----------
import os
from dotenv import load_dotenv

# Load environment variables from a .env file
load_dotenv()   

class Config:
    ENVIRONMENT = os.getenv('ENVIRONMENT')
    PORT = int(os.getenv('PORT'))
    MONGODB_URI = os.getenv('MONGODB_URI')
    JWT_SECRET = os.getenv('JWT_SECRET')

config = Config()