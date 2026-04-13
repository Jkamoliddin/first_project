from django.urls import path
from .views import news, news_details

urlpatterns = [
    path('news/', news, name='news'),
    path('news/<int:news_id>/', news_details, name='news_details'),
]