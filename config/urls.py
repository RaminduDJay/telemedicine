from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include([
        path('auth/', include('apps.users.urls.auth')),
        path('users/', include('apps.users.urls.users')),
        path('doctors/', include('apps.users.urls.doctors')),
        path('appointments/', include('apps.appointments.urls')),
        path('medical-records/', include('apps.medical_records.urls')),
        path('messages/', include('apps.messaging.urls')),
        path('payments/', include('apps.payments.urls')),
    ])),
    
    # API Documentation
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema')),
]
