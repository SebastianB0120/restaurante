from .auth import auth_bp
from .admin import admin_bp
from .mesero import mesero_bp
from .cajero import cajero_bp

__all__ = ['auth_bp', 'admin_bp', 'mesero_bp', 'cajero_bp']