from app import app, db
from database import Rol, Usuario
from werkzeug.security import generate_password_hash

with app.app_context():
    db.create_all()
    
    # Crear roles si no existen
    if not Rol.query.filter_by(nombre='Administrador').first():
        roles = [
            Rol(nombre='Administrador', descripcion='Control total del sistema'),
            Rol(nombre='Mesero', descripcion='Gestión de mesas y órdenes'),
            Rol(nombre='Cajero', descripcion='Gestión de pagos y facturas')
        ]
        db.session.add_all(roles)
        db.session.commit()
    
    # Crear usuario administrador si no existe
    if not Usuario.query.filter_by(email='admin@restaurante.com').first():
        admin_rol = Rol.query.filter_by(nombre='Administrador').first()
        admin = Usuario(
            nombre='Admin',
            email='admin@restaurante.com',
            password=generate_password_hash('admin123'),
            rol_id=admin_rol.id
        )
        db.session.add(admin)
        db.session.commit()
    
    print('✅ Base de datos inicializada correctamente')