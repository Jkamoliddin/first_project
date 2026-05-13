from django.shortcuts import render, redirect
from games.models import UserProfile
from .forms import RegisterForm
from django.contrib.auth.views import LoginView
from django.contrib.auth import logout, login
from django.contrib.auth.models import User

# Create your views here.

class ProfileGamesSignUp(LoginView):
    template_name = 'profile_games/profile_games_sign_up.html'
    
def profile_games_logout(request):
    logout(request)
    return redirect('home')

def profile_games_register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            request.session['user_id'] = user.id
            
            return redirect('profile_games_register_name')
    else:
        form = RegisterForm()

    return render(request, 'profile_games/profile_games_register.html', {'form': form})

def profile_games_register_name(request):
    user_id = request.session.get('user_id')
    
    if not user_id:
        return redirect('profile_games_register')
    
    user = User.objects.get(id=user_id)
    
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        middle_name = request.POST.get('middle_name')
        
        user.first_name = first_name
        user.last_name = last_name
        user.save()
        
        profile, created = UserProfile.objects.get_or_create(user=user)
        profile.middle_name = middle_name
        profile.save()
        
        return redirect('login')
    
    return render(request, 'profile_games/profile_games_register_name.html')