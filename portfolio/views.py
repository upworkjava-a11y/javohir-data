from django.conf import settings
from django.shortcuts import redirect, render
from django.views.decorators.http import require_GET

from .i18n import get_translations


def _resolve_lang(request) -> str:
    lang = (
        request.GET.get("lang")
        or request.session.get("lang")
        or request.COOKIES.get("javohir_lang")
        or settings.DEFAULT_LANG
    )
    if lang not in settings.SUPPORTED_LANGS:
        lang = settings.DEFAULT_LANG
    request.session["lang"] = lang
    return lang


@require_GET
def home(request):
    lang = _resolve_lang(request)
    t = get_translations(lang)
    response = render(request, "portfolio/home.html", {"lang": lang, "t": t})
    response.set_cookie("javohir_lang", lang, max_age=365 * 24 * 60 * 60)
    return response


@require_GET
def set_language(request, lang: str):
    if lang not in settings.SUPPORTED_LANGS:
        lang = settings.DEFAULT_LANG
    request.session["lang"] = lang
    next_url = request.GET.get("next") or "/"
    response = redirect(next_url)
    response.set_cookie("javohir_lang", lang, max_age=365 * 24 * 60 * 60)
    return response
