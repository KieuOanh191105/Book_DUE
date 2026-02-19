"""
Custom template tags for jobs app
"""
from django import template
from django.utils import timezone

register = template.Library()


@register.filter
def format_price(value):
    """Format price to Vietnamese currency"""
    if value is None:
        return '0 VNĐ'
    try:
        return f"{int(value):,} VNĐ".replace(',', '.')
    except (ValueError, TypeError):
        return '0 VNĐ'


@register.filter
def format_date(value):
    """Format date to Vietnamese format"""
    if value is None:
        return ''
    if isinstance(value, str):
        return value
    return value.strftime('%d/%m/%Y')


@register.filter
def format_datetime(value):
    """Format datetime to Vietnamese format"""
    if value is None:
        return ''
    if isinstance(value, str):
        return value
    return value.strftime('%d/%m/%Y %H:%M')


@register.simple_tag
def get_status_color(status):
    """Return CSS class for job status"""
    status_colors = {
        'open': 'bg-green-100 text-green-800',
        'in_progress': 'bg-yellow-100 text-yellow-800',
        'closed': 'bg-gray-100 text-gray-800',
        'completed': 'bg-blue-100 text-blue-800',
    }
    return status_colors.get(status, 'bg-gray-100 text-gray-800')


@register.simple_tag
def get_status_text(status):
    """Return Vietnamese text for job status"""
    status_texts = {
        'open': 'Đang tìm',
        'in_progress': 'Đang làm',
        'closed': 'Đã đóng',
        'completed': 'Hoàn thành',
    }
    return status_texts.get(status, status)


@register.filter
def get_skills_list(skills_string):
    """Convert skills string to list"""
    if not skills_string:
        return []
    return [skill.strip() for skill in skills_string.split(',') if skill.strip()]


@register.simple_tag
def get_star_rating(rating):
    """Generate HTML for star rating"""
    if rating is None:
        rating = 0

    full_stars = int(rating)
    has_half_star = rating - full_stars >= 0.5
    empty_stars = 5 - full_stars - (1 if has_half_star else 0)

    stars_html = []

    # Full stars
    for _ in range(full_stars):
        stars_html.append('<i class="fas fa-star text-yellow-400"></i>')

    # Half star
    if has_half_star:
        stars_html.append('<i class="fas fa-star-half-alt text-yellow-400"></i>')

    # Empty stars
    for _ in range(empty_stars):
        stars_html.append('<i class="far fa-star text-yellow-400"></i>')

    return ''.join(stars_html)
