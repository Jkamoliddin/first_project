from django.shortcuts import render, redirect, get_object_or_404
from games.models import Game, Genre, GameDetail, Review, Like
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView, DetailView, View
from django.http import JsonResponse

class GameDetails(DetailView):
    model = Game
    template_name = 'filter_games/filter_games_details.html'
    context_object_name = 'game'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        review = self.object
        
        context['game_detail'] = GameDetail.objects.filter(game=self.object)
        context['reviews'] = Review.objects.filter(game=self.object)
        return context
    
    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        
        text = request.POST.get('text_reviews')

        if not text:
            text = ""
            
        rating = self.request.POST.get('rating_reviews')
        
        if rating is None:
            rating = 0
        else:
            rating = float(rating)
                
        
        if request.user.is_authenticated:
            Review.objects.create(
                game=self.object,
                user=request.user,
                text_reviews=text,
                rating_reviews=rating,            
            )
        return redirect(request.path)

class GameFilter(ListView):
    model = Game
    template_name = 'filter_games/filter_games.html'
    context_object_name = 'games'
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        genre_id = self.request.GET.get('genre')
        min_rating = self.request.GET.get('min_rating')
        max_rating = self.request.GET.get('max_rating')
        
        if min_rating:
            min_rating = float(min_rating)
        else:
            min_rating = 0
            
        if max_rating:
            max_rating = float(max_rating)
        else:
            max_rating = 10
            
        if genre_id:
            queryset = queryset.filter(genre_id=genre_id)
        
        queryset = queryset.filter(rated__gte=min_rating, rated__lte=max_rating)
        
        return queryset

    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['genres'] = Genre.objects.all()
        return context

class ToggleLikes(View):
    def post(self, request, pk):
        review = get_object_or_404(Review, pk=pk)

        like, created = Like.objects.get_or_create(user=request.user, review=review)

        if not created:
            like.delete()
            liked = False
        else:
            liked = True

        likes_count = Like.objects.filter(review=review).count()
        
        return JsonResponse({
            'liked': liked,
            'likes_count': likes_count
        })


# Create your views here.

# def game_details(request, game_id):
#     game = get_object_or_404(Game, id=game_id)
#     game_detail = GameDetail.objects.filter(game_id=game_id)
#     return render(request, 'filter_games/filter_games_details.html', {'game': game, 'game_details': game_detail})

# def filter_games(request):
#     games = Game.objects.all()
#     genre = Genre.objects.all()
        
#     genre_id = request.GET.get('genre')
#     min_rating = request.GET.get('min_rating')
#     max_rating = request.GET.get('max_rating')

#     if min_rating:
#         min_rating = float(min_rating)
#     else:
#         min_rating = 0

#     if max_rating:
#         max_rating = float(max_rating)
#     else:
#         max_rating = 10
        
#     if genre_id:
#         games = games.filter(genre_id=genre_id)
            
#     games = games.filter(rated__gte=min_rating, rated__lte=max_rating)

#     return render(request, 'filter_games/filter_games.html', {'games': games, 'genres': genre})

# @login_required
# def reviews(request, game_id):
#     game = get_object_or_404(Game, id=game_id)
    
#     if request.method == 'POST':
#         text_reviews = request.POST.get('text_reviews')
#         rating_reviews = request.POST.get('rating_reviews')
        
#         Review.objects.create(
#             game=game,
#             user=request.user,
#             text_reviews=text_reviews,
#             rating_reviews=rating_reviews,
#         )
#         return redirect('game_detail', pk=game.id)
    
#     reviews = Review.objects.filter(game=game)
        
#     return render(request, 'filter_games/filter_games_details.html', {'game': game, 'reviews': reviews})