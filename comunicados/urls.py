from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_comunicados, name='lista_comunicados'),
    path('agregar/', views.agregar_comunicado, name='agregar_comunicado'),
    path('editar/<int:id>/', views.editar_comunicado, name='editar_comunicado'),
    path('eliminar/<int:id>/', views.eliminar_comunicado, name='eliminar_comunicado'),
]
