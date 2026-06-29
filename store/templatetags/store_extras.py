from datetime import date

from django import template

from store.models import Cart

register = template.Library()


@register.filter
def ruble(value):
    try:
        amount = float(value)
    except (TypeError, ValueError):
        return value
    if amount == int(amount):
        return f'{int(amount)} ₽'
    return f'{amount:.2f} ₽'


@register.filter
def pluralize_ru(number, forms):
    parts = [p.strip() for p in forms.split(',')]
    if len(parts) != 3:
        return forms
    one, few, many = parts
    try:
        n = abs(int(number))
    except (TypeError, ValueError):
        return forms
    if n % 10 == 1 and n % 100 != 11:
        return one
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return few
    return many


@register.simple_tag
def current_year():
    return date.today().year


@register.simple_tag
def total_carts():
    return Cart.objects.count()
