from rest_framework import serializers
from .models import Bounty


class BountySerializer(serializers.ModelSerializer):

    owner = serializers.ReadOnlyField(source="owner.username")

    class Meta:
        model = Bounty
        fields = [
            "id",
            "target_name",
            "reward",
            "status",
            "owner",
            "created_at",
        ]