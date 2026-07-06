"""Comprehensive tests for MythosLibrary application.

Covers models, views, URLs, templatetags, admin registration,
and the loaded initial data fixture.
"""

from django.contrib.admin import site
from django.template import Template, Context
from django.test import TestCase
from django.urls import resolve, reverse

from mitos.admin import ContinenteAdmin, MitoLeyendaAdmin, PaisAdmin
from mitos.models import Continente, MitoLeyenda, Pais
from mitos.templatetags.mitos_extras import flag_url, flag_url_large

# =============================================================================
#  1.  MODEL TESTS  (unit)
# =============================================================================


class ContinenteModelTest(TestCase):
    """Unit tests for the Continente model."""

    @classmethod
    def setUpTestData(cls):
        cls.continente = Continente.objects.create(nombre="AM")

    # -- str ----------------------------------------------------------------

    def test_continente_str_returns_display_name(self):
        """__str__ should return the verbose display name (e.g. 'América')."""
        self.assertEqual(str(self.continente), "América")

    # -- unique constraint --------------------------------------------------

    def test_continente_nombre_is_unique(self):
        """Creating a second Continente with the same code should raise."""
        with self.assertRaises(Exception):
            Continente.objects.create(nombre="AM")

    # -- verbose names ------------------------------------------------------

    def test_continente_verbose_name(self):
        """Meta.verbose_name should be 'Continente'."""
        self.assertEqual(Continente._meta.verbose_name, "Continente")

    def test_continente_verbose_name_plural(self):
        """Meta.verbose_name_plural should be 'Continentes'."""
        self.assertEqual(Continente._meta.verbose_name_plural, "Continentes")

    # -- field attributes ---------------------------------------------------

    def test_continente_nombre_max_length(self):
        """nombre field should have max_length=2."""
        field = Continente._meta.get_field("nombre")
        self.assertEqual(field.max_length, 2)

    def test_continente_nombre_has_choices(self):
        """nombre field should define choices."""
        field = Continente._meta.get_field("nombre")
        self.assertIsNotNone(field.choices)
        self.assertGreater(len(field.choices), 0)

    def test_continente_all_choices_have_display_names(self):
        """Every choice code should resolve to a non-empty display name."""
        for code, display in Continente.NOMBRE_CHOICES:
            with self.subTest(code=code):
                self.assertTrue(display)


class PaisModelTest(TestCase):
    """Unit tests for the Pais model."""

    @classmethod
    def setUpTestData(cls):
        cls.continente = Continente.objects.create(nombre="AM")
        cls.pais = Pais.objects.create(
            nombre="Argentina",
            continente=cls.continente,
            codigo_iso="ARG",
        )

    # -- str ----------------------------------------------------------------

    def test_pais_str_returns_nombre(self):
        """__str__ should return the country name."""
        self.assertEqual(str(self.pais), "Argentina")

    # -- relationships ------------------------------------------------------

    def test_pais_belongs_to_continente(self):
        """Pais.continente should return the parent Continente."""
        self.assertIs(self.pais.continente, self.continente)

    def test_continente_has_paises_related_name(self):
        """Continente.paises should include the Pais instance."""
        self.assertIn(self.pais, self.continente.paises.all())

    # -- unique constraint --------------------------------------------------

    def test_pais_nombre_is_unique(self):
        """Creating a second Pais with the same name should raise."""
        with self.assertRaises(Exception):
            Pais.objects.create(
                nombre="Argentina",
                continente=self.continente,
            )

    # -- verbose names ------------------------------------------------------

    def test_pais_verbose_name(self):
        """Meta.verbose_name should be 'País'."""
        self.assertEqual(Pais._meta.verbose_name, "País")

    def test_pais_verbose_name_plural(self):
        """Meta.verbose_name_plural should be 'Países'."""
        self.assertEqual(Pais._meta.verbose_name_plural, "Países")

    # -- field attributes ---------------------------------------------------

    def test_pais_nombre_max_length(self):
        """nombre field should have max_length=100."""
        field = Pais._meta.get_field("nombre")
        self.assertEqual(field.max_length, 100)

    def test_pais_codigo_iso_optional(self):
        """codigo_iso field should allow null and blank."""
        field = Pais._meta.get_field("codigo_iso")
        self.assertTrue(field.null)
        self.assertTrue(field.blank)
        self.assertEqual(field.max_length, 3)

    def test_pais_codigo_iso_help_text(self):
        """codigo_iso should have a help text about ISO 3166-1 alpha-3."""
        field = Pais._meta.get_field("codigo_iso")
        self.assertIn("ISO", field.help_text)

    # -- cascade delete -----------------------------------------------------

    def test_deleting_continente_cascades_to_pais(self):
        """Deleting a Continente should delete its Paises."""
        pais_pk = self.pais.pk
        self.continente.delete()
        with self.assertRaises(Pais.DoesNotExist):
            Pais.objects.get(pk=pais_pk)


