from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect, render
from django.conf import settings

from .forms import (
    CompanyInfoForm,
    ContactMessageForm,
    FounderForm,
    GalleryImageForm,
    ServiceChargeForm,
)
from .models import CompanyInfo, ContactMessage, Founder, GalleryImage, ServiceCharge, Testimonial


def home(request):
    company = CompanyInfo.objects.first()
    services = ServiceCharge.objects.filter(is_active=True).order_by("sort_order", "title")
    images = GalleryImage.objects.all().order_by("sort_order", "-created_at")
    founders = Founder.objects.all().order_by("sort_order", "name")
    testimonials = Testimonial.objects.filter(is_active=True).order_by("sort_order", "name")

    contact_form = ContactMessageForm()

    context = {
        "company": company,
        "services": services,
        "images": images,
        "founders": founders,
        "testimonials": testimonials,
        "contact_form": contact_form,
    }
    return render(request, "borewells/single_page.html", context)


def contact_submit(request):
    if request.method != "POST":
        return redirect("home")

    form = ContactMessageForm(request.POST)
    if form.is_valid():
        msg_obj = form.save()
        # Email
        subject = "New Website Inquiry - Parayil Borewells"
        body = (
            f"Name: {msg_obj.name}\n"
            f"Phone: {msg_obj.phone}\n"
            f"Email: {msg_obj.email}\n\n"
            f"Message:\n{msg_obj.message}"
        )
        try:
            send_mail(
                subject,
                body,
                getattr(settings, "DEFAULT_FROM_EMAIL", None) or settings.EMAIL_HOST_USER,
                ["parayilmanarcad@gmail.com"],
                fail_silently=True,
            )
        except Exception:
            pass

        # WhatsApp click-to-chat link fallback (server cannot send WhatsApp without API)
        wa_number = "919894309402"  # international format without +
        wa_text = (
            f"New inquiry via website%0AName: {msg_obj.name}%0APhone: {msg_obj.phone}%0A"
            f"Email: {msg_obj.email}%0A%0A{msg_obj.message}"
        )
        whatsapp_url = f"https://wa.me/{wa_number}?text={wa_text}"

        messages.success(
            request,
            "Thank you! Your message was submitted. We also prepared a WhatsApp message; click the green button to send it.",
        )
        request.session["whatsapp_url"] = whatsapp_url
        return redirect("home")

    # On error, re-render home with form errors
    company = CompanyInfo.objects.first()
    services = ServiceCharge.objects.filter(is_active=True).order_by("sort_order", "title")
    images = GalleryImage.objects.all().order_by("sort_order", "-created_at")
    founders = Founder.objects.all().order_by("sort_order", "name")
    testimonials = Testimonial.objects.filter(is_active=True).order_by("sort_order", "name")

    context = {
        "company": company,
        "services": services,
        "images": images,
        "founders": founders,
        "testimonials": testimonials,
        "contact_form": form,
    }
    return render(request, "borewells/single_page.html", context)


# Custom Admin (not Django admin)

def admin_login(request):
    if request.user.is_authenticated:
        return redirect("admin_dashboard")
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            return redirect("admin_dashboard")
        messages.error(request, "Invalid credentials or not authorized.")
    return render(request, "borewells/admin_login.html")


def admin_logout(request):
    logout(request)
    return redirect("admin_login")


@login_required(login_url="/admin/login/")
def admin_dashboard(request):
    return render(
        request,
        "borewells/admin_dashboard.html",
        {
            "company": CompanyInfo.objects.first(),
            "service_count": ServiceCharge.objects.count(),
            "image_count": GalleryImage.objects.count(),
            "founder_count": Founder.objects.count(),
            "message_count": ContactMessage.objects.count(),
        },
    )


@login_required(login_url="/admin/login/")
def admin_company(request):
    obj = CompanyInfo.objects.first() or CompanyInfo()
    if request.method == "POST":
        form = CompanyInfoForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, "Company info saved")
            return redirect("admin_company")
    else:
        form = CompanyInfoForm(instance=obj)
    return render(request, "borewells/admin_company.html", {"form": form, "company": CompanyInfo.objects.first()})


@login_required(login_url="/admin/login/")
def admin_services(request):
    if request.method == "POST":
        form = ServiceChargeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("admin_services")
    else:
        form = ServiceChargeForm()
    services = ServiceCharge.objects.all()
    return render(request, "borewells/admin_services.html", {"form": form, "services": services})


@login_required(login_url="/admin/login/")
def admin_service_edit(request, pk):
    item = get_object_or_404(ServiceCharge, pk=pk)
    if request.method == "POST":
        form = ServiceChargeForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect("admin_services")
    else:
        form = ServiceChargeForm(instance=item)
    return render(request, "borewells/admin_service_edit.html", {"form": form, "item": item})


@login_required(login_url="/admin/login/")
def admin_service_delete(request, pk):
    item = get_object_or_404(ServiceCharge, pk=pk)
    item.delete()
    return redirect("admin_services")


@login_required(login_url="/admin/login/")
def admin_gallery(request):
    if request.method == "POST":
        form = GalleryImageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("admin_gallery")
    else:
        form = GalleryImageForm()
    images = GalleryImage.objects.all()
    return render(request, "borewells/admin_gallery.html", {"form": form, "images": images})


@login_required(login_url="/admin/login/")
def admin_gallery_delete(request, pk):
    img = get_object_or_404(GalleryImage, pk=pk)
    img.delete()
    return redirect("admin_gallery")


@login_required(login_url="/admin/login/")
def admin_founders(request):
    if request.method == "POST":
        form = FounderForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("admin_founders")
    else:
        form = FounderForm()
    founders = Founder.objects.all()
    return render(request, "borewells/admin_founders.html", {"form": form, "founders": founders})


@login_required(login_url="/admin/login/")
def admin_founder_edit(request, pk):
    item = get_object_or_404(Founder, pk=pk)
    if request.method == "POST":
        form = FounderForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, "Founder updated")
            return redirect("admin_founders")
    else:
        form = FounderForm(instance=item)
    return render(request, "borewells/admin_founder_edit.html", {"form": form, "item": item})


@login_required(login_url="/admin/login/")
def admin_founder_delete(request, pk):
    f = get_object_or_404(Founder, pk=pk)
    f.delete()
    return redirect("admin_founders")


@login_required(login_url="/admin/login/")
def admin_testimonials(request):
    if request.method == "POST":
        from .forms import TestimonialForm
        form = TestimonialForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("admin_testimonials")
    else:
        from .forms import TestimonialForm
        form = TestimonialForm()
    items = Testimonial.objects.all()
    return render(request, "borewells/admin_testimonials.html", {"form": form, "testimonials": items})


@login_required(login_url="/admin/login/")
def admin_testimonial_delete(request, pk):
    t = get_object_or_404(Testimonial, pk=pk)
    t.delete()
    return redirect("admin_testimonials")


@login_required(login_url="/admin/login/")
def admin_testimonial_edit(request, pk):
    from .forms import TestimonialForm
    item = get_object_or_404(Testimonial, pk=pk)
    if request.method == "POST":
        form = TestimonialForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, "Testimonial updated")
            return redirect("admin_testimonials")
    else:
        form = TestimonialForm(instance=item)
    return render(request, "borewells/admin_testimonial_edit.html", {"form": form, "item": item})


@login_required(login_url="/admin/login/")
def admin_messages(request):
    # Mark all unseen as viewed upon visiting
    ContactMessage.objects.filter(is_viewed=False).update(is_viewed=True)
    items = ContactMessage.objects.order_by("-created_at")
    return render(request, "borewells/admin_messages.html", {"messages_list": items})
