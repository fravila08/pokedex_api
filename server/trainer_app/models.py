from django.db import models
from django.contrib.auth.models import (
    AbstractBaseUser,
    PermissionsMixin,
    BaseUserManager
)
from rest_framework.authtoken.models import Token
# from django.core.exceptions import ValidationError

# Create your models here.
    # - The AbstractBaseUser
    # - PermissionsMixin
    # - BaseUserManager

# !Trainer.objects.create()
# √Trainer.objects.create_user(
#     email = "fr@fr.com",
#     password = "fr"
# )
# Trainer.objects.create_superuser(
#     email = "fr@fr.com",
#     password = "password",
#     is_staff = True,
#     is_active = False,
#     last_login = date.now()
# )
# serializer.save() # INSERT
# Pokemon(name='Pikachu').save() # INSERT

class UserManager(BaseUserManager):
    
    def create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError("Email field is *required*")
        email = self.normalize_email(email) #normalized
        user = self.model(email=email, **extra_fields) # !password !INSERTING
        user.set_password(password) # hashing of password
        user.save() # INSERT (formulates an ID)
        Token.objects.create(user=user)
        return user
    
    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(email, password, **extra_fields)
        
    
class Trainer(AbstractBaseUser, PermissionsMixin): #Inheritance
    # auth_token = connects to Token class post 1-1 connection
    #?? TOKEN
    email = models.EmailField(unique=True) # DT ROW (CREATION)
    # username = models.Charfield(unique=True)
    # USERNAME???
    USERNAME_FIELD = 'email' # reference to the DT ROW
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    
    #??? manager??
    objects = UserManager() # COMPOSITION
    
    "ABSTRACTBASEUSER INHERITANCE"
    # password = models.CharField(_("password"), max_length=128)
    # last_login = models.DateTimeField(_("last login"), blank=True, null=True)
    # is_active = True
    # REQUIRED_FIELDS = ['email'] # Polymorphism
    
    "PERMISSIONSMIXIN INHERITANCE"
    # is_superuser = models.BooleanField()
    # groups = models.ManyToManyField()
    # user_permissions = models.ManyToManyField()
    
    def __str__(self):
        return f"{self.email}"