class MitoLeyendaModelTest(TestCase):
    """Unit tests for the MitoLeyenda model."""

    @classmethod
    def setUpTestData(cls):
        cls.continente = Continente.objects.create(nombre="AM")
        cls.pais = Pais.objects.create(
            nombre="Argentina",
            continente=cls.continente,
            codigo_iso="ARG",
        )
        cls.mito = MitoLeyenda.objects.create(
            titulo="El Pombero",
            pais=cls.pais,
            descripcion="Un duende protector de la naturaleza.",
        )

    # -- str ----------------------------------------------------------------

    def test_mitoleyenda_str_returns_titulo_pais(self):
        """__str__ should return 'titulo (pais)'."""
        expected = "El Pombero (Argentina)"
        self.assertEqual(str(self.mito), expected)

    # -- relationships ------------------------------------------------------

    def test_mitoleyenda_belongs_to_pais(self):
        """MitoLeyenda.pais should return the parent Pais."""
        self.assertIs(self.mito.pais, self.pais)

    def test_pais_has_mitos_related_name(self):
        """Pais.mitos should include the MitoLeyenda instance."""
        self.assertIn(self.mito, self.pais.mitos.all())

    def test_mito_reachable_through_continente(self):
        """A MitoLeyenda should be reachable via continente → paises → mitos."""
        self.assertIn(
            self.mito,
            self.continente.paises.first().mitos.all(),
        )

    # -- verbose names ------------------------------------------------------

    def test_mitoleyenda_verbose_name(self):
        """Meta.verbose_name should be 'Mito o Leyenda'."""
        self.assertEqual(MitoLeyenda._meta.verbose_name, "Mito o Leyenda")

    def test_mitoleyenda_verbose_name_plural(self):
        """Meta.verbose_name_plural should be 'Mitologías y Leyendas'."""
        self.assertEqual(
            MitoLeyenda._meta.verbose_name_plural,
            "Mitologías y Leyendas",
        )

    # -- field attributes ---------------------------------------------------

    def test_mitoleyenda_titulo_max_length(self):
        """titulo field should have max_length=150."""
        field = MitoLeyenda._meta.get_field("titulo")
        self.assertEqual(field.max_length, 150)

    def test_mitoleyenda_descripcion_has_help_text(self):
        """descripcion should have a help text."""
        field = MitoLeyenda._meta.get_field("descripcion")
        self.assertTrue(field.help_text)

    # -- cascade delete -----------------------------------------------------

    def test_deleting_pais_cascades_to_mitos(self):
        """Deleting a Pais should delete its MitoLeyendas."""
        mito_pk = self.mito.pk
        self.pais.delete()
        with self.assertRaises(MitoLeyenda.DoesNotExist):
            MitoLeyenda.objects.get(pk=mito_pk)

    # -- string representation max length -----------------------------------

    def test_mitoleyenda_str_length(self):
        """__str__ should not exceed a reasonable length."""
        result = str(self.mito)
        self.assertLessEqual(len(result), 200)


# =============================================================================
#  2.  VIEW TESTS  (integration)
# =============================================================================


class HomeViewTest(TestCase):
    """Tests for the home landing page view."""

    def test_home_view_returns_200(self):
        """GET / should return HTTP 200."""
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_home_view_uses_correct_template(self):
        """Home view should render 'mitos/home.html'."""
        response = self.client.get(reverse("home"))
        self.assertTemplateUsed(response, "mitos/home.html")

    def test_home_view_context_contains_continents(self):
        """Home view context should include a 'continents' list from DB."""
        response = self.client.get(reverse("home"))
        self.assertIn("continents", response.context)


