from rest_framework import serializers
from .models import Product, Customer, Invoice, InvoiceItem
from django.db import transaction


class ProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = '__all__'
        read_only_fields = ['sku']

    
class CustomerSerializer(serializers.ModelSerializer):

    class Meta:
        model = Customer
        fields = '__all__'

    def validate_phone(self, value):
        if not value.isdigit():
            raise serializers.ValidationError("Phone number must contain only digits.")
        if len(value) < 10:
            raise serializers.ValidationError("Phone number must be at least 10 digits.")
        return value


class InvoiceItemSerializer(serializers.ModelSerializer):

    product_name = serializers.CharField(source = 'product.name', read_only = True)
    class Meta:
        model = InvoiceItem
        fields = ['product', 'product_name', 'quantity', 'price','subtotal']
        read_only_fields = ['price', 'subtotal']


class InvoiceSerializer(serializers.ModelSerializer):

    items = InvoiceItemSerializer(many=True)
    customer_name = serializers.CharField(source = 'customer.name', read_only = True)


    class Meta:
        model = Invoice
        fields = ['id', 'invoice_number', 'customer', 'customer_name', 'total_amount', 'items']
        read_only_fields = ['invoice_number', 'total_amount']

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        
        if not items_data:
            raise serializers.ValidationError("Invoice must contain at least one item.")

        with transaction.atomic():

            invoice = Invoice.objects.create(**validated_data)

            total_amount = 0

            for item_data in items_data:
                product = item_data['product']
                quantity = item_data['quantity']
                price = product.price

                if product.stock_quantity < quantity:
                    raise serializers.ValidationError(
                        f"Cannot create an invoice. Insufficient stock for product {product.name}."
                    )

                product.stock_quantity -= quantity
                product.save()

                subtotal = price * quantity

                item = InvoiceItem.objects.create(
                    invoice=invoice,
                    product=product,
                    quantity=quantity,
                    price=price,
                    subtotal = subtotal
                )

                total_amount += subtotal

            invoice.total_amount = total_amount
            invoice.save()

        return invoice
