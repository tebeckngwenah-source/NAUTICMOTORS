# store/models.py

from django.db import models
from django.utils.text import slugify
from django.urls import reverse


# ─────────────────────────────────────────
#  BRAND
# ─────────────────────────────────────────
class Brand(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    logo = models.ImageField(
        upload_to='brands/', 
        blank=True, 
        null=True,
        help_text="Upload brand logo image"
    )
    is_official_dealer = models.BooleanField(
        default=False,
        help_text="Check if we are an official dealer for this brand"
    )
    display_order = models.PositiveIntegerField(
        default=0,
        help_text="Lower number = shown first"
    )

    class Meta:
        ordering = ['display_order', 'name']
        verbose_name = 'Brand'
        verbose_name_plural = 'Brands'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


# ─────────────────────────────────────────
#  PRODUCT (Outboard Motor)
# ─────────────────────────────────────────
class Product(models.Model):

    # Choices
    CONDITION_CHOICES = [
        ('new', 'New'),
        ('used', 'Used'),
    ]

    SHAFT_CHOICES = [
        ('short', 'Short (15" / 38 cm)'),
        ('long', 'Long (20" / 51 cm)'),
        ('extra_long', 'Extra Long (25" / 63 cm)'),
    ]

    STEERING_CHOICES = [
        ('tiller', 'Tiller Handle'),
        ('remote', 'Remote Control'),
    ]

    STARTING_CHOICES = [
        ('manual', 'Manual Start'),
        ('electric', 'Electric Start'),
        ('both', 'Manual + Electric'),
    ]

    FUEL_CHOICES = [
        ('petrol', 'Petrol (2-stroke)'),
        ('petrol4', 'Petrol (4-stroke)'),
        ('electric', 'Electric'),
    ]

    STROKE_CHOICES = [
        ('2', '2-Stroke'),
        ('4', '4-Stroke'),
    ]

    # Core fields
    brand = models.ForeignKey(
        Brand, 
        on_delete=models.CASCADE,
        related_name='products'
    )
    name = models.CharField(
        max_length=200,
        help_text="e.g. Yamaha F15CMHS"
    )
    slug = models.SlugField(
        unique=True, 
        blank=True,
        help_text="Auto-generated from name. Used in URL."
    )
    model_number = models.CharField(
        max_length=100, 
        blank=True,
        help_text="Official model number e.g. F15CMHS"
    )
    year = models.PositiveIntegerField(
        null=True, 
        blank=True,
        help_text="Year of manufacture (mainly for used motors)"
    )

    # Pricing
    price = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        help_text="Current selling price in EUR"
    )
    original_price = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        null=True, 
        blank=True,
        help_text="Original price before discount (leave blank if no discount)"
    )

    # Technical specs
    horsepower = models.PositiveIntegerField(
        help_text="Engine power in HP"
    )
    shaft_length = models.CharField(
        max_length=20, 
        choices=SHAFT_CHOICES,
        help_text="Shaft length determines which transom depth it fits"
    )
    steering = models.CharField(
        max_length=20, 
        choices=STEERING_CHOICES
    )
    starting_system = models.CharField(
        max_length=20, 
        choices=STARTING_CHOICES
    )
    fuel_type = models.CharField(
        max_length=20, 
        choices=FUEL_CHOICES
    )
    stroke = models.CharField(
        max_length=5, 
        choices=STROKE_CHOICES, 
        default='4'
    )
    cylinders = models.PositiveIntegerField(
        null=True, 
        blank=True,
        help_text="Number of cylinders"
    )
    weight_kg = models.DecimalField(
        max_digits=6, 
        decimal_places=1, 
        null=True, 
        blank=True,
        help_text="Weight in kg"
    )
    has_power_trim = models.BooleanField(
        default=False,
        help_text="Does it have power trim & tilt?"
    )
    is_high_thrust = models.BooleanField(
        default=False,
        help_text="High thrust version?"
    )

    # Condition
    condition = models.CharField(
        max_length=10, 
        choices=CONDITION_CHOICES,
        default='used'
    )
    hours_used = models.PositiveIntegerField(
        null=True, 
        blank=True,
        help_text="Hours of use (for used motors only)"
    )

    # Description & features (shown as bullet points on product page)
    short_description = models.TextField(
        blank=True,
        help_text="Short description shown on catalog cards"
    )
    description = models.TextField(
        blank=True,
        help_text="Full product description"
    )
    features = models.TextField(
        blank=True,
        help_text="Enter each feature on a new line. These show as bullet points."
    )

    # Visibility
    is_featured = models.BooleanField(
        default=False,
        help_text="Show on homepage featured section"
    )
    is_available = models.BooleanField(
        default=True,
        help_text="Is this motor currently in stock?"
    )
    is_on_sale = models.BooleanField(
        default=False,
        help_text="Check if this motor is on sale/discounted"
    )

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Product'
        verbose_name_plural = 'Products'

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1
            while Product.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        # Auto-set is_on_sale if original_price is set
        if self.original_price and self.original_price > self.price:
            self.is_on_sale = True
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.brand.name} {self.name} - {self.horsepower}HP"

    def get_absolute_url(self):
        return reverse('product_detail', kwargs={'slug': self.slug})

    @property
    def discount_percentage(self):
        """Calculate discount percentage if on sale."""
        if self.original_price and self.original_price > self.price:
            discount = ((self.original_price - self.price) / self.original_price) * 100
            return round(discount)
        return 0

    @property
    def savings_amount(self):
        """How much the customer saves."""
        if self.original_price and self.original_price > self.price:
            return self.original_price - self.price
        return 0

    @property
    def features_list(self):
        """Return features as a Python list."""
        if self.features:
            return [f.strip() for f in self.features.split('\n') if f.strip()]
        return []

    @property
    def warranty_text(self):
        """Return warranty based on condition."""
        if self.condition == 'new':
            if self.brand.name.lower() == 'suzuki':
                return "10 Year Warranty"
            return "6 Year Warranty"
        return "12 Month Warranty"
    
    # Add inside the Product class in store/models.py
