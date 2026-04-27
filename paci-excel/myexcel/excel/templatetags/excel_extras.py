from django import template

register = template.Library()

@register.filter(name='dict_key')
def dict_key(d, k):
    """Returns the value of a dictionary for a given key."""
    if isinstance(d, dict):
        return d.get(k)
    return ''
