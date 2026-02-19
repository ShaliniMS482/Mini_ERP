from django.contrib import admin
from erp_app.models import Product,Customer,Invoice,InvoiceItem
# Register your models here.

admin.site.register(Product)
admin.site.register(Customer)
admin.site.register(Invoice)
admin.site.register(InvoiceItem)