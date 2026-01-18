from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import Vehicle, Claim
from .forms import VehicleForm


# 🏠 Home
def home(request):
    return render(request, 'home.html')


# 📝 Register
def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return render(request, 'register.html')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, 'Registration successful!')
        return redirect('home')

    return render(request, 'register.html')


# 🔐 Login
def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(username=username, password=password)

        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'login.html')


# 🚪 Logout
def user_logout(request):
    logout(request)
    return redirect('login')


# 📊 Dashboard
@login_required
def dashboard(request):
    vehicles = Vehicle.objects.filter(user=request.user)
    claims = Claim.objects.filter(user=request.user)

    claim_dict = {}
    for claim in claims:
        claim_dict[claim.vehicle.id] = claim

    return render(request, 'dashboard.html', {
        'vehicles': vehicles,
        'claim_dict': claim_dict
    })


# ➕ Add Vehicle
@login_required
def add_vehicle(request):
    if request.method == 'POST':
        form = VehicleForm(request.POST)
        if form.is_valid():
            vehicle = form.save(commit=False)
            vehicle.user = request.user
            vehicle.save()
            return redirect('dashboard')
    else:
        form = VehicleForm()

    return render(request, 'add_vehicle.html', {'form': form})


# 🚑 Raise Claim (✅ IMAGE + DESCRIPTION SAVED)
@login_required
def raise_claim(request, vehicle_id):
    vehicle = get_object_or_404(Vehicle, id=vehicle_id, user=request.user)

    if request.method == 'POST':
        description = request.POST.get('description')
        damage_image = request.FILES.get('damage_image')  # 🔥 IMPORTANT

        Claim.objects.create(
            user=request.user,
            vehicle=vehicle,
            description=description,
            damage_image=damage_image,
            status='Pending'
        )

        messages.success(request, 'Claim submitted successfully!')
        return redirect('dashboard')

    return render(request, 'raise_claim.html', {'vehicle': vehicle})
