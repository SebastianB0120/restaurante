from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from database import db, Usuario, Rol
from werkzeug.security import check_password_hash, generate_password_hash
from datetime import timedelta

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    
    if not email or not password:
        return {'error': 'Email y contraseña requeridos'}, 400
    
    usuario = Usuario.query.filter_by(email=email, estado='activo').first()
    
    if not usuario or not check_password_hash(usuario.password, password):
        return {'error': 'Credenciales inválidas'}, 401
    
    access_token = create_access_token(
        identity=usuario.id,
        additional_claims={'rol': usuario.rol.nombre},
        expires_delta=timedelta(hours=24)
    )
    
    return {
        'mensaje': '✅ Login exitoso',
        'token': access_token,
        'usuario': {
            'id': usuario.id,
            'nombre': usuario.nombre,
            'email': usuario.email,
            'rol': usuario.rol.nombre
        }
    }, 200

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    nombre = data.get('nombre')
    email = data.get('email')
    password = data.get('password')
    rol_id = data.get('rol_id')
    
    if not all([nombre, email, password, rol_id]):
        return {'error': 'Todos los campos son requeridos'}, 400
    
    if Usuario.query.filter_by(email=email).first():
        return {'error': 'El email ya está registrado'}, 400
    
    rol = db.session.get(Rol, rol_id)
    if not rol:
        return {'error': 'Rol no encontrado'}, 404
    
    nuevo_usuario = Usuario(
        nombre=nombre,
        email=email,
        password=generate_password_hash(password),
        rol_id=rol_id
    )
    
    db.session.add(nuevo_usuario)
    db.session.commit()
    
    return {'mensaje': '✅ Usuario creado exitosamente'}, 201