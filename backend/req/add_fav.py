from flask import Flask, jsonify, request, Blueprint
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
from supabase import create_client
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

add_fav_pb = Blueprint("addfav", __name__, url_prefix="/addfav")
load_dotenv()

supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_SERVICE_ROLE_KEY"))

@add_fav_pb.route("/", methods=["POST"])
@jwt_required()
def adicionar_favorito():
    user_id = get_jwt_identity()
    data = request.get_json()
    pro_id = data.get("id")

    if not user_id or not pro_id:
        return jsonify({"status": "erro"}), 401
    
    try:
        response = supabase.from_("favorites").insert({
            "user_id": user_id,
            "product_id": pro_id
        }).execute()

        return jsonify({"status": "ok"}), 200
    except Exception as e:
        return jsonify({"status": "erro"}), 500