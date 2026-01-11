from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions
from rest_framework_simplejwt.views import TokenRefreshView

# Swagger үчүн негизги жөндөө
schema_view = get_schema_view(
    openapi.Info(
        title="Booking API",
        default_version='v1',
        description="Booking project documentation",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

# i18n_patterns тилдерди (ru, en) колдоо үчүн керек
urlpatterns = i18n_patterns(
    path('admin/', admin.site.urls),
    path('', include('booking_app.urls')),
    path('docs/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
)

# Медиа жана статикалык файлдарды DEBUG режиминде иштетүү
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)