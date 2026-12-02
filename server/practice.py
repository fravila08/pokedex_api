# from rest_framework.decorators import api_view
import requests
from dotenv import load_dotenv
import os

load_dotenv('./.env')
print(os.environ.get("X-RAPIDAPI-KEY")) #=> Francisco