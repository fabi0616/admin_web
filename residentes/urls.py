from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('residentes/', views.lista_residentes, name='lista_residentes'),
    path('agregar/', views.agregar_residente, name='agregar_residente'),
    path('editar/<int:id>/', views.editar_residente, name='editar_residente'),
    path('eliminar/<int:id>/', views.eliminar_residente, name='eliminar_residente'),
]