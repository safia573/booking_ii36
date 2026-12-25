from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import UserProfile, Country, City, Service, Hotel, HotelImage, Room, RoomImage, Review, Booking

class CityInline(admin.TabularInline):
    model = City
    extra = 1

class HotelImageInline(admin.TabularInline):
    model = HotelImage
    extra = 1

class RoomImageInline(admin.TabularInline):
    model = RoomImage
    extra = 1

@admin.register(Country)
class CountryAdmin(TranslationAdmin):
    inlines = [CityInline]

@admin.register(Hotel)
class HotelAdmin(TranslationAdmin):
    inlines = [HotelImageInline]

@admin.register(Room)
class RoomAdmin(TranslationAdmin):
    inlines = [RoomImageInline]

@admin.register(City, Service)
class GeneralAdmin(TranslationAdmin):
    pass
admin.site.register(UserProfile)
admin.site.register(Review)
admin.site.register(Booking)