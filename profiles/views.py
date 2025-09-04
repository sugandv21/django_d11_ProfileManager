from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .forms import ProfileForm


def home(request):
    from .models import Profile
    profiles = Profile.objects.select_related("user")  
    return render(request, 'profiles/home.html', {"profiles": profiles})


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # log user in immediately
            return redirect('profile_detail')
    else:
        form = UserCreationForm()
    return render(request, 'profiles/signup.html', {'form': form})



@login_required
def profile_detail(request):
    """Show profile details only"""
    profile = request.user.profile
    return render(request, 'profiles/profile_detail.html', {'profile': profile})


@login_required
def profile_edit(request):
    """Edit profile on a separate page"""
    profile = request.user.profile
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile_detail')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'profiles/profile_edit.html', {'form': form, 'profile': profile})

@login_required
def delete_profile(request):
    """Show confirmation page and delete profile + user if confirmed"""
    if request.method == "POST":
        user = request.user
        user.profile.delete()  
        user.delete()       
        return redirect('home')
    return render(request, 'profiles/profile_confirm_delete.html')