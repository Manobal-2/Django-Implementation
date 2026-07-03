from django.contrib.auth.models import User
from django.core.cache import cache

from rest_framework import generics, permissions
from rest_framework.response import Response

from .models import Bounty
from .serializers import BountySerializer
from .permissions import IsOwner


class RegisterView(generics.CreateAPIView):

    queryset = User.objects.all()

    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):

        username = request.data.get("username")
        password = request.data.get("password")

        if not username or not password:
            return Response({"error": "username and password required"}, status=400)

        if User.objects.filter(username=username).exists():
            return Response({"error": "username already exists"}, status=400)

        user = User.objects.create_user(
            username=username,
            password=password
        )

        return Response({
            "message": "User created successfully"
        })


class BountyListCreateView(generics.ListCreateAPIView):

    serializer_class = BountySerializer

    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):

        return Bounty.objects.filter(owner=self.request.user)

    def list(self, request, *args, **kwargs):

        key = f"bounty_{request.user.id}"

        cached = cache.get(key)

        if cached:
            return Response(cached)

        data = self.get_serializer(self.get_queryset(), many=True).data

        cache.set(key, data, 60)

        return Response(data)

    def perform_create(self, serializer):

        serializer.save(owner=self.request.user)

        cache.delete(f"bounty_{self.request.user.pk}")


class BountyDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = BountySerializer

    permission_classes = [
        permissions.IsAuthenticated,
        IsOwner
    ]

    def get_queryset(self):
        return Bounty.objects.filter(owner=self.request.user)

    def perform_update(self, serializer):

        bounty = serializer.save()

        cache.delete(f"bounty_{bounty.owner.pk}")

    def perform_destroy(self, instance):

        cache.delete(f"bounty_{instance.owner.pk}")

        instance.delete()