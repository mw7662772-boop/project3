"""URL routes for the blogs app."""

from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('posts/new/', views.new_post, name='new_post'),
    path('posts/<int:pk>/edit/', views.edit_post, name='edit_post'),
]