class BibliotecaHomeViewTest(TestCase):
    """Tests for the biblioteca (library dashboard) view."""

    @classmethod
    def setUpTestData(cls):
        # Create two continents with a few countries & myths
        cls.cont_am = Continente.objects.create(nombre="AM")
        cls.cont_eu = Continente.objects.create(nombre="EU")
        cls.pais_ar = Pais.objects.create(
            nombre="Argentina", continente=cls.cont_am, codigo_iso="ARG",
        )
        cls.pais_br = Pais.objects.create(
            nombre="Brasil", continente=cls.cont_am, codigo_iso="BRA",
        )
        cls.pais_es = Pais.objects.create(
            nombre="España", continente=cls.cont_eu, codigo_iso="ESP",
        )
        MitoLeyenda.objects.create(
            titulo="Mito A", pais=cls.pais_ar,
            descripcion="Desc A",
        )
        MitoLeyenda.objects.create(
            titulo="Mito B", pais=cls.pais_ar,
            descripcion="Desc B",
        )
        MitoLeyenda.objects.create(
            titulo="Mito C", pais=cls.pais_es,
            descripcion="Desc C",
        )

    def test_biblioteca_home_returns_200(self):
        """GET /biblioteca/ should return HTTP 200."""
        response = self.client.get("/biblioteca/")
        self.assertEqual(response.status_code, 200)

    def test_biblioteca_home_uses_correct_template(self):
        """Biblioteca view should render 'mitos/biblioteca_home.html'."""
        response = self.client.get(reverse("biblioteca_home"))
        self.assertTemplateUsed(response, "mitos/biblioteca_home.html")

    def test_biblioteca_home_context_contains_continentes(self):
        """Context should include 'continentes' queryset."""
        response = self.client.get(reverse("biblioteca_home"))
        self.assertIn("continentes", response.context)
        continentes = list(response.context["continentes"])
        self.assertEqual(len(continentes), 2)

    def test_biblioteca_home_context_total_paises(self):
        """Context should include the total country count."""
        response = self.client.get(reverse("biblioteca_home"))
        self.assertEqual(response.context["total_paises"], 3)

    def test_biblioteca_home_context_total_mitos(self):
        """Context should include the total myth count."""
        response = self.client.get(reverse("biblioteca_home"))
        self.assertEqual(response.context["total_mitos"], 3)

    def test_biblioteca_home_shows_country_names(self):
        """Response body should contain the names of created countries."""
        response = self.client.get(reverse("biblioteca_home"))
        self.assertContains(response, "Argentina")
        self.assertContains(response, "Brasil")
        self.assertContains(response, "España")

    def test_biblioteca_home_shows_continent_names(self):
        """Response body should contain the continent display names."""
        response = self.client.get(reverse("biblioteca_home"))
        self.assertContains(response, "América")
        self.assertContains(response, "Europa")


class DetalleLibroPaisViewTest(TestCase):
    """Tests for the country detail (book) view."""

    @classmethod
    def setUpTestData(cls):
        cls.continente = Continente.objects.create(nombre="AS")
        cls.pais = Pais.objects.create(
            nombre="Japón",
            continente=cls.continente,
            codigo_iso="JPN",
        )
        cls.mito = MitoLeyenda.objects.create(
            titulo="Kitsune",
            pais=cls.pais,
            descripcion="El zorro de nueve colas.",
        )
        cls.valid_url = reverse("detalle_libro_pais", args=[cls.pais.pk])

    def test_detalle_libro_pais_returns_200(self):
        """GET /biblioteca/pais/<id>/ should return 200 for a valid id."""
        response = self.client.get(self.valid_url)
        self.assertEqual(response.status_code, 200)

    def test_detalle_libro_pais_uses_correct_template(self):
        """Country detail view should render 'mitos/detalle_libro.html'."""
        response = self.client.get(self.valid_url)
        self.assertTemplateUsed(response, "mitos/detalle_libro.html")

    def test_detalle_libro_pais_context_contains_pais(self):
        """Context should include the 'pais' object."""
        response = self.client.get(self.valid_url)
        self.assertIn("pais", response.context)
        self.assertEqual(response.context["pais"].pk, self.pais.pk)

    def test_detalle_libro_pais_context_contains_mitos(self):
        """Context should include the 'mitos' queryset for the country."""
        response = self.client.get(self.valid_url)
        self.assertIn("mitos", response.context)
        mitos = list(response.context["mitos"])
        self.assertEqual(len(mitos), 1)
        self.assertEqual(mitos[0].titulo, "Kitsune")

    def test_detalle_libro_pais_returns_404_for_invalid_id(self):
        """GET /biblioteca/pais/<invalid_id>/ should return 404."""
        url = reverse("detalle_libro_pais", args=[99999])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_detalle_libro_pais_shows_country_name(self):
        """Response body should contain the country name."""
        response = self.client.get(self.valid_url)
        self.assertContains(response, "Japón")

    def test_detalle_libro_pais_shows_myth_title(self):
        """Response body should contain the myth title."""
        response = self.client.get(self.valid_url)
        self.assertContains(response, "Kitsune")

    def test_detalle_libro_pais_shows_continent_name(self):
        """Response body should mention the continent display name."""
        response = self.client.get(self.valid_url)
        self.assertContains(response, "Asia")


