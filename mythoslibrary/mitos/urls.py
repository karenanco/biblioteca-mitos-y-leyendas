from django.urls import path

from mitos import views

urlpatterns = [
    path("", views.home, name="home"),
    path("biblioteca/", views.biblioteca_home, name="biblioteca_home"),
    path("biblioteca/pais/<int:pais_id>/", views.detalle_libro_pais, name="detalle_libro_pais"),
]
