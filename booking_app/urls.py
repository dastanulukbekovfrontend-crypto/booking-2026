from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import (
    UserProfileDetailAPIView, UserProfileListAPIView,
    CityListAPIView, CityDetailAPIView,
    HotelListAPIView, HotelDetailAPIView, HotelViewSet,
    RoomListAPIView, RoomDetailAPIView,
    BookingListAPIView, BookingDetailAPIView,
    ReviewCreateAPIView, ReviewEditAPIView,
    CountryListAPIView, CountryDetailAPIView,
    RegisterView, LoginView, LogoutView,
)

# Router орнотуу
router = SimpleRouter()
router.register(r'hotel_create', HotelViewSet, basename='hotel-create')

urlpatterns = [
    # Router аркылуу келген жолдор (hotel_create)
    path('', include(router.urls)),

    # Өлкөлөр (Countries)
    path('country/', CountryListAPIView.as_view(), name='country_list'),
    path('country/<int:pk>/', CountryDetailAPIView.as_view(), name='country_detail'), # 'users' дегенди 'country' деп оңдодум

    # Шаарлар (Cities)
    path('cities/', CityListAPIView.as_view(), name='city_list'),
    path('cities/<int:pk>/', CityDetailAPIView.as_view(), name='city_detail'),

    # Мейманканалар (Hotels)
    path('hotels/', HotelListAPIView.as_view(), name='hotel_list'),
    path('hotels/<int:pk>/', HotelDetailAPIView.as_view(), name='hotel_detail'),

    # Бөлмөлөр (Rooms)
    path('rooms/', RoomListAPIView.as_view(), name='room_list'),
    path('rooms/<int:pk>/', RoomDetailAPIView.as_view(), name='room_detail'),

    # Брондоо (Bookings)
    path('bookings/', BookingListAPIView.as_view(), name='booking_list'),
    path('bookings/<int:pk>/', BookingDetailAPIView.as_view(), name='booking_detail'),

    # Колдонуучулар (Users)
    path('users/', UserProfileListAPIView.as_view(), name='users_list'),
    path('users/<int:pk>/', UserProfileDetailAPIView.as_view(), name='users_detail'),

    # Сын-пикирлер (Reviews)
    path('reviews/', ReviewCreateAPIView.as_view(), name='create_review'),
    path('reviews/<int:pk>/', ReviewEditAPIView.as_view(), name='edit_review'),

    # Аутентификация (Auth)
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('accounts/', include('allauth.urls')), # Бул социалдык тармактар аркылуу кирүү үчүн
]