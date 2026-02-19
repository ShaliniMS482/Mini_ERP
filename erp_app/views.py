from .models import Product, Customer, Invoice, InvoiceItem
from .serializers import ProductSerializer, CustomerSerializer, InvoiceSerializer
from rest_framework.permissions import AllowAny
from rest_framework import generics
from django.db.models import Sum, Count
from rest_framework.views import APIView
from rest_framework.response import Response

# Create your views here.

class ProductCreateListView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]

class ProductRetrieveUpdateView(generics.RetrieveUpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    
class CustomerCreateListView(generics.ListCreateAPIView):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = [AllowAny]

class InvoiceCreateView(generics.CreateAPIView):
    queryset = Invoice.objects.all()
    serializer_class = InvoiceSerializer
    permission_classes = [AllowAny]


class SalesSummaryReportView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):

        total_sales = Invoice.objects.aggregate(
            total=Sum('total_amount')
        )['total'] or 0

        total_invoices = Invoice.objects.count()

        top_product_data = (
            InvoiceItem.objects
            .values('product__name')
            .annotate(total_sold=Sum('quantity'))
            .order_by('-total_sold')
            .first()
        )

        if top_product_data:
            top_product = top_product_data['product__name']
        else:
            top_product = "There is no top selling product because no invoice created"

        return Response({
            "total_sales_amount": total_sales,
            "total_invoices": total_invoices,
            "top_selling_product": top_product
        })

