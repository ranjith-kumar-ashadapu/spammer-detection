from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.admin_login, name='admin_login'),
    path('home/', views.admin_home, name='admin_home'),
    path('users/', views.view_all_users, name='view_all_users'),
    path('spam-users/', views.view_spam_users, name='view_spam_users'),
    path('fake-users/', views.view_fake_users, name='view_fake_users'),
    path('tweets/', views.view_all_tweets, name='view_all_tweets'),
    path('reviews/', views.view_all_reviews, name='view_all_reviews'),
]
