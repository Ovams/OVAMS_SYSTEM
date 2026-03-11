from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # On connecte le projet à votre application 'gestion'
    path('', include('gestion.urls')), 
]