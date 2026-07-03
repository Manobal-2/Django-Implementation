from django.urls import path

from .views import RegisterView
from .views import BountyListCreateView
from .views import BountyDetailView

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [

    path(
        "auth/register/",
        RegisterView.as_view()
    ),

    path(
        "auth/login/",
        TokenObtainPairView.as_view()
    ),

    path(
        "auth/refresh/",
        TokenRefreshView.as_view()
    ),

    path(
        "bounties/",
        BountyListCreateView.as_view()
    ),

    path(
        "bounties/<int:pk>/",
        BountyDetailView.as_view()
    ),

]