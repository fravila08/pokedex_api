from django.urls import path
from .views import GetPokemonImage, GetExercises

urlpatterns = [
    path("get-image/<str:pokemon_name>/", GetPokemonImage.as_view()),
    path("get-exercises/", GetExercises.as_view())
]

