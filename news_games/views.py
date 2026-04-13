from django.shortcuts import render
from games.models import News, NewsDetail
# Create your views here.

def news(request):
    news_game = News.objects.all()
    return render(request, 'news_games/news_games.html', {'news': news_game})

def news_details(request, news_id):
    news_item = News.objects.filter(id=news_id)
    news_detail = NewsDetail.objects.filter(news_id=news_id)
    return render(request, 'news_games/news_games_details.html', {'news_item': news_item, 'news_details': news_detail})