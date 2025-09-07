from rest_framework import serializers
from .models import Car


class CarSerializer(serializers.Serializer):
    name = serializers.CharField()
    brand = serializers.CharField()
    price_per_day =serializers.IntegerField()

    