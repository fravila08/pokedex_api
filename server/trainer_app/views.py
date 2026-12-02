from django.shortcuts import render
from .serializers import TrainerSerializer, Trainer
from .models import Token
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import login, logout, authenticate
from rest_framework.authentication import TokenAuthentication, SessionAuthentication
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly, AllowAny

# Create your views here.
class RegisterUser(APIView):
    authentication_classes = []
    permission_classes = [ AllowAny ]
    
    def post(self, request):
        print(request)
        client_data = request.data.copy()
        ser_trainer = TrainerSerializer(
            data = client_data
        )
        ser_trainer.is_valid(raise_exception=True)
        user = ser_trainer.save()
        login(request, user=user)
        return Response(ser_trainer.data, status = 201)
    
class LogIn(APIView):
    authentication_classes = []
    permission_classes = [ AllowAny ]
    
    def post(self, request):
        client_data = request.data.copy()
        # user = Trainer.objects.get(
        #     email = client_data['email'],
        #     password = client_data['password'] # = fr
        # )
        user = authenticate(
            request=request, 
            email = client_data['email'],
            password = client_data['password']
        )
        if not user:
            return Response("No user matching credentials", status=401)
        Token.objects.get_or_create(user=user) # from different devices
        ser_trainer = TrainerSerializer(user)
        login(request, user=user)
        return Response(ser_trainer.data, status = 201)

    
class Me(APIView):
    authentication_classes = [
        TokenAuthentication
    ]
    permission_classes = [
        IsAuthenticated
    ]
    
    def get(self, request):
        print(request.user)
        return Response(
            TrainerSerializer(request.user).data
        )
        
    def patch(self, request):
        new_data = request.data
        user = request.user
        ser_user = TrainerSerializer(
            user,
            data = new_data,
            partial=True
        )
        ser_user.is_valid(raise_exception=True)
        user = ser_user.save() # writing
        return Response(ser_user.data)


class LogOut(APIView):
    authentication_classes = [
        TokenAuthentication
    ]
    permission_classes = [
        IsAuthenticated
    ]
    
    def post(self, request):
        request.user.auth_token.delete()
        logout(request)
        return Response(status=204)