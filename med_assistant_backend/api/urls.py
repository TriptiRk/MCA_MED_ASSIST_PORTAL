
from django.urls import path
from django.urls import path
from .views import RegisterView
from .views import PredictDiseaseView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path("predict/", PredictDiseaseView.as_view() , name="predict"),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
