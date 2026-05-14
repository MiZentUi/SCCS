from zoneinfo import ZoneInfo

from django import template
from django.utils import timezone


register = template.Library()


@register.filter
def local_datetime(value, timezone_name):
    if not value:
        return ""
    if timezone.is_naive(value):
        value = timezone.make_aware(value, timezone.get_current_timezone())
    try:
        user_timezone = ZoneInfo(timezone_name)
    except Exception:
        user_timezone = timezone.get_current_timezone()
    return value.astimezone(user_timezone).strftime("%d/%m/%Y %H:%M")


@register.filter
def utc_datetime(value):
    if not value:
        return ""
    if timezone.is_naive(value):
        value = timezone.make_aware(value, timezone.get_current_timezone())
    return value.astimezone(ZoneInfo("UTC")).strftime("%d/%m/%Y %H:%M")
