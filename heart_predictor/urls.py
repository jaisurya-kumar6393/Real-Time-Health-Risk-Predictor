from django.contrib import admin
from django.urls import path, include  # ✅ include imported

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('predictor.urls')),  # ✅ include predictor's urls
]
