from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from database import db, Usuario
from functools import wraps
from flask import jsonify

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        try:
            verify_jwt_in_request()
            usuario_id = get_jwt_identity()
            usuario = db.session.get(Usuario, usuario_id)
            if not usuario or usuario.estado != 'activo':
                return {'error': 'Usuario no encontrado o inactivo'}, 401
        except:
            return {'error': 'Token inválido o expirado'}, 401
        return f(*args, **kwargs)
    return decorated

def rol_required(roles_permitidos):
    def decorator(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            try:
                verify_jwt_in_request()
                usuario_id = get_jwt_identity()
                usuario = db.session.get(Usuario, usuario_id)
                if not usuario or usuario.rol.nombre not in roles_permitidos:
                    return {'error': 'Acceso denegado: rol insuficiente'}, 403
            except:
                return {'error': 'Token inválido'}, 401
            return f(*args, **kwargs)
        return decorated
    return decorator