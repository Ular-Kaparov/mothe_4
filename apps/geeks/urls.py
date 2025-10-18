from apps.geeks.views import loh
from django.urls import path

urlpatterns = [
    path('', loh, name='geeks'),
]