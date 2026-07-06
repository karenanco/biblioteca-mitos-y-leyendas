from django import template
from django.template.defaultfilters import stringfilter

import pycountry

register = template.Library()


def _alpha3_to_alpha2(alpha3: str) -> str | None:
    """Convert ISO 3166-1 alpha-3 code to alpha-2.

    Handles edge cases like Kosovo (XKX) which is not in pycountry.
    """
    OVERRIDES = {
        "XKX": "xk",
    }
    if alpha3.upper() in OVERRIDES:
        return OVERRIDES[alpha3.upper()]

    country = pycountry.countries.get(alpha_3=alpha3.upper())
    if country is not None:
        return country.alpha_2.lower()
    return None


@register.filter
@stringfilter
def flag_url(iso_code: str) -> str:
    """Return flagcdn.com URL for an ISO alpha-3 country code.

    Usage in templates:
        {{ pais.codigo_iso|flag_url }}
    """
    alpha2 = _alpha3_to_alpha2(iso_code)
    if alpha2 is None:
        # Fallback to a placeholder
        return ""
    return f"https://flagcdn.com/w80/{alpha2}.png"


@register.filter
@stringfilter
def flag_url_large(iso_code: str) -> str:
    """Return a larger flag URL for detail views."""
    alpha2 = _alpha3_to_alpha2(iso_code)
    if alpha2 is None:
        return ""
    return f"https://flagcdn.com/h120/{alpha2}.png"
