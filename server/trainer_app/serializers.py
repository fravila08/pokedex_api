from rest_framework.serializers import ModelSerializer, SerializerMethodField
from .models import Trainer

# class TokenSerializer(ModelSerializer):
#     class Meta:
#         model = Token
#         fields = [ 'key' ]

class TrainerSerializer(ModelSerializer):
    token = SerializerMethodField() # => get_token
    
    class Meta:
        model = Trainer
        fields = [ 
            'id', 
            'email', 
            'password',
            'token',
        ]
        extra_kwargs = { 
            "password" : {"write_only" : True},
            "token" : {"read_only":True}
        }
        
    def get_token(self, trainer):
        return trainer.auth_token.key
    
    # TrainerSerializer.update()
    def update(self, trainer, validated_data): # partial=True (update) ModelSerializer(init, data)(update)
        password = validated_data.pop("password", None)
        if password:
            trainer.set_password(password)
        # ModelSerializer.update()
        return super().update(trainer, validated_data)
        
    def create(self, validated_data):
        return Trainer.objects.create_user(**validated_data)