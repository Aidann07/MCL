import os
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm, LoginForm, ProfilePictureForm
from .models import CustomUser


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created! Please log in.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, error)
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.get_display_name()}!')
            next_url = request.POST.get('next') or request.GET.get('next') or '/home/'
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('/')


@login_required
def profile_view(request):
    return render(request, 'accounts/profile.html', {'user': request.user})


@login_required
def upload_picture(request):
    if request.method == 'POST':
        form = ProfilePictureForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            # Remove old file if exists
            user = request.user
            if user.profile_picture:
                old_path = user.profile_picture.path
                if os.path.exists(old_path):
                    os.remove(old_path)
            form.save()
            messages.success(request, 'Profile picture updated successfully!')
        else:
            messages.error(request, 'Only image formats are allowed (jpeg, png, gif, webp).')
    return redirect('profile')


@login_required
def delete_picture(request):
    if request.method == 'POST':
        user = request.user
        if user.profile_picture:
            # Delete file from filesystem
            if os.path.exists(user.profile_picture.path):
                os.remove(user.profile_picture.path)
            # Clear DB field
            user.profile_picture = None
            user.save()
            messages.info(request, 'Profile picture removed.')
        else:
            messages.error(request, 'No picture to remove.')
    return redirect('profile')


@login_required
def admin_users_view(request):
    if not request.user.is_staff:
        messages.error(request, 'Access denied.')
        return redirect('home')
    users = CustomUser.objects.all().order_by('-date_joined')
    total = users.count()
    with_pic = users.exclude(profile_picture='').exclude(profile_picture=None).count()
    return render(request, 'accounts/admin_users.html', {
        'users': users,
        'total': total,
        'with_pic': with_pic,
        'without_pic': total - with_pic,
    })
