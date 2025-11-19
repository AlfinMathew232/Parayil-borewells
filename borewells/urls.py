from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('contact/submit/', views.contact_submit, name='contact_submit'),

    # Custom admin (not Django admin)
    path('admin/login/', views.admin_login, name='admin_login'),
    path('admin/logout/', views.admin_logout, name='admin_logout'),
    path('admin/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/company/', views.admin_company, name='admin_company'),
    path('admin/services/', views.admin_services, name='admin_services'),
    path('admin/services/<int:pk>/edit/', views.admin_service_edit, name='admin_service_edit'),
    path('admin/services/<int:pk>/delete/', views.admin_service_delete, name='admin_service_delete'),
    path('admin/gallery/', views.admin_gallery, name='admin_gallery'),
    path('admin/gallery/<int:pk>/delete/', views.admin_gallery_delete, name='admin_gallery_delete'),
    path('admin/founders/', views.admin_founders, name='admin_founders'),
    path('admin/founders/<int:pk>/edit/', views.admin_founder_edit, name='admin_founder_edit'),
    path('admin/founders/<int:pk>/delete/', views.admin_founder_delete, name='admin_founder_delete'),
    path('admin/testimonials/', views.admin_testimonials, name='admin_testimonials'),
    path('admin/testimonials/<int:pk>/edit/', views.admin_testimonial_edit, name='admin_testimonial_edit'),
    path('admin/testimonials/<int:pk>/delete/', views.admin_testimonial_delete, name='admin_testimonial_delete'),
    path('admin/messages/', views.admin_messages, name='admin_messages'),
]
