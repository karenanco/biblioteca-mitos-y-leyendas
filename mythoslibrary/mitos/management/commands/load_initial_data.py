"""
Management command to load initial data (continents, countries, and myths)
from the fixtures/initial_data.json fixture file.

Usage:
    python manage.py load_initial_data
"""

from django.core.management import BaseCommand, call_command
from django.db import transaction

from mitos.models import Continente, Pais, MitoLeyenda


class Command(BaseCommand):
    """Load initial data fixture with continents, countries, and myths."""

    help = "Loads initial data (continents, countries, and myths) from fixtures."

    def handle(self, *args, **options):
        # ── Check if data already exists ───────────────────────────────
        existing_continentes = Continente.objects.count()
        existing_paises = Pais.objects.count()
        existing_mitos = MitoLeyenda.objects.count()

        if existing_continentes > 0 or existing_paises > 0 or existing_mitos > 0:
            self.stdout.write(
                self.style.WARNING(
                    f"Data already exists — Continentes: {existing_continentes}, "
                    f"Países: {existing_paises}, Mitos: {existing_mitos}."
                )
            )
            self.stdout.write(self.style.WARNING("Run with --force to reload."))
            return

        # ── Load fixture ──────────────────────────────────────────────
        fixture_path = "initial_data"
        try:
            with transaction.atomic():
                call_command("loaddata", fixture_path, verbosity=0)

            # Count loaded records
            continentes_count = Continente.objects.count()
            paises_count = Pais.objects.count()
            mitos_count = MitoLeyenda.objects.count()

            self.stdout.write(self.style.SUCCESS(
                f"Initial data loaded successfully:\n"
                f"  • {continentes_count} continentes\n"
                f"  • {paises_count} países\n"
                f"  • {mitos_count} mitos/leyendas"
            ))
        except Exception as exc:
            self.stderr.write(self.style.ERROR(
                f"Failed to load initial data: {exc}"
            ))
            raise
