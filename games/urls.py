from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # path('add_about_game/', views.add_about_game, name='add_about_game'),
]