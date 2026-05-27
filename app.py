from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from config import Config
from database import db, migrate
from routes import auth_bp, admin_bp, mesero_bp, cajero_bp

app = Flask(__name__)
app.config.from_object(Config)

# Inicializar extensiones
db.init_app(app)
migrate.init_app(app, db)
JWTManager(app)
CORS(app)

# Registrar blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(mesero_bp)
app.register_blueprint(cajero_bp)

@app.route('/', methods=['GET'])
def index():
    return {'mensaje': '✅ API Sistema de Restaurante - Roles y Control de Acceso'}, 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='localhost', port=5000)