from django.shortcuts import render
from .models import Game, News, NewsDetail
# from django.contrib.auth import authenticate, login, logout
# from django.shortcuts import redirect
# from django.contrib.auth.models import User

# Create your views here.

def home(request):
    games = Game.objects.all()
    return render(request, 'games/home.html', {'games': games})

# def add_game(request):
#     if request.method == 'POST':
        