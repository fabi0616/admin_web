from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_pqrs, name='lista_pqrs'),
    path('agregar/', views.agregar_pqrs, name='agregar_pqrs'),
    path('editar/<int:id>/', views.editar_pqrs, name='editar_pqrs'),
    path('eliminar/<int:id>/', views.eliminar_pqrs, name='eliminar_pqrs'),
]