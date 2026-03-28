from django.urls import path
from . import views

urlpatterns = [
    path("nuevo/", views.crear_cliente, name="crear_cliente"),
]
