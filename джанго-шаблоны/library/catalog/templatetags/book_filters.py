from django import template

register = template.Library()


@register.filter
def format_price(value):
    """Форматирует цену книги в рублях."""
    try:
        price = float(value)
        return f"{price:,.2f} ₽".replace(",", " ").replace(".", ",")
    except (ValueError, TypeError):
        return "Цена не указана"