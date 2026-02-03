from flask import Flask, jsonify, request, Blueprint
from flask_cors import CORS
import os
from req.login import login_bp
from req.create_acont import create_acont_pb
from req.add_fav import add_fav_pb
from req.create_prod import createp_pb
from req.get_produtos import getp_pb
from req.get_fav import get_fav_pb
from req.get_profile import getprofile_pb
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv

app = Flask(__name__)
load_dotenv()
CORS(app)
app.config["JWT_SECRET_KEY"] = os.getenv("KEY")
jwt = JWTManager(app)

app.register_blueprint(login_bp)
app.register_blueprint(create_acont_pb)
app.register_blueprint(createp_pb)
app.register_blueprint(add_fav_pb)
app.register_blueprint(getp_pb)
app.register_blueprint(get_fav_pb)
app.register_blueprint(getprofile_pb)


if __name__ == "__main__":
    app.run()