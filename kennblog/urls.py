from django.urls import path
from .import views


urlpatterns = [
    path('', views.accueil, name = 'accueil'),
    path('inscription', views.inscription, name = 'inscription'),
    path('deconnexion', views.deconnexion, name = 'deconnexion'),
    path('connexion', views.connexion, name = 'connexion'),
    path('creer', views.creer, name = 'creer'),
    path('article', views.article, name = 'article'),
    path('detail/<int:pk>/', views.detail, name = 'detail'),
    path('modifier/<int:pk>', views.modifier, name = 'modifier'),
    path('supprimer/<int:pk>', views.supprimer, name = 'supprimer'),
    path('confirmer/<int:pk>', views.confirmer, name = 'confirmer'),
    path('profile/edit/', views.modifier_profil, name='modifier_profil'),
]

