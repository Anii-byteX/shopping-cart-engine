from django.shortcuts import get_object_or_404, render
from decimal import Decimal
from rest_framework.response import Response
from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.exceptions import ValidationError

from .models import Cart, CartItem, Product
from .serializers import AddItemSerializer, CartItemSerializer, productSerializer, UpdateItemSerializer

# Create your views here.
def get_cart(user):
    cart, created = Cart.objects.get_or_create(user=user)
    if created:
        print("New cart created for", user.username)
    return cart

def cart_response(cart, status=200):
    items = cart.items.select_related("product").order_by("id")
    total = sum((i.product.price * i.quantity for i in items), Decimal("0.00"))
    data = CartItemSerializer(items, many=True).data
    return Response ({"items": data, "total": str(total)}, status=status)

class ProductList(generics.ListAPIView):
    queryset = Product.objects.filter(is_active=True).order_by("id")
    serializer_class = productSerializer
    permission_classes = [permissions.AllowAny]
    
class CartView(APIView):
    def get(self, request):
        return cart_response(get_cart(request.user))

class AddItem(APIView):
    def post(self, request):
        serializer =AddItemSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        product = serializer.validated_data["product"]
        quantity = serializer.validated_data["quantity"]
        
        cart = get_cart(request.user) 
        item = cart.items.filter(product=product).first()
        if item:
            quantity += item.quantity
        if quantity > product.stock:
            raise ValidationError({"quantity": f"Only {product.stock} in stock."})
        
        CartItem.objects.update_or_create(cart=cart, product=product, defaults={"quantity": quantity})
        cart.save()
        return cart_response(cart, status=201)

class ItemDetail(APIView):
    def get_item(self, request, pk):
        return get_object_or_404(CartItem, pk=pk, cart__user=request.user)
    
    def patch(self, request, pk):
        item = self.get_item(request, pk)
        serializer = UpdateItemSerializer(
            data = request.data,
            context={"item": item}
        )
        serializer.is_valid(raise_exception=True)
        item.quantity = serializer.validated_data["quantity"]
        item.save()
        item.cart.save()
        return cart_response(item.cart)
    
    def delete(self, request, pk):
        item = self.get_item(request, pk)
        cart = item.cart
        item.delete()
        cart.save()
        return cart_response(cart)