from django.urls import path
from .views import GameFilter, GameDetails, ToggleLikes

urlpatterns = [
    path('', GameFilter.as_view(), name='filter_games'),
    path('details/<int:pk>/', GameDetails.as_view(), name='game_detail'),
    path('<int:pk>/like/', ToggleLikes.as_view(), name='review_like')
]