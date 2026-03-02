from django.contrib import admin
from kennblog.models import Article

# Register your models here.

class ArticleAd(admin.ModelAdmin):
    list_display = ('titre', 'auteur', 'date_creation')
    list_filter = ('date_creation',)
    search_fields = ('titre', 'contenu')

admin.site.register(Article, ArticleAd)