# =============================================================================
#  3.  URL TESTS
# =============================================================================


class URLPatternTest(TestCase):
    """Tests for URL configuration and reverse resolution."""

    def test_home_url_reverses(self):
        """reverse('home') should return '/'."""
        self.assertEqual(reverse("home"), "/")

    def test_home_url_resolves(self):
        """URL '/' should resolve to the 'home' view name."""
        resolver = resolve("/")
        self.assertEqual(resolver.view_name, "home")

    def test_biblioteca_home_url_reverses(self):
        """reverse('biblioteca_home') should return '/biblioteca/'."""
        self.assertEqual(reverse("biblioteca_home"), "/biblioteca/")

    def test_biblioteca_home_url_resolves(self):
        """URL '/biblioteca/' should resolve to 'biblioteca_home'."""
        resolver = resolve("/biblioteca/")
        self.assertEqual(resolver.view_name, "biblioteca_home")

    def test_detalle_libro_pais_url_reverses(self):
        """reverse('detalle_libro_pais', args=[1]) should return '/biblioteca/pais/1/'."""
        url = reverse("detalle_libro_pais", args=[1])
        self.assertEqual(url, "/biblioteca/pais/1/")

    def test_detalle_libro_pais_url_resolves(self):
        """URL '/biblioteca/pais/1/' should resolve to 'detalle_libro_pais'."""
        resolver = resolve("/biblioteca/pais/1/")
        self.assertEqual(resolver.view_name, "detalle_libro_pais")
        self.assertEqual(resolver.kwargs["pais_id"], 1)

    def test_admin_url_resolves(self):
        """URL '/admin/' should resolve (admin is wired in project urls)."""
        resolver = resolve("/admin/")
        self.assertIn("admin", resolver.view_name)

    def test_detalle_libro_pais_requires_int(self):
        """URL with non-integer pais_id should not match the pattern."""
        response = self.client.get("/biblioteca/pais/abc/")
        self.assertEqual(response.status_code, 404)


# =============================================================================
#  4.  TEMPLATETAG TESTS
# =============================================================================


class FlagURLFilterTest(TestCase):
    """Tests for the custom flag_url and flag_url_large filters."""

    def test_flag_url_valid_code_argentina(self):
        """flag_url('ARG') should return the flagcdn URL for Argentina."""
        result = flag_url("ARG")
        self.assertEqual(result, "https://flagcdn.com/w80/ar.png")

    def test_flag_url_valid_code_japan(self):
        """flag_url('JPN') should return the flagcdn URL for Japan."""
        result = flag_url("JPN")
        self.assertEqual(result, "https://flagcdn.com/w80/jp.png")

    def test_flag_url_valid_code_egypt(self):
        """flag_url('EGY') should return the flagcdn URL for Egypt."""
        result = flag_url("EGY")
        self.assertEqual(result, "https://flagcdn.com/w80/eg.png")

    def test_flag_url_invalid_code_returns_empty(self):
        """flag_url('ZZZ') (non-existent code) should return ''."""
        result = flag_url("ZZZ")
        self.assertEqual(result, "")

    def test_flag_url_empty_string_returns_empty(self):
        """flag_url('') should return ''."""
        result = flag_url("")
        self.assertEqual(result, "")

    def test_flag_url_none_string_returns_empty(self):
        """flag_url('None') should return ''."""
        result = flag_url("None")
        self.assertEqual(result, "")

    def test_flag_url_xkx_override(self):
        """flag_url('XKX') should return the Kosovo override URL."""
        result = flag_url("XKX")
        self.assertEqual(result, "https://flagcdn.com/w80/xk.png")

    def test_flag_url_is_case_insensitive(self):
        """flag_url should handle lowercase input."""
        result = flag_url("arg")
        self.assertEqual(result, "https://flagcdn.com/w80/ar.png")

    def test_flag_url_large_valid_code(self):
        """flag_url_large('ARG') should return the large flagcdn URL."""
        result = flag_url_large("ARG")
        self.assertEqual(result, "https://flagcdn.com/h120/ar.png")

    def test_flag_url_large_invalid_code_returns_empty(self):
        """flag_url_large('ZZZ') should return ''."""
        result = flag_url_large("ZZZ")
        self.assertEqual(result, "")

    def test_flag_url_large_xkx_override(self):
        """flag_url_large('XKX') should return the Kosovo override URL."""
        result = flag_url_large("XKX")
        self.assertEqual(result, "https://flagcdn.com/h120/xk.png")

    # -- template rendering integration -------------------------------------

    def test_flag_url_filter_in_template(self):
        """The flag_url filter should work when called from a Django template."""
        template = Template(
            "{% load mitos_extras %}{{ code|flag_url }}"
        )
        rendered = template.render(Context({"code": "ARG"}))
        self.assertEqual(rendered, "https://flagcdn.com/w80/ar.png")

    def test_flag_url_large_filter_in_template(self):
        """The flag_url_large filter should work from a template."""
        template = Template(
            "{% load mitos_extras %}{{ code|flag_url_large }}"
        )
        rendered = template.render(Context({"code": "JPN"}))
        self.assertEqual(rendered, "https://flagcdn.com/h120/jp.png")


