from flask import Blueprint, request, jsonify
from flask_jwt_extended import get_jwt_identity
from database import db, Usuario, Mesa, Plato, Orden, Cliente
from middleware.auth import token_required, rol_required

mesero_bp = Blueprint('mesero', __name__, url_prefix='/api/mesero')

@mesero_bp.route('/dashboard', methods=['GET'])
@token_required
@rol_required(['Mesero'])
def dashboard():
    usuario_id = get_jwt_identity()
    usuario = db.session.get(Usuario, usuario_id)
    return {
        'mensaje': '✅ Bienvenido Mesero',
        'usuario': usuario.nombre,
        'acceso': ['Consultar Mesas', 'Registrar Órdenes', 'Actualizar Órdenes', 'Visualizar Menú']
    }, 200

@mesero_bp.route('/mesas', methods=['GET'])
@token_required
@rol_required(['Mesero'])
def listar_mesas():
    mesas = Mesa.query.all()
    return {'mesas': [{'id': m.id, 'numero': m.numero, 'capacidad': m.capacidad, 'estado': m.estado} for m in mesas]}, 200

@mesero_bp.route('/menu', methods=['GET'])
@token_required
@rol_required(['Mesero'])
def ver_menu():
    platos = Plato.query.filter_by(disponible=True).all()
    return {'menu': [{'id': p.id, 'nombre': p.nombre, 'precio': p.precio, 'categoria': p.categoria} for p in platos]}, 200

@mesero_bp.route('/ordenes', methods=['POST'])
@token_required
@rol_required(['Mesero'])
def crear_orden():
    usuario_id = get_jwt_identity()
    data = request.get_json()
    nueva_orden = Orden(
        mesa_id=data.get('mesa_id'),
        cliente_id=data.get('cliente_id'),
        mesero_id=usuario_id,
        estado='pendiente'
    )
    db.session.add(nueva_orden)
    db.session.commit()
    return {'mensaje': '✅ Orden registrada', 'orden_id': nueva_orden.id}, 201

@mesero_bp.route('/ordenes/<int:orden_id>', methods=['PUT'])
@token_required
@rol_required(['Mesero'])
def actualizar_orden(orden_id):
    orden = db.session.get(Orden, orden_id)
    if not orden:
        return {'error': 'Orden no encontrada'}, 404
    data = request.get_json()
    orden.estado = data.get('estado', orden.estado)
    db.session.commit()
    return {'mensaje': '✅ Orden actualizada'}, 200