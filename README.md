# 🍽️ Sistema de Información del Restaurante

Sistema completo con autenticación, roles y control de acceso basado en roles (RBAC) desarrollado en Python con Flask.

## 📋 Características

- ✅ Autenticación con JWT
- ✅ Control de acceso basado en roles (RBAC)
- ✅ 3 Roles: Administrador, Mesero, Cajero
- ✅ Base de datos MySQL
- ✅ API REST
- ✅ Middleware de verificación de permisos
- ✅ Gestión completa de clientes, mesas, platos, órdenes y facturas

## 🚀 Instalación

### 1. Requisitos
- Python 3.8+
- MySQL
- pip

### 2. Clonar el repositorio
```bash
git clone https://github.com/SebastianB0120/restaurante.git
cd restaurante
```

### 3. Crear entorno virtual
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

### 4. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 5. Configurar base de datos
- Crear BD en MySQL:
```sql
CREATE DATABASE restaurante_db;
```
- Editar `.env` con tus datos

### 6. Inicializar BD
```bash
python database_init.py
```

### 7. Ejecutar servidor
```bash
python app.py
```

El servidor estará en: `http://localhost:5000`

## 📚 Estructura del Proyecto

```
restaurante/
├── routes/
│   ├── __init__.py
│   ├── auth.py
│   ├── admin.py
│   ├── mesero.py
│   └── cajero.py
├── middleware/
│   └── auth.py
├── app.py
├── config.py
├── database.py
├── database_init.py
├── requirements.txt
├── .env
└── README.md
```

## 🔐 Roles y Permisos

### Administrador
- ✅ CRUD de clientes, empleados, mesas, platos, órdenes, facturas
- ✅ Crear usuarios y gestionar roles
- ✅ Acceso a reportes generales
- ✅ Gestionar información del restaurante

### Mesero
- ✅ Consultar mesas disponibles y ocupadas
- ✅ Registrar y actualizar órdenes
- ✅ Visualizar menú disponible
- ✅ Consultar información básica de clientes
- ✅ Asociar órdenes a mesas

### Cajero
- ✅ Consultar órdenes pendientes de pago
- ✅ Generar facturas
- ✅ Registrar pagos realizados
- ✅ Consultar historial de ventas
- ✅ Cerrar cuentas de mesas

## 🔑 Credenciales por Defecto

**Email:** admin@restaurante.com  
**Contraseña:** admin123

## 📡 Endpoints Principales

### Autenticación
- `POST /api/auth/login` - Iniciar sesión
- `POST /api/auth/register` - Registrar nuevo usuario

### Admin
- `GET /api/admin/dashboard` - Dashboard admin
- `GET /api/admin/usuarios` - Listar usuarios
- `GET /api/admin/roles` - Listar roles
- `GET/POST /api/admin/clientes` - CRUD Clientes
- `GET/POST /api/admin/mesas` - CRUD Mesas
- `GET/POST /api/admin/platos` - CRUD Platos

### Mesero
- `GET /api/mesero/dashboard` - Dashboard mesero
- `GET /api/mesero/mesas` - Listar mesas
- `GET /api/mesero/menu` - Visualizar menú
- `POST /api/mesero/ordenes` - Crear orden
- `PUT /api/mesero/ordenes/<id>` - Actualizar orden

### Cajero
- `GET /api/cajero/dashboard` - Dashboard cajero
- `GET /api/cajero/ordenes-pendientes` - Órdenes pendientes
- `POST /api/cajero/facturas` - Generar factura
- `GET /api/cajero/historial` - Historial de ventas
- `PUT /api/cajero/pagar/<id>` - Registrar pago

## 🔄 Ramas del Proyecto

- `main` - Rama principal (producción)
- `develop` - Rama de desarrollo
- `feature/login-crud` - Implementación de login y CRUD
- `feature/roles-manager` - Implementación de roles y control de acceso

## 📝 Notas Importantes

- Las contraseñas están hasheadas con bcrypt
- Los tokens JWT expiran en 24 horas
- El middleware verifica el rol antes de permitir acceso
- Las solicitudes requieren token en el header: `Authorization: Bearer <token>`

## 🧪 Pruebas

Usa Postman o Thunder Client para probar los endpoints:

1. **Login:**
```json
POST http://localhost:5000/api/auth/login
{
  "email": "admin@restaurante.com",
  "password": "admin123"
}
```

2. **Acceder a recurso protegido:**
```
GET http://localhost:5000/api/admin/dashboard
Headers: Authorization: Bearer <token_obtenido>
```

## 👨‍💻 Autor

SebastianB0120

## 📄 Licencia

MIT