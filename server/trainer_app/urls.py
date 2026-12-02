from django.urls import path
from .views import RegisterUser, Me, LogOut, LogIn

urlpatterns = [
    path('register/', RegisterUser.as_view()),
    path('logout/', LogOut.as_view()),
    path('login/', LogIn.as_view()),
    path('me/', Me.as_view()),
]
