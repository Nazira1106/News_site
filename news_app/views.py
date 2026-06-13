from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.db.models import Q
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import News
from .forms import NewsForm

def home(request):
    # Avvalgidek barcha yangiliklarni shunchaki 'news' nomi bilan shablonga beramiz
    news = News.objects.all()
    return render(request, 'home.html', {'news': news})

def news_detail(request, pk):
    # Slug o'rniga yana eski pk (ID) bo'yicha yangilikni topamiz
    article = get_object_or_404(News, pk=pk)
    return render(request, 'news_detail.html', {'article': article})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

def news_list(request):
    news = News.objects.all()
    return render(request, 'news_list.html', {'news': news})

def search_results(request):
    query = request.GET.get('q', '').strip()
    results = News.objects.none()
    if query:
        results = News.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )
    return render(request, 'search_results.html', {
        'results': results,
        'query': query,
    })

def dashboard_view(request):
    news_list = News.objects.all()
    return render(request, 'dashboard/admin.html', {'news_list': news_list})

def dashboard_add_news(request):
    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('dashboard_home')
    else:
        form = NewsForm()
    return render(request, 'dashboard/add_news.html', {'form': form})

def dashboard_delete_news(request, pk):
    news = get_object_or_404(News, pk=pk)
    if request.method == 'POST':
        news.delete()
    return redirect('dashboard_home')