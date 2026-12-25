from rest_framework import serializers
from .models import (UserProfile,Country,City,Hotel,HotelImage,Service,Room,RoomImage,Review,Booking)

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['frist_name', 'user_image', 'country']

class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']

class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id','city_name','city_image']

class CityNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']

class HotelListSerializer(serializers.ModelSerializer):
    city = CityNameSerializer(read_only=True)
    country = CountrySerializer(read_only=True)
    class Meta:
        model = Hotel
        fields = ['hotel_name','hotel_star','city','country']

class HotelImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelImage
        fields = '__all__'
class CountryNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name'] # models.py файлындагы талаанын атына караңыз


class ServiceNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['service_name'] # models.py файлындагы талаанын атына караңыз


class RoomListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['hotel_room', 'room_type', 'price', 'room_status', 'max_guest']


class CityDetailSerializer(serializers.ModelSerializer):
    hotel_city = HotelListSerializer(many=True)
    class Meta:
        model = City
        fields = ['city_name','hotel_city']

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = '__all__'



class RoomDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['hotel_room', 'room_type', 'price', 'room_status', 'max_guest']

class RoomImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomImage
        fields = '__all__'

class ReviewListSerializer(serializers.ModelSerializer):
    user = UserProfileNameSerializer
    class Meta:
        model = Review
        fields = ['id', 'user', 'text',]

class ReviewDetailSerializer(serializers.ModelSerializer):
    user = UserProfileNameSerializer
    created_date = serializers.DateTimeField(format='%d-%m-%y')

    class Meta:
        model = Review
        fields = ['user', 'text','rating', 'created_date']

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'


class HotelDetailSerializer(serializers.ModelSerializer):
    city = CityNameSerializer()
    country = CountryNameSerializer()
    service = ServiceNameSerializer(many=True)
    photo_hotel = HotelImageSerializer(read_only=True, many=True)
    room_hotel = RoomListSerializer(read_only=True, many=True)
    review_hotel = ReviewListSerializer(many=True, read_only=True)
    class Meta:
        model = Hotel
        fields = ['hotel_name','photo_hotel', 'hotel_star','city','country','street','postal_index',
                  'hotel_map','service','description','owner', 'room_hotel', 'review_hotel']