from django.contrib import admin
from .models import Game, Genre, Review, GameDetail, News, NewsDetail, Like

# Register your models here.

admin.site.register(Game)
admin.site.register(Genre)
admin.site.register(Review)
admin.site.register(GameDetail)
admin.site.register(News)
admin.site.register(NewsDetail)
admin.site.register(Like)