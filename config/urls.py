from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('residentes.urls')),
    path('apartamentos/', include('apartamentos.urls')),
    path('pagos/', include('pagos.urls')),
    path('pqrs/', include('pqrs.urls')),
    path('comunicados/', include('comunicados.urls')),
]