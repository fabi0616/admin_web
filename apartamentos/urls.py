from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_apartamentos, name='lista_apartamentos'),
    path('agregar/', views.agregar_apartamento, name='agregar_apartamento'),
    path('editar/<int:id>/', views.editar_apartamento, name='editar_apartamento'),
    path('eliminar/<int:id>/', views.eliminar_apartamento, name='eliminar_apartamento'),
]
