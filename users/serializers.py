from django.contrib.auth.hashers import make_password
from rest_framework import serializers
from .models import User

class UserRegisterSerializer(serializers.ModelSerializer):
    # password_1 = serializers.CharField(style={'input_type': 'password'})
    password_2 = serializers.CharField(style={'input_type': 'password'},write_only=True)

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email','phone_number','password','password_2']
        extra_kwargs = {'password': {'write_only': True}}

    def validate(self, attrs):
        # if data['password'] != data['password_2']:
        #     raise serializers.ValidationError('Passwords must match')
        # return data
        password = attrs.get('password')
        password_2 = attrs.get('password_2')
        if password != password_2:
            raise serializers.ValidationError('Passwords does not match')
        return attrs

    def create(self, validated_data):
        validated_data.pop('password_2')
        validated_data['password'] = make_password(validated_data['password'])
        return User.objects.create(**validated_data)

class UserLoginSerializer(serializers.Serializer):

    email = serializers.EmailField()
    password = serializers.CharField(style={'input_type': 'password'})

