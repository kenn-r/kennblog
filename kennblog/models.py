from django.db import models
from django.contrib.auth.models import User
from PIL import Image 
from django import forms

# Importez Image de Pillow

# Create your models here.

class Article(models.Model):
    titre = models.CharField(max_length=50)
    contenu = models.TextField()
    auteur = models.ForeignKey(
        to = User,
        on_delete = models.PROTECT,
        related_name= 'article_ecrits'
    )
    date_creation = models.DateTimeField(auto_now_add=True)
    mise_a_jour = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.titre


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='profile_pics',null=True, blank=True)

    def __str__(self):
        return f'Profil de {self.user.username}'

    # On réécrit la méthode save
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs) # On sauvegarde d'abord l'image normalement

        img = Image.open(self.image.path) # On ouvre l'image sauvegardée

        # Si l'image est plus grande que 300x300 pixels
        if img.height > 300 or img.width > 300:
            output_size = (300, 300)
            img.thumbnail(output_size) # On la redimensionne
            img.save(self.image.path) # On l'écrase avec la version miniature



class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['image'] # Nom du champ dans votre modèle