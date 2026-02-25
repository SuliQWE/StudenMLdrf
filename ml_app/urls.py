from .views import (PricePredict)
from django.urls import path, include
from rest_framework import routers

router = routers.SimpleRouter()

urlpatterns = [
    path('', include(router.urls)),
    path('student_predict/', PricePredict.as_view(), name='student_predict'),
]