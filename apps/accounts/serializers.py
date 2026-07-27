from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only = True, min_length = 6)

    class Meta:

        model = User
        fields = ['id', 'username', 'email', 'password']

    def create(self, validated_data):

        return User.objects.create_user(**validated_data)
    

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    
    def validate(self, attrs):
        
        data = super().validate(attrs)

        data['user'] = {

            'id': self.user.id,
            'username': self.user.username,
            'email': self.user.email
        }

        return data    
    

class UserListSerializer(serializers.ModelSerializer):

    class Meta:
        
        model = User
        fields = ['id', 'username', 'email']    