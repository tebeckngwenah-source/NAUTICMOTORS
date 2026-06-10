# store/admin.py

from django.contrib import admin
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from .models import Brand, Product, ProductImage, Order, ContactMessage, BlogPost


# ─────────────────────────────────────────
#  CUSTOMIZE ADMIN SITE HEADER
# ─────────────────────────────────────────
admin.site.site_header = "NauticMotors Admin Panel"
admin.site.site_title = "NauticMotors"
admin.site.index_title = "Welcome to NauticMotors Management"


# ─────────────────────────────────────────
#  BRAND ADMIN
# ─────────────────────────────────────────
@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ['name', 'logo_preview', 'is_official_dealer', 'display_order']
    list_editable = ['is_official_dealer', 'display_order']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}

    def logo_preview(self, obj):
        if obj.logo:
            return format_html(
                '<img src="{}" style="height:40px; border-radius:4px;" />',
                obj.logo.url
            )
        return "No logo"
    logo_preview.short_description = "Logo"


# ─────────────────────────────────────────
#  PRODUCT IMAGE INLINE (shown inside Product)
# ─────────────────────────────────────────
class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 3  # Show 3 empty image slots by default
    fields = ['image', 'image_preview', 'alt_text', 'is_primary', 'display_order']
    readonly_fields = ['image_preview']

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:60px; border-radius:4px;" />',
                obj.image.url
            )
        return "No image yet"
    image_preview.short_description = "Preview"


# ─────────────────────────────────────────
#  PRODUCT ADMIN
# ─────────────────────────────────────────
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = [
        'thumbnail',
        'name', 
        'brand', 
        'horsepower',
        'condition',
        'price_display',
        'shaft_length',
        'steering',
        'is_featured',
        'is_available',
        'is_on_sale',
    ]
    list_editable = ['is_featured', 'is_available', 'is_on_sale']
    list_filter = [
        'brand',
        'condition',
        'shaft_length',
        'steering',
        'starting_system',
        'fuel_type',
        'stroke',
        'has_power_trim',
        'is_high_thrust',
        'is_featured',
        'is_available',
        'is_on_sale',
    ]
    search_fields = ['name', 'model_number', 'brand__name']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ProductImageInline]

    fieldsets = (
        ('Basic Information', {
            'fields': (
                'brand', 'name', 'slug', 'model_number', 'year', 'condition'
            )
        }),
        ('Pricing', {
            'fields': ('price', 'original_price', 'is_on_sale'),
            'description': (
                'Set "original_price" higher than "price" to show a discount. '
                'Discount % is calculated automatically.'
            )
        }),
        ('Technical Specifications', {
            'fields': (
                'horsepower', 'shaft_length', 'steering',
                'starting_system', 'fuel_type', 'stroke',
                'cylinders', 'weight_kg',
                'has_power_trim', 'is_high_thrust',
            )
        }),
        ('Condition Details', {
            'fields': ('hours_used',),
            'description': 'Fill in hours_used for used motors only.'
        }),
        ('Description & Features', {
            'fields': ('short_description', 'description', 'features'),
            'description': (
                'In "Features", write each feature on a new line. '
                'They will appear as bullet points on the product page.'
            )
        }),
        ('Visibility', {
            'fields': ('is_featured', 'is_available'),
        }),
    )

    def thumbnail(self, obj):
        primary = obj.images.filter(is_primary=True).first()
        if not primary:
            primary = obj.images.first()
        if primary:
            return format_html(
                '<img src="{}" style="height:50px; width:70px; '
                'object-fit:cover; border-radius:4px;" />',
                primary.image.url
            )
        return "No image"
    thumbnail.short_description = "Photo"

    def price_display(self, obj):
        if obj.is_on_sale and obj.original_price:
            return format_html(
                '<span style="color:green; font-weight:bold;">€{}</span> '
                '<span style="text-decoration:line-through; color:#999;">€{}</span> '
                '<span style="background:#e74c3c; color:white; padding:2px 5px; '
                'border-radius:3px; font-size:11px;">-{}%</span>',
                obj.price,
                obj.original_price,
                obj.discount_percentage
            )
        return format_html(
            '<span style="font-weight:bold;">€{}</span>',
            obj.price
        )
    price_display.short_description = "Price"


# ─────────────────────────────────────────
#  ORDER ADMIN
# ─────────────────────────────────────────
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = [
        'id',
        'full_name',
        'email',
        'phone',
        'product',
        'product_price_at_order',
        'payment_method',
        'status',
        'created_at',
    ]
    list_filter = ['status', 'payment_method', 'created_at', 'country']
    search_fields = ['first_name', 'last_name', 'email', 'phone']
    readonly_fields = ['created_at', 'updated_at', 'product_price_at_order']
    list_editable = ['status']

    fieldsets = (
        ('Order Info', {
            'fields': ('product', 'product_price_at_order', 'status')
        }),
        ('Customer Details', {
            'fields': (
                'first_name', 'last_name', 'email', 'phone'
            )
        }),
        ('Delivery Address', {
            'fields': ('address', 'city', 'zip_code', 'country')
        }),
        ('Payment & Notes', {
            'fields': ('payment_method', 'notes')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"
    full_name.short_description = "Customer Name"


# ─────────────────────────────────────────
#  CONTACT MESSAGE ADMIN
# ─────────────────────────────────────────
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = [
        'name', 
        'email', 
        'phone',
        'subject', 
        'is_read', 
        'created_at'
    ]
    list_filter = ['is_read', 'created_at']
    search_fields = ['name', 'email', 'subject']
    list_editable = ['is_read']
    readonly_fields = ['name', 'email', 'phone', 'subject', 'message', 'created_at']

    def has_add_permission(self, request):
        # Messages should only come from the contact form, not be added manually
        return False


# ─────────────────────────────────────────
#  BLOG POST ADMIN
# ─────────────────────────────────────────
@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = [
        'title', 
        'cover_image_preview',
        'is_published', 
        'created_at'
    ]
    list_editable = ['is_published']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}
    list_filter = ['is_published', 'created_at']

    def cover_image_preview(self, obj):
        if obj.cover_image:
            return format_html(
                '<img src="{}" style="height:40px; border-radius:4px;" />',
                obj.cover_image.url
            )
        return "No image"
    cover_image_preview.short_description = "Cover"