from flask import Flask, jsonify, request, Blueprint
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
from supabase import create_client
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

getprofile_pb = Blueprint("getpr", __name__, url_prefix="/getpr")
load_dotenv()

supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_SERVICE_ROLE_KEY"))

@getprofile_pb.route("/", methods=["POST"])
@jwt_required()
def get_dados():
    user_id = get_jwt_identity()

    if not user_id:
        return jsonify({"status": "erro"}), 401
    

    try:
        dados = supabase.from_("usuarios").select("*").eq("id", user_id).execute()
        favoritos = supabase.from_("favorites").select("*").eq("user_id", user_id).execute()
        produtos_id = [f["product_id"] for f in favoritos.data]

        fav = []
        if produtos_id:
            fav_res = supabase.from_("Produtos").select("*").in_("id", produtos_id).execute()

        fav = fav_res.data

        resposta = {"nome": dados.data[0]["nome"], "fav": fav}

        return jsonify({"status": "ok", "dados": resposta}), 200
    
    except Exception as e:
        return jsonify({"status": "erro"}), 500


