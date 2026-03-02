from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from kennblog.form import ArticleForm, ProfileUpdateForm
from kennblog.models import Article
from .models import Profile
from django.contrib.auth.decorators import login_required

# Create your views here.

def accueil(request):
    articles = Article.objects.all().order_by('-date_creation')
    context = {
        'article : article'
    }
    return render(request, 'accueil.html', {'article': article})


def inscription(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
        return redirect ('creer')
    else:
        form = UserCreationForm()

    return render(request, 'inscription.html', {'form': form})



def deconnexion(request):
    logout(request)
    return redirect('connexion')



def connexion(request):
    if request.method == 'POST':
        form = AuthenticationForm(request=request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
        return redirect('creer')
    else:
        form = AuthenticationForm()
        return render(request, 'connexion.html', {'form': form})
    
@login_required   
def creer(request):
    if request.method =="POST":
        form = ArticleForm(request.POST)
        if form.is_valid():
            nouvel_art = form.save(commit=False)
            nouvel_art.auteur = request.user
            nouvel_art.save()
    
    form = ArticleForm()
    mes_articles = Article.objects.all()
    return render(request, 'creer.html', {'form': form ,
                                          'article': mes_articles})

@login_required
def detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    context = {
        'article' : article
    }
    return render(request,'detail.html', context)

@login_required
def modifier(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if article.auteur != request.user:
        return redirect('detail', pk = article.pk)
    if request.method=='POST':
        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
        return redirect('detail', pk = article.pk)
    else :
        form=ArticleForm(instance=article)
    context = {

        'form' : form,
        'action': 'modifier',
        'article': [article],
    }
    return render(request,'creer.html', context)


from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required


@login_required
def modifier_profil(request):

    try:
        # On essaie de récupérer le profil de l'utilisateur connecté
        user_profile = request.user.profile
    except Profile.DoesNotExist:
        # S'il n'existe pas, on le crée à la volée
        user_profile = Profile.objects.create(user=request.user)

    if request.method == 'POST':
        # Ici, tu traiteras ton formulaire plus tard
        # On passe request.FILES pour l'image et instance pour modifier le profil existant
        form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        if form.is_valid():
            form.save()
            return redirect('accueil') # Redirige vers l'accueil après l'ajout
    else:
        form = ProfileUpdateForm(instance=request.user.profile)
    
    return render(request, 'modifier_profil.html', {'form': form})



@login_required
def supprimer(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if article.auteur != request.user:
        return redirect('detail', pk = article.pk)
    if request.method=='POST':
        article.delete ()
        return redirect('accueil')
    else : ArticleForm()
    context = {
        'article': article
    }

    return render(request, 'confirmer.html')


def confirmer(request):
    logout(request)
    return render(request, 'confirmer.html')


def article(request):
    articles = Article.objects.all().order_by('-date_creation')
    context = {
        'article' : article
    }
    return render(request, 'article.html', context)
