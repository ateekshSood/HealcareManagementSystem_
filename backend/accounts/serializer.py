from rest_framework import serializers
from django.contrib.auth import get_user_model 
from .models import PatientProfile 

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    
    password = serializers.CharField(write_only = True , min_lenght = 8)
    another_password = serializers.CharField(write_only = True)
    
    class Meta:
        
        model = User 
        fields = ['username', 'email', 'first_name', 'last_name',
                  'phone', 'date_of_birth', 'password', 'password2']
        
    def validate(self , data):
        
        if data['password'] != data['password2']:
            raise serializers.ValidationError("your password did not match LLLLLLLL imagine not being able to type same password again")
        
        return data  
    
    def create(self , validated_data):
        
        validated_data.pop('another_password')
        password = validated_data.pop('password')
        user = User(**validated_data , role='patient')
        user.set_password(password)
        user.save()
        
        PatientProfile.objects.create(user=user)
        return user 
    
class User_serializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name',
                  'role', 'phone', 'date_of_birth']
 
    
    

