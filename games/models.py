from django.db import models
from django.utils import timezone


class Game(models.Model):
    name = models.CharField(max_length=100)
    rated = models.FloatField(max_length=100)
    release_date = models.DateField()
    description = models.TextField()
    genre = models.ForeignKey('Genre', on_delete=models.DO_NOTHING, null=True)
    image = models.ImageField(upload_to='game_images/', null=True, blank=True)
    

    def __str__(self):
        return self.name
    class Meta:
        verbose_name = "Игра"
        verbose_name_plural = "Игры"
    
class Genre(models.Model):
    genre = models.CharField(max_length=100)

    def __str__(self):
        return self.genre
    
    class Meta:
        verbose_name = "Жанр"
        verbose_name_plural = "Жанры"
    
class Review(models.Model):
    name = models.ForeignKey(Game, on_delete=models.CASCADE, null=True)
    review_text = models.TextField()
    rating = models.IntegerField()
    created_at = models.DateTimeField(default=timezone.now) # во сколько был создан отзыв, по умолчанию - текущее время

    def __str__(self):
        return f"Отзыв на {self.name} - Рейтинг: {self.rating}"
    
    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
    
class GameDetail(models.Model): 
    name = models.ForeignKey(Game, on_delete=models.CASCADE, null=True)
    developer = models.CharField(max_length=100)
    publisher = models.CharField(max_length=100)
    platforms = models.CharField(max_length=200)

    def __str__(self):
        return f"Детали игры {self.name}"
    
    class Meta:
        verbose_name = "Деталь игры"
        verbose_name_plural = "Детали игр"
    
class News(models.Model):
    name_game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='news_game', null=True)
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='news_images/', null=True, blank=True)
    published_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.title} - Новости о {self.name_game}"
    
    class Meta:
        verbose_name = "Новость"
        verbose_name_plural = "Новости"
        
class NewsDetail(models.Model):
    news = models.ForeignKey(News, on_delete=models.CASCADE, related_name='news_detail', null=True)
    content = models.TextField()
    image = models.ImageField(upload_to='news_detail_images/', null=True, blank=True)

    def __str__(self):
        return f"Детали новости {self.news}"
    
    class Meta:
        verbose_name = "Деталь новости"
        verbose_name_plural = "Детали новостей"