from django.shortcuts import render, redirect
from .forms import RegisterForm
from django.contrib.auth.views import LoginView
from django.contrib.auth import logout

# Create your views here.

class ProfileGamesSignUp(LoginView):
    template_name = 'profile_games/profile_games_sign_up.html'
    
def profile_games_logout(request):
    logout(request)
    return redirect('home')

def profile_games_register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        else:
            print(form.errors)
    else:
        form = RegisterForm()
        
    return render(request, 'profile_games/profile_games_register.html', {'form': form})