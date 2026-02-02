from flask import Flask, jsonify, request
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
from supabase import create_client
from dotenv import load_dotenv

app = Flask(__name__)
CORS(app)
load_dotenv()

if __name__ == "__main__":
    app.run()