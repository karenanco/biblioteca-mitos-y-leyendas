from django.shortcuts import get_object_or_404, render

from django.db.models import Count
from mitos.models import Continente, MitoLeyenda, Pais


def home(request):
    """Home page view showing continents overview from database."""
    continentes = Continente.objects.annotate(pais_count=Count("paises"))
    return render(request, "mitos/home.html", {"continents": continentes})


def biblioteca_home(request):
    """Library dashboard — browse all countries grouped by continent."""
    continentes = Continente.objects.all().prefetch_related("paises__mitos")
    context = {
        "continentes": continentes,
        "total_paises": Pais.objects.count(),
        "total_mitos": MitoLeyenda.objects.count(),
    }
    return render(request, "mitos/biblioteca_home.html", context)


def detalle_libro_pais(request, pais_id):
    """Country detail — open book view showing all myths for a country."""
    pais = get_object_or_404(Pais.objects.prefetch_related("mitos"), id=pais_id)
    mitos = pais.mitos.all()
    context = {
        "pais": pais,
        "mitos": mitos,
    }
    return render(request, "mitos/detalle_libro.html", context)
