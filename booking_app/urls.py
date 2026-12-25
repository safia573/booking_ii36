from django.urls import path,include
from rest_framework import routers
from .views import (UserProfileViewSet, CountryViewSet, CityListView, CityDetailView, HotelListView,
                    RoomListAPIView, RoomDetailAPIView, ReviewListAPIView, ReviewDetailAPIView, BookingViewSet,
                    HotelDetailView)

router = routers.DefaultRouter()

router.register(r'user', UserProfileViewSet)
router.register(r'country', CountryViewSet)
router.register(r'booking', BookingViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('cities/', CityListView.as_view(), name='cities_list'),
    path('hotels/<int:pk>/', HotelDetailView.as_view(), name='hotel_detail'),
    path('hotels/', HotelListView.as_view(), name='hotels_list'),
    path('hotels/<int:pk>/', CityDetailView.as_view(), name='hotels_detail'),
    path('room/',RoomListAPIView.as_view(), name='room_list'),
    path('room/<int:pk>/', RoomDetailAPIView.as_view(), name='room_detail'),
    path('review/',ReviewListAPIView.as_view(), name='review_list'),
    path('review/<int:pk>/', ReviewDetailAPIView.as_view(), name='review_detail'),

]