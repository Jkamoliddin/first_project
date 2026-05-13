from django.urls import path
from .views import ProfileGamesSignUp, profile_games_register, profile_games_logout, profile_games_register_name

urlpatterns = [
    path("logout/", profile_games_logout, name="logout"),
    path('login/', ProfileGamesSignUp.as_view(), name='login'),
    path('register/', profile_games_register, name='register'),
    path('register_name/', profile_games_register_name, name='register_name'),
]