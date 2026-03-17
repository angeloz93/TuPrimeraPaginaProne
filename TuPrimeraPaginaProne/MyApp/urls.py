# MODULO PARA LAS URLS

from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name="inicio"),
    path('formularios/', views.formularios, name="formularios"),
    path('buscar/', views.buscar_post, name="buscar_post"),
    path('resultados/', views.resultados_busqueda, name="resultados_busqueda"),
]