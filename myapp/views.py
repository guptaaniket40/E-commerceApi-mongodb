from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import *
from .serializers import *


# PRODUCT CRUD
class ProductAPI(APIView):

    def get(self, request):
        products = Product.objects()   
        return Response(ProductSerializer(products, many=True).data)

    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


class ProductDetail(APIView):

    def get_object(self, pk):
        try:
            return Product.objects.get(id=pk)
        except:
            return None

    def get(self, request, pk):
        product = self.get_object(pk)
        if not product:
            return Response({"error": "Product not found"}, status=404)

        return Response(ProductSerializer(product).data)

    def put(self, request, pk):
        product = self.get_object(pk)
        if not product:
            return Response({"error": "Product not found"}, status=404)

        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def delete(self, request, pk):
        product = self.get_object(pk)
        if not product:
            return Response({"error": "Product not found"}, status=404)

        product.delete()
        return Response({"message": "Deleted"}, status=204)


# CREATE CART
class CreateCart(APIView):
    def post(self, request):
        cart = Cart()
        cart.save()

        return Response({
            "message": "Cart created",
            "cart_id": str(cart.id)
        }, status=201)


# ADD TO CART
class AddToCart(APIView):
    def post(self, request):
        try:
            cart = Cart.objects.get(id=request.data['cart_id'])
            product = Product.objects.get(id=request.data['product_id'])
        except:
            return Response({"error": "Cart or Product not found"}, status=404)

        item = CartItem.objects(cart=cart, product=product).first()

        if item:
            item.quantity += request.data.get('quantity', 1)
            item.save()
        else:
            item = CartItem(
                cart=cart,
                product=product,
                quantity=request.data.get('quantity', 1)
            )
            item.save()

        return Response({"message": "Added to cart"}, status=201)


# VIEW CART
class ViewCart(APIView):
    def get(self, request, cart_id):
        try:
            cart = Cart.objects.get(id=cart_id)
            items = CartItem.objects(cart=cart)

            data = []
            for item in items:
                data.append({
                    "item_id": str(item.id), 
                    "product_id": str(item.product.id),
                    "product_name": item.product.name,
                    "product_price": item.product.price,
                    "quantity": item.quantity
                })

            return Response({
                "cart_id": str(cart.id),
                "items": data
            })

        except Cart.DoesNotExist:
            return Response({"error": "Cart not found"}, status=404)


# REMOVE FROM CART
class RemoveFromCart(APIView):
    def delete(self, request, item_id):
        try:
            item = CartItem.objects.get(id=item_id)

            if item.quantity > 1:
                item.quantity -= 1
                item.save()
                return Response({"message": "Quantity decreased"}, status=200)

            item.delete()
            return Response({"message": "Item removed"}, status=200)

        except CartItem.DoesNotExist:
            return Response({"error": "Item not found"}, status=404)


# CHECKOUT
class Checkout(APIView):
    def post(self, request):
        try:
            cart = Cart.objects.get(id=request.data['cart_id'])
        except:
            return Response({"error": "Cart not found"}, status=404)

        items = CartItem.objects(cart=cart)

        total = 0
        for item in items:
            total += item.product.price * item.quantity

        order = Order(
            cart=cart,
            total_amount=total
        )
        order.save()

        payment = Payment(order=order)
        payment.save()

        return Response({
            "order_id": str(order.id),
            "total": total,
            "payment": "success"
        })
