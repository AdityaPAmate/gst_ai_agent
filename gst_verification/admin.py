from django.contrib import admin

from .models import (
    Company,
    Customer,
    SalesInvoice,
    SalesInvoiceItem,
    GSTR1Invoice,
    Supplier,
    PurchaseInvoice,
    PurchaseInvoiceItem,
    GSTR3B,
)


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = (
        "company_id",
        "company_name",
        "phone_number",
        "gstin",
        "pan",
        "financial_year",
        "created_at",
    )


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = (
        "customer_id",
        "company",
        "customer_name",
        "phone_number",
        "gstin",
        "address",
        "state",
        "created_at",
    )


@admin.register(SalesInvoice)
class SalesInvoiceAdmin(admin.ModelAdmin):
    list_display = (
        "sales_invoice_id",
        "company",
        "customer",
        "invoice_number",
        "invoice_date",
        "place_of_supply",
        "taxable_amount",
        "cgst_amount",
        "sgst_amount",
        "igst_amount",
        "total_gst",
        "invoice_total",
        "created_at",
    )


@admin.register(SalesInvoiceItem)
class SalesInvoiceItemAdmin(admin.ModelAdmin):
    list_display = (
        "sales_item_id",
        "sales_invoice",
        "description",
        "hsn_sac",
        "quantity",
        "rate",
        "taxable_amount",
        "gst_rate",
        "cgst_amount",
        "sgst_amount",
        "igst_amount",
        "total_amount",
    )


@admin.register(GSTR1Invoice)
class GSTR1InvoiceAdmin(admin.ModelAdmin):
    list_display = (
        "gstr1_id",
        "company",
        "invoice_number",
        "invoice_date",
        "customer_gstin",
        "place_of_supply",
        "taxable_amount",
        "cgst_amount",
        "sgst_amount",
        "igst_amount",
        "total_gst",
        "invoice_total",
        "filing_period",
    )


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = (
        "supplier_id",
        "company",
        "supplier_name",
        "gstin",
        "pan",
        "phone_number",
        "address",
        "state",
        "created_at",
    )


@admin.register(PurchaseInvoice)
class PurchaseInvoiceAdmin(admin.ModelAdmin):
    list_display = (
        "purchase_invoice_id",
        "company",
        "supplier",
        "invoice_number",
        "invoice_date",
        "place_of_supply",
        "taxable_amount",
        "cgst_amount",
        "sgst_amount",
        "igst_amount",
        "total_gst",
        "invoice_total",
        "created_at",
    )


@admin.register(PurchaseInvoiceItem)
class PurchaseInvoiceItemAdmin(admin.ModelAdmin):
    list_display = (
        "purchase_item_id",
        "purchase_invoice",
        "description",
        "hsn_sac",
        "quantity",
        "rate",
        "taxable_amount",
        "gst_rate",
        "cgst_amount",
        "sgst_amount",
        "igst_amount",
        "total_amount",
    )


@admin.register(GSTR3B)
class GSTR3BAdmin(admin.ModelAdmin):
    list_display = (
        "gstr3b_id",
        "company",
        "filing_period",
        "outward_taxable",
        "outward_cgst",
        "outward_sgst",
        "outward_igst",
        "inward_taxable",
        "input_cgst",
        "input_sgst",
        "input_igst",
        "net_tax_payable",
        "status",
        "created_at",
    )