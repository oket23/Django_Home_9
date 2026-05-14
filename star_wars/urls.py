from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='sw_home'),

    path('films/', views.FilmListView.as_view(), name='film_list'),
    path('films/<int:id>/', views.FilmDetailView.as_view(), name='film_detail'),

    path('characters/', views.CharacterListView.as_view(), name='character_list'),
    path('characters/<int:id>/', views.CharacterDetailView.as_view(), name='character_detail'),

    path('planets/', views.PlanetListView.as_view(), name='planet_list'),
    path('planets/<int:id>/', views.PlanetDetailView.as_view(), name='planet_detail'),

    path('starships/', views.StarshipListView.as_view(), name='starship_list'),
    path('starships/<int:id>/', views.StarshipDetailView.as_view(), name='starship_detail'),
]