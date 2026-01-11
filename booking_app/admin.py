from django.contrib import admin
from .models import (
    UserProfile, Country, City, Service, Hotel,
    HotelImg, Room, RoomImg, Review, Booking
)
from modeltranslation.admin import TranslationAdmin


class TranslationMedia:
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


class HotelImageInline(admin.TabularInline):
    model = HotelImg
    extra = 1

class RoomImageInline(admin.TabularInline):
    model = RoomImg
    extra = 1

class ReviewInline(admin.TabularInline):
    model = Review
    extra = 1

class BookingInline(admin.TabularInline):
    model = Booking
    extra = 1



@admin.register(Country)
class CountryAdmin(TranslationAdmin, TranslationMedia):
    list_display = ('country_name',)

@admin.register(City)
class CityAdmin(TranslationAdmin, TranslationMedia):
    list_display = ('city_name',)

@admin.register(Service)
class ServiceAdmin(TranslationAdmin, TranslationMedia):
    list_display = ('service_name',)

@admin.register(Hotel)
class HotelAdmin(TranslationAdmin, TranslationMedia):
    inlines = [HotelImageInline, ReviewInline]
    list_display = ('hotel_name', 'country', 'city', 'hotel_stars')

@admin.register(Room)
class RoomAdmin(TranslationAdmin, TranslationMedia):
    inlines = [RoomImageInline]
    list_display = ('hotel', 'room_number', 'Room_type', 'room_status', 'price')

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    inlines = [BookingInline, ReviewInline]
    list_display = ('username', 'user_role', 'country')

