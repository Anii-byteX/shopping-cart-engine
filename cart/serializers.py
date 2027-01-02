from rest_framework import serializers
from .models import CartItem, Product

class productSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields =["id", "name", "price", "stock"]

class CartItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    price = serializers.DecimalField(source="product.price", max_digits=10, decimal_places=2, read_only=True)
    subtotal = serializers.SerializerMethodField()
    
    class Meta:
        model = CartItem
        fields = ["id", "product", "product_name", "price", "quantity", "subtotal"]
        
    def get_subtotal(self, item):
        return str(item.product.price * item.quantity)

class AddItemSerializer(serializers.Serializer):
    product = serializers.PrimaryKeyRelatedField(queryset=Product.objects.filter(is_active=True))
    quantity = serializers.IntegerField(min_value=1, default=1)

class UpdateItemSerializer(serializers.ModelSerializer):
    quantity = serializers.IntegerField(min_value=1)
    
    def validate_quantity(self,value):
        product = self.context["item"].product
        if not product.is_active:
            raise serializers.ValidationError("Product is not available")
        if value > product.stock:
            raise serializers.ValidationError(f"Only {product.stock} in stock.")
        return value 
    