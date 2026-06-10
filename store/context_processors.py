# store/context_processors.py

from .models import Brand


def global_context(request):
    """
    Makes 'all_brands' available in every template automatically.
    This powers the Brands dropdown in the navbar.
    """
    return {
        'all_brands': Brand.objects.all(),
    }