from django.db import models


class CompanyInfo(models.Model):
    name = models.CharField(max_length=200, default="Parayil Borewells")
    tagline = models.CharField(max_length=250, blank=True)
    about = models.TextField(blank=True)
    established_year = models.PositiveIntegerField(default=1991)
    address = models.TextField(blank=True)
    phone_primary = models.CharField(max_length=30, blank=True)
    phone_alt = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)
    google_maps_embed = models.URLField(blank=True)
    logo = models.ImageField(upload_to='logos/', blank=True, null=True)
    plumbing_available = models.BooleanField(default=True)
    total_bores = models.PositiveIntegerField(default=500, help_text='Successful bores completed')
    total_services = models.PositiveIntegerField(default=300000, help_text='Total services delivered')

    class Meta:
        verbose_name = "Company Info"
        verbose_name_plural = "Company Info"

    def __str__(self):
        return self.name


class ServiceCharge(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    unit = models.CharField(max_length=50, blank=True, help_text="e.g., per feet, per meter")
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0, blank=True)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "title"]

    def __str__(self):
        return f"{self.title} - {self.price} {self.unit}".strip()


class GalleryImage(models.Model):
    image = models.ImageField(upload_to='gallery/')
    title = models.CharField(max_length=150, blank=True)
    caption = models.CharField(max_length=255, blank=True)
    is_featured = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["sort_order", "-created_at"]

    def __str__(self):
        return self.title or f"Image {self.id}"


class Founder(models.Model):
    ROLE_CHOICES = (
        ("founder", "Founder"),
        ("cofounder", "Co-Founder"),
    )
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="founder")
    phone = models.CharField(max_length=30, blank=True)
    photo = models.ImageField(upload_to='founders/', blank=True, null=True)
    phone_secondary = models.CharField(max_length=30, blank=True)
    bio = models.TextField(blank=True, null=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30)
    email = models.EmailField(blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_viewed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} - {self.phone}"


class Testimonial(models.Model):
    name = models.CharField(max_length=120)
    designation = models.CharField(max_length=150, blank=True)
    rating = models.PositiveSmallIntegerField(default=5)
    quote = models.TextField()
    photo = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name
