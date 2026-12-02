from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.decorators import api_view
from rest_framework.response import Response
import requests
import os
from pokedex_proj.settings import DATABASES

# Create your views here.
class GetPokemonImage(APIView):
    
    def get(self, request, pokemon_name):
        try:
            response = requests.get(
                f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}/"
            )
            data = response.json() # returns a readable dict 
            return Response(
                data.get("sprites").get("front_default")
            )
        except Exception as e:
            print(e.message)
            return Response("Oops something went wrong", status=500)
        
class GetExercises(APIView):
    
    def get(self, request):
        
        url = "https://exercisedb.p.rapidapi.com/exercises/name/bench%20press"

        querystring = {"limit":"5"}

        # SECRET
        headers = {
            "x-rapidapi-key": os.environ.get("X-RAPIDAPI-KEY"),
            "x-rapidapi-host": "exercisedb.p.rapidapi.com"
        }

        response = requests.get(url, headers=headers, params=querystring) # %20
        # "https://exercisedb.p.rapidapi.com/exercises/name/bench%20press?limit=10"
        print(response) # attributes = content, status, headers, origin, method = json() => dict|list[dict]
        data = response.json()
        return Response(data)
    
