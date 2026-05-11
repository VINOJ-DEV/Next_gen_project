from rest_framework import serializers
from .models import User, Component, Order, StockRequest


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role']


class ComponentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Component
        fields = '__all__'


class OrderSerializer(serializers.ModelSerializer):
    seller_name = serializers.CharField(source='seller.username', read_only=True)
    component_name = serializers.CharField(source='component.name', read_only=True)

    class Meta:
        model = Order
        fields = '__all__'


class StockRequestSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.username', read_only=True)
    component_name = serializers.CharField(source='component.name', read_only=True)

    class Meta:
        model = StockRequest
        fields = '__all__'