# =============================================================================
#  5.  ADMIN TESTS
# =============================================================================


class AdminRegistrationTest(TestCase):
    """Tests that all models are properly registered in the admin site."""

    def test_continente_registered_in_admin(self):
        """Continente model should be registered with ContinenteAdmin."""
        self.assertIsInstance(
            site._registry[Continente], ContinenteAdmin,
        )

    def test_pais_registered_in_admin(self):
        """Pais model should be registered with PaisAdmin."""
        self.assertIsInstance(
            site._registry[Pais], PaisAdmin,
        )

    def test_mitoleyenda_registered_in_admin(self):
        """MitoLeyenda model should be registered with MitoLeyendaAdmin."""
        self.assertIsInstance(
            site._registry[MitoLeyenda], MitoLeyendaAdmin,
        )


class AdminPageAccessTest(TestCase):
    """Tests that admin pages return HTTP 200 (requires staff login)."""

    @classmethod
    def setUpTestData(cls):
        from django.contrib.auth.models import User
        cls.superuser = User.objects.create_superuser(
            username="admin",
            password="adminpass",
            email="admin@example.com",
        )

    def setUp(self):
        self.client.force_login(self.superuser)

    def test_admin_index_returns_200(self):
        """GET /admin/ should return 200 for staff users."""
        response = self.client.get("/admin/")
        self.assertEqual(response.status_code, 200)

    def test_admin_continente_list_returns_200(self):
        """GET /admin/mitos/continente/ should return 200."""
        response = self.client.get("/admin/mitos/continente/")
        self.assertEqual(response.status_code, 200)

    def test_admin_pais_list_returns_200(self):
        """GET /admin/mitos/pais/ should return 200."""
        response = self.client.get("/admin/mitos/pais/")
        self.assertEqual(response.status_code, 200)

    def test_admin_mitoleyenda_list_returns_200(self):
        """GET /admin/mitos/mitoleyenda/ should return 200."""
        response = self.client.get("/admin/mitos/mitoleyenda/")
        self.assertEqual(response.status_code, 200)

    def test_admin_login_redirect_for_anonymous(self):
        """Anonymous user should be redirected to login page."""
        self.client.logout()
        response = self.client.get("/admin/")
        self.assertEqual(response.status_code, 302)


# =============================================================================
#  6.  FIXTURE / DATA TESTS
# =============================================================================


