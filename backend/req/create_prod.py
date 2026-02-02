from flask import Flask, jsonify, request, Blueprint
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
from supabase import create_client
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash, check_password_hash

createp_pb = Blueprint("createp", __name__, url_prefix="/createp")
load_dotenv()

supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_SERVICE_ROLE_KEY"))

@createp_pb.route("/", methods=["POST"])
def criar_produto():
    data = request.get_json()
    nome = data.get("nome")
    preco = data.get("preco")
    descricao = data.get("descricao")
    url_image = data.get("url_image")

    if not nome or not preco or not descricao or not url_image:
        return jsonify({"status": "erro"}), 401
    
    try:
        response = supabase.from_("Produtos").insert({
            "nome": nome,
            "preco": preco,
            "descricao": descricao,
            "image_url": url_image
        }).execute()

        return jsonify({"status": "ok"}), 200
    
    except Exception as e:
        return jsonify({"status": "erro"}), 500