from django.urls import path
from . import views

urlpatterns = [
    path('', views.movie_list, name='movie_list'),
    path('movie/add/', views.add_movie, name='add_movie'),
    path('movie/<int:pk>/', views.movie_detail, name='movie_detail'),
    path('movie/<int:pk>/delete/', views.delete_movie, name='delete_movie'),
    path('review/<int:pk>/delete/', views.delete_review, name='delete_review'),
]
