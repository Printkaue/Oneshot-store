from flask import Flask, jsonify, request, Blueprint
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
from supabase import create_client
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token

login_bp = Blueprint("login", __name__, url_prefix="/login")
load_dotenv()

supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_SERVICE_ROLE_KEY"))


@login_bp.route("/", methods=["POST"])
def fazerlogin():
    data = request.get_json()
    nome = data.get("nome")
    senha = data.get("senha")

    user = supabase.from_("usuarios") \
    .select("*")\
    .eq("nome", nome)\
    .single()\
    .execute()

    if not user.data:
        return jsonify({"status": "erro", "msg": "usuario não encontrado"}), 401
    
    if not check_password_hash(user.data["senha"], str(senha)):
        return jsonify({"status": "erro", "msg": "senha incorreta"}), 401
    
    token = create_access_token(identity=user.data["id"])

    return jsonify({"token": token}), 200
