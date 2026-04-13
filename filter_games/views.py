from django.shortcuts import render
from games.models import Game, Genre, GameDetail

# Create your views here.

def game_details(request, game_id):
    game = Game.objects.filter(id=game_id)
    game_detail = GameDetail.objects.filter(name_id=game_id)
    return render(request, 'filter_games/filter_games_details.html', {'games': game, 'game_details': game_detail})

def filter_games(request):
    games = Game.objects.all()
    genre = Genre.objects.all()
    
    genre_id = request.GET.get('genre')
    min_rating = request.GET.get('min_rating')
    max_rating = request.GET.get('max_rating')

    if min_rating:
        min_rating = float(min_rating)
    else:
        min_rating = 0

    if max_rating:
        max_rating = float(max_rating)
    else:
        max_rating = 10
    
    if genre_id:
        games = games.filter(genre_id=genre_id)
        
    games = games.filter(rated__gte=min_rating, rated__lte=max_rating)

    return render(request, 'filter_games/filter_games.html', {'games': games, 'genres': genre})