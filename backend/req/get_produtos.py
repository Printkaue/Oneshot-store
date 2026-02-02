from flask import Flask, jsonify, request, Blueprint
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
from supabase import create_client
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

getp_pb = Blueprint("getp", __name__, url_prefix="/getp")
load_dotenv()

supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_SERVICE_ROLE_KEY"))

@getp_pb.route("/", methods=["POST"])
@jwt_required()
def get_produtos():
    try:
        produtos = supabase.from_("Produtos").select("*").execute()
        return jsonify({"status": "ok", "produtos": produtos.data}), 200
    except Exception as e:
        return jsonify({"status": "erro"}), 500