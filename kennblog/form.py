from django import forms 
from kennblog.models import Article
from .models import Profile

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['titre', 'contenu']

    

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        # 'image' doit correspondre exactement au nom du champ ImageField dans votre modèle Profile
        fields = ['image']
        
        # Optionnel : pour rendre le formulaire plus joli
        labels = {
            'image': 'Choisir une nouvelle photo de profil',
        }