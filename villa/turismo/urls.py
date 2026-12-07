from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('gastronomia', views.gastronomia, name='gastronomia'),
    path('costumbres', views.costumbres, name='costumbres'),
    path('artesanias', views.artesanias, name='artesanias'),
    path('turismo', views.turismo, name='turismo'),
    path('ubicacion', views.ubicacion, name='ubicacion'),
    path('buscar', views.buscar, name='buscar'),
    path('formulario', views.formulario, name='formulario'),
    path('boleto/<uuid:token>/', views.boleto_comentario, name='boleto_comentario'),
    path('solicitudes', views.lista_solicitudes, name='solicitudes'),
    path('solicitudes/editar/<int:id>/', views.editar_solicitud, name='editar_solicitud'),
    path('solicitudes/eliminar/<int:id>/', views.eliminar_solicitud, name='eliminar_solicitud'),
    path('recetas', views.recetas, name='recetas'),
    path('mas-artesanias', views.mas_artesanias, name='mas_artesanias'),
    path('galeria', views.galeria, name='galeria'),
    path('mas_tradicion', views.mas_tradicion, name='mas_tradicion'),
    
    path('registro/', views.registrarse, name='registrarse'),
    path('iniciar-sesion/', views.iniciar_sesion, name='iniciar_sesion'),
    path('mis-solicitudes/', views.mis_solicitudes, name='mis_solicitudes'),

]