# Place after the features_list property

    @property
    def primary_image(self):
        """Return the primary image, or first image, or None."""
        primary = self.images.filter(is_primary=True).first()
        if primary:
            return primary
        return self.images.first()

    @property
    def primary_image_url(self):
        """Return primary image URL or empty string."""
        img = self.primary_image
        if img:
            return img.image.url
        return ''


# ─────────────────────────────────────────
#  PRODUCT IMAGE (Multiple images per product)
# ─────────────────────────────────────────
class ProductImage(models.Model):
    product = models.ForeignKey(
        Product, 
        on_delete=models.CASCADE,
        related_name='images'
    )
    image = models.ImageField(
        upload_to='products/',
        help_text="Upload product image"
    )
    alt_text = models.CharField(
        max_length=200, 
        blank=True,
        help_text="Image description for accessibility/SEO"
    )
    is_primary = models.BooleanField(
        default=False,
        help_text="This is the main image shown on catalog cards"
    )
    display_order = models.PositiveIntegerField(
        default=0,
        help_text="Order of images in gallery (0 = first)"
    )

    class Meta:
        ordering = ['display_order']
        verbose_name = 'Product Image'
        verbose_name_plural = 'Product Images'

    def __str__(self):
        return f"Image for {self.product.name}"


# ─────────────────────────────────────────
#  ORDER (Customer checkout form)
# ─────────────────────────────────────────
class Order(models.Model):

    PAYMENT_CHOICES = [
        ('bank_transfer', 'Bank Transfer'),
        ('paypal', 'PayPal'),
        ('credit_card', 'Credit / Debit Card'),
        ('cash_on_delivery', 'Cash on Delivery'),
        ('whatsapp_agreement', 'Agree via WhatsApp'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending - Awaiting Contact'),
        ('contacted', 'Customer Contacted'),
        ('confirmed', 'Order Confirmed'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]

    # Product ordered
    product = models.ForeignKey(
        Product, 
        on_delete=models.SET_NULL,
        null=True,
        related_name='orders'
    )

    # Customer info
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    
    # Delivery address
    address = models.TextField()
    city = models.CharField(max_length=100)
    zip_code = models.CharField(max_length=20)
    country = models.CharField(max_length=100)
    
    # Order details
    payment_method = models.CharField(
        max_length=30, 
        choices=PAYMENT_CHOICES
    )
    notes = models.TextField(
        blank=True,
        help_text="Any additional notes or questions"
    )

    # Pricing snapshot (in case product price changes later)
    product_price_at_order = models.DecimalField(
        max_digits=10, 
        decimal_places=2
    )

    # Status
    status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES,
        default='pending'
    )

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Order'
        verbose_name_plural = 'Orders'

    def __str__(self):
        return f"Order #{self.pk} - {self.first_name} {self.last_name} - {self.product}"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"


# ─────────────────────────────────────────
#  CONTACT MESSAGE
# ─────────────────────────────────────────
class ContactMessage(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    subject = models.CharField(max_length=300)
    message = models.TextField()
    is_read = models.BooleanField(
        default=False,
        help_text="Mark as read once you've responded"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Contact Message'
        verbose_name_plural = 'Contact Messages'

    def __str__(self):
        return f"Message from {self.name} - {self.subject[:50]}"


# ─────────────────────────────────────────
#  BLOG POST
# ─────────────────────────────────────────
class BlogPost(models.Model):
    title = models.CharField(max_length=300)
    slug = models.SlugField(unique=True, blank=True)
    excerpt = models.TextField(
        help_text="Short summary shown on blog listing page"
    )
    content = models.TextField(
        help_text="Full article content"
    )
    cover_image = models.ImageField(
        upload_to='blog/',
        blank=True,
        null=True
    )
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Blog Post'
        verbose_name_plural = 'Blog Posts'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('blog_detail', kwargs={'slug': self.slug})