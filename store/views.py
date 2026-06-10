# store/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q, Min, Max
from django.core.paginator import Paginator
from django.contrib import messages
from .models import Brand, Product, ProductImage, Order, ContactMessage, BlogPost
from .forms import OrderForm, ContactForm


def home(request):
    """Homepage view."""
    featured_products = Product.objects.filter(
        is_featured=True,
        is_available=True
    ).prefetch_related('images', 'brand')[:8]

    on_sale_products = Product.objects.filter(
        is_on_sale=True,
        is_available=True
    ).prefetch_related('images', 'brand')[:4]

    latest_posts = BlogPost.objects.filter(is_published=True)[:3]
    brands = Brand.objects.all()

    total_motors = Product.objects.filter(is_available=True).count()
    new_motors = Product.objects.filter(condition='new', is_available=True).count()
    used_motors = Product.objects.filter(condition='used', is_available=True).count()

    context = {
        'featured_products': featured_products,
        'on_sale_products': on_sale_products,
        'latest_posts': latest_posts,
        'brands': brands,
        'total_motors': total_motors,
        'new_motors': new_motors,
        'used_motors': used_motors,
    }
    return render(request, 'store/home.html', context)


def product_list(request):
    """Motors catalog with filtering."""
    products = Product.objects.filter(
        is_available=True
    ).prefetch_related('images', 'brand').select_related('brand')

    # ── Search ──
    q = request.GET.get('q', '').strip()
    if q:
        products = products.filter(
            Q(name__icontains=q) |
            Q(brand__name__icontains=q) |
            Q(model_number__icontains=q) |
            Q(description__icontains=q)
        )

    # ── Filters ──
    brand_slug = request.GET.get('brand', '')
    if brand_slug:
        products = products.filter(brand__slug=brand_slug)

    condition = request.GET.get('condition', '')
    if condition in ['new', 'used']:
        products = products.filter(condition=condition)

    shaft = request.GET.get('shaft', '')
    if shaft in ['short', 'long', 'extra_long']:
        products = products.filter(shaft_length=shaft)

    steering = request.GET.get('steering', '')
    if steering in ['tiller', 'remote']:
        products = products.filter(steering=steering)

    starting = request.GET.get('starting', '')
    if starting in ['manual', 'electric', 'both']:
        products = products.filter(starting_system=starting)

    fuel = request.GET.get('fuel', '')
    if fuel:
        products = products.filter(fuel_type=fuel)

    power_trim = request.GET.get('has_power_trim', '')
    if power_trim == '1':
        products = products.filter(has_power_trim=True)

    high_thrust = request.GET.get('is_high_thrust', '')
    if high_thrust == '1':
        products = products.filter(is_high_thrust=True)

    on_sale = request.GET.get('on_sale', '')
    if on_sale == '1':
        products = products.filter(is_on_sale=True)

    # HP range filter
    hp_min = request.GET.get('hp_min', '')
    hp_max = request.GET.get('hp_max', '')
    if hp_min:
        try:
            products = products.filter(horsepower__gte=int(hp_min))
        except ValueError:
            pass
    if hp_max:
        try:
            products = products.filter(horsepower__lte=int(hp_max))
        except ValueError:
            pass

    # ── Sorting ──
    sort = request.GET.get('sort', '-created_at')
    sort_options = {
        'price_asc': 'price',
        'price_desc': '-price',
        'hp_asc': 'horsepower',
        'hp_desc': '-horsepower',
        'newest': '-created_at',
        'oldest': 'created_at',
    }
    sort_field = sort_options.get(sort, '-created_at')
    products = products.order_by(sort_field)

    # Total count before pagination
    total_count = products.count()

    # ── Pagination ──
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    # Sidebar data
    brands = Brand.objects.all()

    # Quick HP range filters for sidebar
    hp_ranges = [
        ('2.5–5 HP', 2, 5),
        ('6–15 HP', 6, 15),
        ('16–30 HP', 16, 30),
        ('40–60 HP', 40, 60),
        ('75–115 HP', 75, 115),
        ('150–350 HP', 150, 350),
    ]
    
    context = {
        'page_obj': page_obj,
        'total_count': total_count,
        'brands': brands,
        'current_filters': {
            'q': q,
            'brand': brand_slug,
            'condition': condition,
            'shaft': shaft,
            'steering': steering,
            'starting': starting,
            'fuel': fuel,
            'has_power_trim': power_trim,
            'is_high_thrust': high_thrust,
            'on_sale': on_sale,
            'hp_min': hp_min,
            'hp_max': hp_max,
            'sort': sort,
        },
    }
    return render(request, 'store/product_list.html', context)


def product_detail(request, slug):
    """Individual product page."""
    product = get_object_or_404(
        Product.objects.prefetch_related('images').select_related('brand'),
        slug=slug,
        is_available=True
    )

    images = product.images.all().order_by('display_order')
    primary_image = images.filter(is_primary=True).first() or images.first()

    # Related products (same brand, same HP range ±20)
    related = Product.objects.filter(
        is_available=True,
        brand=product.brand,
    ).exclude(pk=product.pk).prefetch_related('images')[:4]

    if related.count() < 4:
        more_related = Product.objects.filter(
            is_available=True,
            horsepower__range=(
                max(1, product.horsepower - 20),
                product.horsepower + 20
            )
        ).exclude(pk=product.pk).exclude(
            pk__in=[r.pk for r in related]
        ).prefetch_related('images')[:4 - related.count()]
        related = list(related) + list(more_related)

    context = {
        'product': product,
        'images': images,
        'primary_image': primary_image,
        'related_products': related,
        'order_form': OrderForm(initial={'product': product}),
    }
    return render(request, 'store/product_detail.html', context)


def place_order(request, slug):
    """Handle order form submission."""
    product = get_object_or_404(Product, slug=slug, is_available=True)

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.product = product
            order.product_price_at_order = product.price
            order.save()

            messages.success(
                request,
                f'✅ Your order for {product.name} has been received! '
                f'We will contact you within 1 business day at {order.email}.'
            )
            return redirect('order_success', order_id=order.pk)
        else:
            messages.error(request, 'Please correct the errors below.')
            images = product.images.all()
            primary_image = images.filter(is_primary=True).first() or images.first()
            return render(request, 'store/product_detail.html', {
                'product': product,
                'images': images,
                'primary_image': primary_image,
                'order_form': form,
                'show_order_form': True,
            })

    return redirect('product_detail', slug=slug)


def order_success(request, order_id):
    """Order confirmation page."""
    order = get_object_or_404(Order, pk=order_id)
    return render(request, 'store/order_success.html', {'order': order})


def blog_list(request):
    """Blog listing page."""
    posts = BlogPost.objects.filter(is_published=True)
    paginator = Paginator(posts, 6)
    page_obj = paginator.get_page(request.GET.get('page', 1))
    return render(request, 'store/blog_list.html', {'page_obj': page_obj})


def blog_detail(request, slug):
    """Individual blog post."""
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)
    recent_posts = BlogPost.objects.filter(
        is_published=True
    ).exclude(pk=post.pk)[:4]
    return render(request, 'store/blog_detail.html', {
        'post': post,
        'recent_posts': recent_posts,
    })


def contact(request):
    """Contact page."""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                '✅ Your message has been sent! We will get back to you within 1 business day.'
            )
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'store/contact.html', {'form': form})


# ─────────────────────────────────────────
# ERROR HANDLERS
# ─────────────────────────────────────────

def error_404(request, exception):
    """Custom 404 page."""
    return render(request, '404.html', status=404)


def error_500(request):
    """Custom 500 page."""
    return render(request, '500.html', status=500)