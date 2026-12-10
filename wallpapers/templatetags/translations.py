from django import template
from wallpapers.translations import TRANSLATIONS

register = template.Library()


@register.simple_tag(takes_context=True)
def translate(context, text):
    request = context.get('request')

    language = getattr(request, 'LANGUAGE_CODE', 'uk')
    language = language.split('-')[0].lower()

    language_translations = TRANSLATIONS.get(
        language,
        TRANSLATIONS['uk']
    )

    return language_translations.get(str(text), str(text))


@register.filter(name='tr')
def tr(value):
    from django.utils.translation import get_language

    language = (get_language() or 'uk').split('-')[0].lower()

    translations = TRANSLATIONS.get(
        language,
        TRANSLATIONS['uk']
    )

    return translations.get(str(value), str(value))