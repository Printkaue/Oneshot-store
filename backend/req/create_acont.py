from flask import Flask, jsonify, request, Blueprint
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
from supabase import create_client
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash, check_password_hash

create_acont_pb = Blueprint("create", __name__, url_prefix="/create")
load_dotenv()

supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_SERVICE_ROLE_KEY"))

@create_acont_pb.route("/", methods=["POST"])
def criar_conta():
    data = request.get_json()

    nome = data.get("nome")
    senha = data.get("senha")

    senha_h = generate_password_hash(senha)

    if not nome or not senha:
        return jsonify({"status": "erro"}), 400
    
    try:
        response = supabase.from_("usuarios").insert({
            "nome": nome,
            "senha": senha_h
        }).execute()

        return jsonify({"status": "ok"}), 200

    except Exception as e:
        return jsonify({"status": "erro"}), 500
