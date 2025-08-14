from django.urls import path
from Remote_User import views

urlpatterns = [
    path('',                     views.login           , name='login'),
    path('logout/',              views.user_logout     , name='logout'),
    path('register/',            views.register        , name='register'),
    path('profile/',             views.view_profile    , name='view_profile'),

    path('tweet/new/',           views.post_tweet      , name='post_tweet'),
    path('tweets/',              views.view_all_tweets , name='view_all_tweets'),
    path('tweet/<int:pk>/review/',views.review         , name='review'),

    path('reviews/',             views.view_reviews    , name='view_reviews'),
    path('rate/<int:pk>/',       views.rate            , name='rate'),
    path('dislike/<int:pk>/',    views.dislike         , name='dislike'),
    path('trending/',            views.view_trending   , name='view_trending'),
]
