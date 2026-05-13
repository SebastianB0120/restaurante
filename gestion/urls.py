from django.urls import path
from . import views 

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('clientes/', views.clientes, name='lista_clientes'),
    path('empleados/', views.empleados, name='lista_empleados'),
    path('mesas/', views.mesas, name='lista_mesas'),
    path('platos/crear/', views.plato_crear, name='plato_crear'),
    path('platos/<int:pk>/editar/', views.plato_editar, name='plato_editar'),
    path('platos/<int:pk>/eliminar/', views.plato_eliminar, name='plato_eliminar'),
    path('platos/', views.plato_lista, name='plato_lista'),
    path('ordenes/', views.ordenes, name='lista_ordenes'),
    path('facturas/', views.facturas, name='lista_facturas'),
]