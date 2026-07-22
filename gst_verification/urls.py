from django.urls import path

from .views import validate_sales_invoice_totals_api


urlpatterns = [
    path(
        "validation/sales-invoices/",
        validate_sales_invoice_totals_api,
        name="validate-sales-invoice-totals",
    ),
]