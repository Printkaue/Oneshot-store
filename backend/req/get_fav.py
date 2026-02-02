from flask import Flask, jsonify, request, Blueprint
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
from supabase import create_client
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

get_fav_pb = Blueprint("getfav", __name__, url_prefix="/getfav")
load_dotenv()

supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_SERVICE_ROLE_KEY"))

@get_fav_pb.route("/", methods=["POST"])
@jwt_required()
def get_fav():
    user_id = get_jwt_identity()

    if not user_id:
        return jsonify({"status": "erro"}), 401
    
    try:
        favoritos_res = supabase.from_("favorites").select("*").eq("user_id", user_id).execute()
        produtos_id = [f["product_id"] for f in favoritos_res.data]
        favoritos = supabase.from_("Produtos").select("*").in_("id", produtos_id).execute()

        return jsonify({"status": "ok", "favoritos": favoritos.data}), 200
    
    except Exception as e:
        return jsonify({"status": "erro"}), 500