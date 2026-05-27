from flask import Blueprint, request, jsonify
from flask_jwt_extended import get_jwt_identity
from database import db, Usuario, Orden, Factura
from middleware.auth import token_required, rol_required

cajero_bp = Blueprint('cajero', __name__, url_prefix='/api/cajero')

@cajero_bp.route('/dashboard', methods=['GET'])
@token_required
@rol_required(['Cajero'])
def dashboard():
    usuario_id = get_jwt_identity()
    usuario = db.session.get(Usuario, usuario_id)
    return {
        'mensaje': '✅ Bienvenido Cajero',
        'usuario': usuario.nombre,
        'acceso': ['Consultar Órdenes Pendientes', 'Generar Facturas', 'Registrar Pagos', 'Historial de Ventas']
    }, 200

@cajero_bp.route('/ordenes-pendientes', methods=['GET'])
@token_required
@rol_required(['Cajero'])
def ordenes_pendientes():
    ordenes = Orden.query.filter_by(estado='entregada').all()
    return {'ordenes': [{'id': o.id, 'mesa_id': o.mesa_id, 'estado': o.estado, 'total': o.total} for o in ordenes]}, 200

@cajero_bp.route('/facturas', methods=['POST'])
@token_required
@rol_required(['Cajero'])
def generar_factura():
    usuario_id = get_jwt_identity()
    data = request.get_json()
    nueva_factura = Factura(
        orden_id=data.get('orden_id'),
        cajero_id=usuario_id,
        subtotal=data.get('subtotal'),
        impuesto=data.get('impuesto'),
        total=data.get('subtotal', 0) + data.get('impuesto', 0)
    )
    db.session.add(nueva_factura)
    db.session.commit()
    return {'mensaje': '✅ Factura generada', 'factura_id': nueva_factura.id}, 201

@cajero_bp.route('/historial', methods=['GET'])
@cajero_bp.route('/historial', methods=['GET'])
@token_required
@rol_required(['Cajero'])
def historial_ventas():
    facturas = Factura.query.order_by(Factura.created_at.desc()).limit(50).all()
    return {'historial': [{'id': f.id, 'orden_id': f.orden_id, 'total': f.total, 'estado_pago': f.estado_pago} for f in facturas]}, 200

@cajero_bp.route('/pagar/<int:factura_id>', methods=['PUT'])
@token_required
@rol_required(['Cajero'])
def registrar_pago(factura_id):
    factura = db.session.get(Factura, factura_id)
    if not factura:
        return {'error': 'Factura no encontrada'}, 404
    factura.estado_pago = 'pagado'
    db.session.commit()
    return {'mensaje': '✅ Pago registrado'}, 200