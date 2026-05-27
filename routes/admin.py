from flask import Blueprint, request, jsonify
from flask_jwt_extended import get_jwt_identity
from database import db, Usuario, Rol, Cliente, Mesa, Plato, Orden, Factura
from middleware.auth import token_required, rol_required
from werkzeug.security import generate_password_hash

admin_bp = Blueprint('admin', __name__, url_prefix='/api/admin')

@admin_bp.route('/dashboard', methods=['GET'])
@token_required
@rol_required(['Administrador'])
def dashboard():
    usuario_id = get_jwt_identity()
    usuario = db.session.get(Usuario, usuario_id)
    return {
        'mensaje': '✅ Bienvenido Administrador',
        'usuario': usuario.nombre,
        'acceso': ['CRUD Clientes', 'CRUD Empleados', 'CRUD Mesas', 'CRUD Platos', 'CRUD Órdenes', 'CRUD Facturas']
    }, 200

# CRUD Clientes
@admin_bp.route('/clientes', methods=['GET'])
@token_required
@rol_required(['Administrador'])
def listar_clientes():
    clientes = Cliente.query.all()
    return {'clientes': [{'id': c.id, 'nombre': c.nombre, 'email': c.email} for c in clientes]}, 200

@admin_bp.route('/clientes', methods=['POST'])
@token_required
@rol_required(['Administrador'])
def crear_cliente():
    data = request.get_json()
    nuevo_cliente = Cliente(
        nombre=data.get('nombre'),
        email=data.get('email'),
        telefono=data.get('telefono'),
        direccion=data.get('direccion')
    )
    db.session.add(nuevo_cliente)
    db.session.commit()
    return {'mensaje': '✅ Cliente creado'}, 201

# CRUD Mesas
@admin_bp.route('/mesas', methods=['GET'])
@token_required
@rol_required(['Administrador'])
def listar_mesas():
    mesas = Mesa.query.all()
    return {'mesas': [{'id': m.id, 'numero': m.numero, 'capacidad': m.capacidad, 'estado': m.estado} for m in mesas]}, 200

@admin_bp.route('/mesas', methods=['POST'])
@token_required
@rol_required(['Administrador'])
def crear_mesa():
    data = request.get_json()
    nueva_mesa = Mesa(
        numero=data.get('numero'),
        capacidad=data.get('capacidad')
    )
    db.session.add(nueva_mesa)
    db.session.commit()
    return {'mensaje': '✅ Mesa creada'}, 201

# CRUD Platos
@admin_bp.route('/platos', methods=['GET'])
@token_required
@rol_required(['Administrador'])
def listar_platos():
    platos = Plato.query.all()
    return {'platos': [{'id': p.id, 'nombre': p.nombre, 'precio': p.precio} for p in platos]}, 200

@admin_bp.route('/platos', methods=['POST'])
@token_required
@rol_required(['Administrador'])
def crear_plato():
    data = request.get_json()
    nuevo_plato = Plato(
        nombre=data.get('nombre'),
        descripcion=data.get('descripcion'),
        precio=data.get('precio'),
        categoria=data.get('categoria')
    )
    db.session.add(nuevo_plato)
    db.session.commit()
    return {'mensaje': '✅ Plato creado'}, 201

# Gestionar Usuarios y Roles
@admin_bp.route('/usuarios', methods=['GET'])
@token_required
@rol_required(['Administrador'])
def listar_usuarios():
    usuarios = Usuario.query.all()
    return {'usuarios': [{'id': u.id, 'nombre': u.nombre, 'email': u.email, 'rol': u.rol.nombre} for u in usuarios]}, 200

@admin_bp.route('/roles', methods=['GET'])
@token_required
@rol_required(['Administrador'])
def listar_roles():
    roles = Rol.query.all()
    return {'roles': [{'id': r.id, 'nombre': r.nombre, 'descripcion': r.descripcion} for r in roles]}, 200