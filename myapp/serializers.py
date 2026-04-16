from rest_framework import serializers
from .models import Product, Cart, CartItem, Order


# PRODUCT
class ProductSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    name = serializers.CharField(max_length=200)
    description = serializers.CharField()
    price = serializers.IntegerField()
    created_at = serializers.DateTimeField(read_only=True)

    def create(self, validated_data):
        product = Product(**validated_data)
        product.save()
        return product

    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.description = validated_data.get('description', instance.description)
        instance.price = validated_data.get('price', instance.price)
        instance.save()
        return instance


# CART ITEM
class CartItemSerializer(serializers.Serializer):
    product_id = serializers.CharField()
    product_name = serializers.SerializerMethodField()
    product_price = serializers.SerializerMethodField()
    quantity = serializers.IntegerField()

    def get_product_name(self, obj):
        return obj.product.name if obj.product else None

    def get_product_price(self, obj):
        return obj.product.price if obj.product else None


# CART
class CartSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    items = serializers.SerializerMethodField()
    created_at = serializers.DateTimeField(read_only=True)

    def get_items(self, obj):
        cart_items = CartItem.objects(cart=obj)
        return CartItemSerializer(cart_items, many=True).data


# ORDER
class OrderSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    cart_id = serializers.CharField()
    total_amount = serializers.FloatField()
    status = serializers.CharField()