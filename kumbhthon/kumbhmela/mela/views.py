from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import (
    CustomerForm,
    ParkingForm,
    PackageForm,
    ParkingAllotmentForm,
    HotelForm,
    AgentForm,
    BusinessForm,
)
from .models import Package, Agent, Business


# ---------------- LOGIN / LOGOUT / SIGNUP ----------------

def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")
        email = request.POST.get("email", "")

        # Validation
        if password1 != password2:
            return render(
                request,
                "mela/signup.html",
                {"error": "Passwords do not match"},
            )
        
        if len(password1) < 8:
            return render(
                request,
                "mela/signup.html",
                {"error": "Password must be at least 8 characters long"},
            )

        # Create user
        from django.contrib.auth.models import User
        if User.objects.filter(username=username).exists():
            return render(
                request,
                "mela/signup.html",
                {"error": "Username already exists. Please choose another."},
            )

        user = User.objects.create_user(
            username=username,
            password=password1,
            email=email if email else None
        )
        login(request, user)
        messages.success(request, "Account created successfully!")
        return redirect("home")

    return render(request, "mela/signup.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            return render(
                request,
                "mela/login.html",
                {"error": "Invalid username or password"},
            )

    return render(request, "mela/login.html")


def logout_view(request):
    logout(request)
    return redirect("home")


# ---------------- HOME ----------------

def home(request):
    return render(request, "mela/home.html")


# ---------------- CUSTOMER ----------------

@login_required
def customer_registration(request):
    if request.method == "POST":
        form = CustomerForm(request.POST)
        if form.is_valid():
            customer = form.save()
            return render(
                request,
                "mela/customer_success.html",
                {"customer": customer},
            )
    else:
        form = CustomerForm()

    return render(request, "mela/customer_form.html", {"form": form})


# ---------------- PARKING ----------------

@login_required
def parking_registration(request):
    if request.method == "POST":
        form = ParkingForm(request.POST)
        if form.is_valid():
            parking = form.save()
            return render(
                request,
                "mela/parking_success.html",
                {"parking": parking},
            )
    else:
        form = ParkingForm()

    return render(request, "mela/parking_form.html", {"form": form})


# ---------------- PACKAGE BOOKING ----------------

@login_required
def package_booking(request):
    if not Package.objects.exists():
        create_default_packages()

    if request.method == "POST":
        form = PackageForm(request.POST)
        if form.is_valid():
            booking = form.save()
            return render(
                request,
                "mela/package_success.html",
                {"booking": booking},
            )
    else:
        form = PackageForm()

    return render(request, "mela/package_form.html", {"form": form})


def create_default_packages():
    if Package.objects.exists():
        return

    Package.objects.create(
        code="B",
        name="Basic",
        duration_days=1,
        stay_type="Dormitory / Hall stay",
        meals="Breakfast only",
        transport="Group non-AC bus",
        darshan_type="General Snan",
        price_per_person=1500,
        itinerary="Day 1: Arrival, Snan, Departure",
    )

    Package.objects.create(
        code="S",
        name="Standard",
        duration_days=2,
        stay_type="Hotel",
        meals="Breakfast + Dinner",
        transport="AC Vehicle",
        darshan_type="Guided Snan",
        price_per_person=3000,
        itinerary="2 days guided trip",
    )

    Package.objects.create(
        code="P",
        name="Premium",
        duration_days=3,
        stay_type="3 Star Hotel",
        meals="All meals",
        transport="Private AC Vehicle",
        darshan_type="VIP Snan",
        price_per_person=6000,
        itinerary="VIP experience",
    )


# ---------------- PARKING ALLOTMENT ----------------

@login_required
def parking_allotment(request):
    if request.method == "POST":
        form = ParkingAllotmentForm(request.POST)
        if form.is_valid():
            allotment = form.save()
            return render(
                request,
                "mela/parking_allotment_success.html",
                {"allotment": allotment},
            )
    else:
        form = ParkingAllotmentForm()

    return render(
        request,
        "mela/parking_allotment_form.html",
        {"form": form},
    )


# ---------------- HOTEL ----------------

@login_required
def hotel_registration(request):
    if request.method == "POST":
        form = HotelForm(request.POST)
        if form.is_valid():
            booking = form.save()
            return render(
                request,
                "mela/hotel_success.html",
                {"booking": booking},
            )
    else:
        form = HotelForm()

    return render(request, "mela/hotel_form.html", {"form": form})


# ---------------- AGENT ----------------

@login_required
def agent_list(request):
    agents = Agent.objects.all()
    return render(request, "mela/agent_list.html", {"agents": agents})


@login_required
def agent_create(request):
    if request.method == "POST":
        form = AgentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("agent_list")
    else:
        form = AgentForm()

    return render(request, "mela/agent_form.html", {"form": form})


# ---------------- BUSINESS ----------------

@login_required
def business_list(request):
    businesses = Business.objects.all()
    return render(
        request,
        "mela/business_list.html",
        {"businesses": businesses},
    )


@login_required
def business_create(request):
    if request.method == "POST":
        form = BusinessForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("business_list")
    else:
        form = BusinessForm()

    return render(
        request,
        "mela/business_form.html",
        {"form": form},
    )

