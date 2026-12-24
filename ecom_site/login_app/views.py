from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import make_password
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import UserSignUp,User_info
from django.contrib.auth.hashers import check_password


def home(request):
    return render(request, 'login_app/index.html')

def about(request):
    return render(request, 'login_app/about.html')


def products(request):
    return render(request, 'login_app/products.html')


def t_shirt(request):
    return render(request, 'login_app/t_shirt.html')



def kids_items(request):
    return render(request, 'login_app/kids_item.html')



def pants(request):
    return render(request, 'login_app/pants.html')



def cosmetics(request):
    return render(request, 'login_app/cosmetics.html')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        subject = f"Contact from {name}"
        full_message = f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}"

        try:
            send_mail(
                subject,
                full_message,
                settings.EMAIL_HOST_USER,
                [settings.EMAIL_HOST_USER],
                fail_silently=False,
            )
            return render(request, 'login_app/contact_success.html')
        except Exception as e:
            return render(request, 'login_app/about.html', {'error': str(e)})

    return render(request, 'login_app/about.html')


def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email    = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('signup')

        if UserSignUp.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return redirect('signup')

        hashed_password = make_password(password) 
        user = UserSignUp(username=username, email=email, password=hashed_password)
        user.save()

        messages.success(request, "Account created! Please login.")
        return redirect('login_auth')

    return render(request, 'login_app/signup.html')


def login_auth(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = UserSignUp.objects.get(email=email)
        except UserSignUp.DoesNotExist:
            messages.error(request, "User does not exist.")
            return redirect('login_auth')

        if check_password(password, user.password):
            request.session['user_id'] = user.id
            request.session['user_name'] = user.username
            messages.success(request, "Login successful!")
            return redirect('home')
        else:
            messages.error(request, "Invalid password.")
            return redirect('login_auth')
    
    return render(request, 'login_app/login.html')

@login_required
def logout_user(request):
    request.session.flush()  
    messages.success(request, "You have been logged out.")
    return redirect('home')