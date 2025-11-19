from django import forms
from .models import CompanyInfo, ServiceCharge, GalleryImage, Founder, ContactMessage, Testimonial


class CompanyInfoForm(forms.ModelForm):
    class Meta:
        model = CompanyInfo
        fields = [
            'name', 'tagline', 'about', 'established_year', 'address',
            'phone_primary', 'phone_alt', 'email', 'google_maps_embed',
            'logo', 'plumbing_available'
        ]


class ServiceChargeForm(forms.ModelForm):
    class Meta:
        model = ServiceCharge
        fields = ['title', 'description']


class GalleryImageForm(forms.ModelForm):
    class Meta:
        model = GalleryImage
        fields = ['image', 'title', 'caption', 'is_featured', 'sort_order']


class FounderForm(forms.ModelForm):
    class Meta:
        model = Founder
        fields = ['name', 'role', 'phone', 'phone_secondary', 'photo', 'sort_order']


class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'phone', 'email', 'message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        placeholders = {
            'name': 'Full name',
            'phone': 'Best contact number',
            'email': 'Email (optional)',
            'message': 'Tell us about your site, depth or service need',
        }
        for field_name, field in self.fields.items():
            css = field.widget.attrs.get('class', '')
            field.widget.attrs['class'] = f"{css} form-control form-control-modern".strip()
            field.widget.attrs.setdefault('placeholder', placeholders.get(field_name, field.label))
            field.widget.attrs.setdefault('autocomplete', 'off')

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()
        if not phone:
            raise forms.ValidationError('Phone number is required')
        return phone


class TestimonialForm(forms.ModelForm):
    class Meta:
        model = Testimonial
        fields = ['name', 'rating', 'quote']
