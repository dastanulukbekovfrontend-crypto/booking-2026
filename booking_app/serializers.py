from rest_framework import serializers
from .models import *
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name',
                  'user_role', 'country')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user



class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = [ 'first_name', 'last_name', 'user_role', 'user_images' ]

class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'first_name', 'last_name', 'user_role', ]

class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']

class CountryProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_img','country_name']

class UserProfileReviewSerializer(serializers.ModelSerializer):
    country = CountryProfileSerializer()
    class Meta:
        model = UserProfile
        fields = ['username', 'first_name', 'country']

class HotelImgSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelImg
        fields = ['hotel_img']


class RoomImgSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomImg
        fields = ['room_image']

class CityNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name', ]


class HotelListSerializer(serializers.ModelSerializer):
    city = CityNameSerializer()
    hotel_images = HotelImgSerializer(many=True, read_only=True)
    avg_rating = serializers.ReadOnlyField(source='get_avg_rating')

    class Meta:
        model = Hotel
        fields = ['id', 'hotel_name', 'hotel_images', 'city', 'hotel_stars', 'avg_rating', ]

class HotelCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = '__all__'

class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name', 'city_photo']


class CityDetailSerializer(serializers.ModelSerializer):
    city_hotel = HotelListSerializer(many=True, read_only=True)

    class Meta:
        model = City
        fields = ['id', 'city_name', 'city_photo', 'city_hotel']


class ServiceListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['service_name',]

class RoomListSerializer(serializers.ModelSerializer):
    room_images = RoomImgSerializer(many=True, read_only=True)

    class Meta:
        model = Room
        fields = ['id', 'room_number', 'price', 'Room_type', 'room_status', 'room_images']

class RoomDetailSerializer(serializers.ModelSerializer):
    room_photos = RoomImgSerializer(many=True, read_only=True)

    class Meta:
        model = Room
        fields = ['room_number', 'price', 'Room_type', 'room_status', 'room_images']

class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

class ReviewSerializer(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format='%d-%m-%Y %H:%M')
    user = UserProfileReviewSerializer()

    class Meta:
        model = Review
        fields = ['user', 'rating', 'comment', 'created_date']


class HotelDetailSerializer(serializers.ModelSerializer):
    hotel_images = HotelImgSerializer(many=True, read_only=True)
    hotel_rooms = RoomListSerializer(many=True, read_only=True)
    avg_rating = serializers.ReadOnlyField(source='get_avg_rating')
    count_people = serializers.ReadOnlyField(source='get_count_people')
    city = CityNameSerializer()
    hotel_reviews = ReviewSerializer(many=True, read_only=True)



    class Meta:
        model = Hotel
        fields = [
            'hotel_name', 'country', 'city', 'street', 'postel_code',
            'hotel_stars', 'description', 'service', 'hotel_images',
            'hotel_rooms', 'avg_rating', 'count_people', 'hotel_reviews',
        ]





class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'