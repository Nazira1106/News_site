from django.urls import path
from . import views 

urlpatterns = [
    path('', views.home, name='home'),
    path('search/', views.search_results, name='search_results'),
    path('register/', views.register, name='register'),
    path('news/<slug:slug>/', views.news_detail, name='news_detail'),
    path('dashboard/', views.dashboard_view, name='dashboard_home'),
    path('dashboard/delete/<int:pk>/', views.dashboard_delete_news, name='dashboard_delete_news'),
    path('dashboard/add/', views.dashboard_add_news, name='dashboard_add_news'),
]