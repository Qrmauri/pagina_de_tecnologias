from django.urls import path
from . import views

app_name = "tecnologias"

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("listado/", views.listado, name="listado"),
    path("detalle/<int:tecnologia_id>/", views.detalle, name="detalle"),
    path("acerca/", views.acerca, name="acerca"),
]