class InitialDataIntegrityTest(TestCase):
    """Tests against the live initial_data.json fixture loaded by migrations.

    These tests verify that the seed data installed by migrations has the
    expected shape and referential integrity.
    """

    fixtures = ["initial_data.json"]

    def test_initial_data_has_six_continentes(self):
        """There should be exactly 6 Continente records."""
        count = Continente.objects.count()
        self.assertEqual(count, 6)

    def test_initial_data_has_193_paises(self):
        """There should be exactly 193 Pais records."""
        count = Pais.objects.count()
        self.assertEqual(count, 193)

    def test_initial_data_has_685_mitos(self):
        """There should be exactly 685 MitoLeyenda records."""
        count = MitoLeyenda.objects.count()
        self.assertEqual(count, 685)

    def test_continentes_have_expected_codes(self):
        """Continentes should contain all expected NOMBRE_CHOICES codes."""
        codes = set(Continente.objects.values_list("nombre", flat=True))
        expected = {"AF", "AS", "EU", "AM", "OC", "OT"}
        self.assertEqual(codes, expected)

    def test_continentes_have_expected_display_names(self):
        """Each continente's get_nombre_display() should return a non-empty name."""
        for c in Continente.objects.all():
            with self.subTest(code=c.nombre):
                self.assertTrue(c.get_nombre_display())

    def test_specific_countries_exist(self):
        """Known countries — Argentina, Japón, Egipto — should be present."""
        for nombre in ("Argentina", "Japón", "Egipto"):
            with self.subTest(country=nombre):
                self.assertTrue(
                    Pais.objects.filter(nombre=nombre).exists(),
                    msg=f"Country '{nombre}' not found in fixture data",
                )

    def test_all_countries_have_iso_codes(self):
        """Every Pais should have a non-blank codigo_iso."""
        paises_sin_iso = Pais.objects.filter(codigo_iso__isnull=True) | \
                         Pais.objects.filter(codigo_iso__exact="")
        self.assertEqual(
            paises_sin_iso.count(), 0,
            f"{paises_sin_iso.count()} countries are missing ISO codes",
        )

    def test_all_continentes_have_countries(self):
        """Every Continente should have at least one Pais."""
        for c in Continente.objects.all():
            with self.subTest(continente=c.nombre):
                self.assertGreater(c.paises.count(), 0)

    def test_all_countries_have_at_least_one_myth(self):
        """Every Pais should have at least one MitoLeyenda."""
        paises_sin_mitos = []
        for p in Pais.objects.all():
            if p.mitos.count() == 0:
                paises_sin_mitos.append(p.nombre)
        self.assertEqual(
            paises_sin_mitos, [],
            f"Countries with no myths: {paises_sin_mitos}",
        )

    def test_specific_countries_have_correct_iso(self):
        """Check ISO codes for a few known countries."""
        test_cases = {
            "Argentina": "ARG",
            "Japón": "JPN",
            "Egipto": "EGY",
        }
        for nombre, expected_iso in test_cases.items():
            with self.subTest(country=nombre):
                pais = Pais.objects.get(nombre=nombre)
                self.assertEqual(pais.codigo_iso, expected_iso)

    def test_specific_countries_belong_to_correct_continent(self):
        """Check continent assignment for a few known countries."""
        test_cases = {
            "Argentina": "AM",
            "Japón": "AS",
            "Egipto": "AF",
            "España": "EU",
        }
        for nombre, expected_cont in test_cases.items():
            with self.subTest(country=nombre):
                pais = Pais.objects.get(nombre=nombre)
                self.assertEqual(pais.continente.nombre, expected_cont)

    def test_mitos_have_non_empty_descriptions(self):
        """All MitoLeyenda records should have a non-empty description."""
        empty_desc = MitoLeyenda.objects.filter(descripcion__exact="") | \
                     MitoLeyenda.objects.filter(descripcion__isnull=True)
        self.assertEqual(empty_desc.count(), 0)

    def test_continente_country_counts_match_fixture(self):
        """Verify the expected number of countries per continent."""
        expected_counts = {
            "AF": 53,
            "AS": 44,
            "EU": 45,
            "AM": 35,
            "OC": 14,
            "OT": 2,
        }
        for c in Continente.objects.all():
            with self.subTest(continente=c.nombre):
                actual = c.paises.count()
                self.assertEqual(actual, expected_counts[c.nombre])

    def test_countries_are_unique_across_continents(self):
        """No duplicate country names across different continents."""
        all_names = list(Pais.objects.values_list("nombre", flat=True))
        self.assertEqual(len(all_names), len(set(all_names)))


# =============================================================================
#  7.  EDGE CASE / ERROR HANDLING TESTS
# =============================================================================


class ErrorHandlingTest(TestCase):
    """Tests for error conditions and edge cases."""

    def test_nonexistent_url_returns_404(self):
        """A completely unknown URL should return 404."""
        response = self.client.get("/nonexistent-page/")
        self.assertEqual(response.status_code, 404)

    def test_biblioteca_home_with_no_data(self):
        """Biblioteca home should render (no crash) even with an empty DB."""
        response = self.client.get(reverse("biblioteca_home"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["total_paises"], 0)
        self.assertEqual(response.context["total_mitos"], 0)
