from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from bookings.models import FlightRequest, HotelRequest, VisaApplication, TourBooking
from django.contrib.auth import authenticate, login as auth_login


def login(request):
    """User login"""
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'auth/login.html')

def register(request):
    """User registration"""
    from django.contrib import messages
from django.contrib.auth import get_user_model
from django.shortcuts import render, redirect

User = get_user_model()


def register(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        username = request.POST.get("username")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        password = request.POST.get("password1")
        confirm_password = request.POST.get("password2")

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("register")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect("register")
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect("register")

        if User.objects.filter(phone=phone).exists():
            messages.error(request, "Phone number already exists.")
            return redirect("register")

        user = User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=username,
            email=email,
            phone=phone,
            password=password,
        )

        messages.success(request, "Account created successfully.")
        return redirect("login")

    return render(request, "auth/register.html")

@login_required(login_url='login')
def dashboard(request):
    """User dashboard"""
    user = request.user
    context = {
        'flights': user.flight_requests.all(),
        'hotels': user.hotel_requests.all(),
        'visas': user.visa_applications.all(),
        'tours': user.tour_bookings.all(),
    }
    return render(request, 'dashboard/dashboard.html', context)

@login_required(login_url='login')
def edit_profile(request):
    """Edit user profile"""
    user = request.user
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        country = request.POST.get('country')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        bio = request.POST.get('bio')
        if username:
            user.username = username
        if email:
            user.email = email
        if phone:
            user.phone = phone
        if bio:
            user.bio = bio
        if first_name:
            user.first_name = first_name
        if last_name:
            user.last_name = last_name
        if country:
            user.country = country
        if phone:
            user.phone = phone
        if bio:
            user.bio = bio
        user.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('dashboard')
    
    return render(request, 'dashboard/edit_profile.html', {'user': user})
