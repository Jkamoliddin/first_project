from django.urls import path
from .views import filter_games, game_details

urlpatterns = [
    path('', filter_games, name='filter_games'),
    path('details/<int:game_id>/', game_details, name='game_details'),
]