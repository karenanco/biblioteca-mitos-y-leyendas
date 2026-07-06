from django.contrib import admin

from .models import Continente, MitoLeyenda, Pais


@admin.register(Continente)
class ContinenteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'get_nombre_display')
    search_fields = ('nombre',)


@admin.register(Pais)
class PaisAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'continente', 'codigo_iso')
    list_filter = ('continente',)
    search_fields = ('nombre', 'codigo_iso')


@admin.register(MitoLeyenda)
class MitoLeyendaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'pais', 'descripcion')
    list_filter = ('pais__continente', 'pais')
    search_fields = ('titulo', 'descripcion')
