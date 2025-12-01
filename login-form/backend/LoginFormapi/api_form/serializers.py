from rest_framework import serializers
from api_form.models import MyUser

class UserRegistrationSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(
        style={'input_type': 'password'},
        write_only=True
    )

    class Meta:
        model = MyUser
        fields = ['email', 'fullname', 'password', 'password2']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError("Passwords do not match")
        return attrs

    def create(self, validated_data):
        password = validated_data.pop("password")
        validated_data.pop("password2")

        user = MyUser.objects.create_user(
            email=validated_data['email'],
            fullname=validated_data['fullname'],
            password=password
        )
        return user

class UserLoginSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(max_length=255)
    password = serializers.CharField(write_only=True)

    class Meta:
        model= MyUser
        fields = ['email', 'password']

class UserProfileSerializer(serializers.ModelSerializer):
   
    class Meta:
        model= MyUser
        fields = ['id', 'email', 'fullname']

class UserChangePasswordSerializer(serializers.Serializer):
    password = serializers.CharField(
        max_length=255, 
        style={'input_type': 'password'}, 
        write_only=True
    )
    password2 = serializers.CharField(
        max_length=255, 
        style={'input_type': 'password2'}, 
        write_only=True
    )
    
    class Meta:
        
        fields = ['password', 'password2']
        
    def validate(self, attrs):
        password = attrs.get('password')
        password2 = attrs.get('password2')
        user = self.context.get('user')
        if password != password2:
            raise serializers.ValidationError("password and confirm password doesn't match")
        user.set_password(password)
        user.save()
        return attrs

