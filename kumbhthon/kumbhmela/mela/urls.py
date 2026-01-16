from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.home, name="home"),

    path("login/", views.login_view, name="login"),
    path("signup/", views.signup_view, name="signup"),
    path("logout/", views.logout_view, name="logout"),
    
    # Password Reset URLs
    path("password-reset/", auth_views.PasswordResetView.as_view(
        template_name="mela/password_reset.html",
        email_template_name="mela/password_reset_email.html",
        subject_template_name="mela/password_reset_subject.txt",
        success_url="/password-reset-done/"
    ), name="password_reset"),
    
    path("password-reset-done/", auth_views.PasswordResetDoneView.as_view(
        template_name="mela/password_reset_done.html"
    ), name="password_reset_done"),
    
    path("password-reset-confirm/<uidb64>/<token>/", auth_views.PasswordResetConfirmView.as_view(
        template_name="mela/password_reset_confirm.html",
        success_url="/password-reset-complete/"
    ), name="password_reset_confirm"),
    
    path("password-reset-complete/", auth_views.PasswordResetCompleteView.as_view(
        template_name="mela/password_reset_complete.html"
    ), name="password_reset_complete"),

    path("customer/register/", views.customer_registration, name="customer_register"),
    path("parking/register/", views.parking_registration, name="parking_register"),
    path("package/book/", views.package_booking, name="package_booking"),
    path("parking/allotment/", views.parking_allotment, name="parking_allotment"),
    path("hotel/register/", views.hotel_registration, name="hotel_register"),

    path("agents/", views.agent_list, name="agent_list"),
    path("agents/add/", views.agent_create, name="agent_create"),

    path("business/", views.business_list, name="business_list"),
    path("business/add/", views.business_create, name="business_create"),
]
