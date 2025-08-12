from rest_framework import serializers
from .models import *


from django.contrib.auth import authenticate
from rest_framework import serializers
from .models import User

class AppLoginSerializer(serializers.Serializer):
    email = serializers.EmailField(max_length=255)
    password = serializers.CharField(
        label="Password",
        style={'input_type': 'password'},
        trim_whitespace=False,
        write_only=True
    )

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')

        if email and password:
            user = authenticate(request=self.context.get('request'), email=email, password=password)

            if not user:
                msg = 'Unable to log in with provided credentials.'
                raise serializers.ValidationError(msg, code='authorization')
        else:
            msg = 'Must include "email" and "password".'
            raise serializers.ValidationError(msg, code='authorization')

        data['user'] = user
        return data

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        # Corrected from '_all_' to '__all__'
        fields = '__all__' 
        extra_kwargs = {
            'password': {'write_only': True, 'required': False},
        }


class CoursesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Courses
        fields ='__all__'


class UniversitySerializer(serializers.ModelSerializer):
    class Meta:
        model = University
        fields ='__all__'


class UniversityCoursesSerializer(serializers.ModelSerializer):

    courseid= CoursesSerializer()
    University_id=UniversitySerializer()

    class Meta:
        model = UniversityCourses
        fields = '__all__'

class UniversityCoursesPostSerializer(serializers.ModelSerializer):

    class Meta:
        model = UniversityCourses
        fields = '__all__'


class CollegeSerializer(serializers.ModelSerializer):
    University_id =UniversitySerializer()
    class Meta:
        model = College
        fields = '__all__'


class CollegePostSerializer(serializers.ModelSerializer):
    class Meta:
        model = College
        fields = '__all__'


class ContactSerializer(serializers.ModelSerializer):

    College_name = CollegeSerializer()
    courses_name = CoursesSerializer()
    
    class Meta:
        model = Contact
        fields = '__all__'
        

class ContactPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = '__all__'
        