# from rest_framework.routers import DefaultRouter
from .views import ProductCreateListView,ProductRetrieveUpdateView, CustomerCreateListView,\
    InvoiceCreateView, SalesSummaryReportView
from django.urls import path


# router = DefaultRouter()
# router.register(r'products', ProductViewSet)
# router.register(r'customers', CustomerViewSet)

# urlpatterns = router.urls

urlpatterns = [
    path('products/',ProductCreateListView.as_view(),name = 'product_create_and_list'),
    path('products/<int:pk>/',ProductRetrieveUpdateView.as_view(),name = 'product_update_and_retreive'),
    path('customer/',CustomerCreateListView.as_view(), name ='customer_create_and_list'),
    path('invoices/', InvoiceCreateView.as_view(), name = 'invoice_create'),
    path('reports/sales-summary/', SalesSummaryReportView.as_view(), name = 'report'),

]