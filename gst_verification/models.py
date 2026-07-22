from django.db import models


class Company(models.Model):
    company_id = models.AutoField(primary_key=True)
    company_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    gstin = models.CharField(max_length=15)
    pan = models.CharField(max_length=10)
    financial_year = models.CharField(max_length=9)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "companies"

    def __str__(self):
        return self.company_name


class Customer(models.Model):
    customer_id = models.AutoField(primary_key=True)
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        db_column="company_id",
        related_name="customers",
    )
    customer_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    gstin = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    state = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "customers"

    def __str__(self):
        return self.customer_name


class SalesInvoice(models.Model):
    sales_invoice_id = models.AutoField(primary_key=True)
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        db_column="company_id",
        related_name="sales_invoices",
    )
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        db_column="customer_id",
        related_name="sales_invoices",
    )
    invoice_number = models.CharField(max_length=100)
    invoice_date = models.DateField()
    place_of_supply = models.CharField(max_length=100, blank=True, null=True)
    taxable_amount = models.DecimalField(max_digits=15, decimal_places=2)
    cgst_amount = models.DecimalField(max_digits=15, decimal_places=2)
    sgst_amount = models.DecimalField(max_digits=15, decimal_places=2)
    igst_amount = models.DecimalField(max_digits=15, decimal_places=2)
    total_gst = models.DecimalField(max_digits=15, decimal_places=2)
    invoice_total = models.DecimalField(max_digits=15, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "sales_invoices"

    def __str__(self):
        return self.invoice_number


class SalesInvoiceItem(models.Model):
    sales_item_id = models.AutoField(primary_key=True)
    sales_invoice = models.ForeignKey(
        SalesInvoice,
        on_delete=models.CASCADE,
        db_column="sales_invoice_id",
        related_name="items",
    )
    description = models.CharField(max_length=500)
    hsn_sac = models.CharField(max_length=50, blank=True, null=True)
    quantity = models.DecimalField(max_digits=15, decimal_places=2)
    rate = models.DecimalField(max_digits=15, decimal_places=2)
    taxable_amount = models.DecimalField(max_digits=15, decimal_places=2)
    gst_rate = models.DecimalField(max_digits=5, decimal_places=2)
    cgst_amount = models.DecimalField(max_digits=15, decimal_places=2)
    sgst_amount = models.DecimalField(max_digits=15, decimal_places=2)
    igst_amount = models.DecimalField(max_digits=15, decimal_places=2)
    total_amount = models.DecimalField(max_digits=15, decimal_places=2)

    class Meta:
        db_table = "sales_invoice_items"

    def __str__(self):
        return self.description


class GSTR1Invoice(models.Model):
    gstr1_id = models.AutoField(primary_key=True)
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        db_column="company_id",
        related_name="gstr1_invoices",
    )
    invoice_number = models.CharField(max_length=100)
    invoice_date = models.DateField()
    customer_gstin = models.CharField(max_length=15, blank=True, null=True)
    place_of_supply = models.CharField(max_length=100, blank=True, null=True)
    taxable_amount = models.DecimalField(max_digits=15, decimal_places=2)
    cgst_amount = models.DecimalField(max_digits=15, decimal_places=2)
    sgst_amount = models.DecimalField(max_digits=15, decimal_places=2)
    igst_amount = models.DecimalField(max_digits=15, decimal_places=2)
    total_gst = models.DecimalField(max_digits=15, decimal_places=2)
    invoice_total = models.DecimalField(max_digits=15, decimal_places=2)
    filing_period = models.CharField(max_length=20)

    class Meta:
        db_table = "gstr1_invoices"

    def __str__(self):
        return self.invoice_number


class Supplier(models.Model):
    supplier_id = models.AutoField(primary_key=True)

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        db_column="company_id",
        related_name="suppliers",
    )

    supplier_name = models.CharField(max_length=255)

    gstin = models.CharField(max_length=15)

    pan = models.CharField(max_length=10)

    phone_number = models.CharField(max_length=20, blank=True, null=True)

    address = models.TextField()

    state = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "suppliers"

    def __str__(self):
        return self.supplier_name


class PurchaseInvoice(models.Model):
    purchase_invoice_id = models.AutoField(primary_key=True)

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        db_column="company_id",
        related_name="purchase_invoices",
    )

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.CASCADE,
        db_column="supplier_id",
        related_name="purchase_invoices",
    )

    invoice_number = models.CharField(max_length=100)

    invoice_date = models.DateField()

    place_of_supply = models.CharField(max_length=100)

    taxable_amount = models.DecimalField(max_digits=15, decimal_places=2)

    cgst_amount = models.DecimalField(max_digits=15, decimal_places=2)

    sgst_amount = models.DecimalField(max_digits=15, decimal_places=2)

    igst_amount = models.DecimalField(max_digits=15, decimal_places=2)

    total_gst = models.DecimalField(max_digits=15, decimal_places=2)

    invoice_total = models.DecimalField(max_digits=15, decimal_places=2)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "purchase_invoices"

    def __str__(self):
        return self.invoice_number

class PurchaseInvoiceItem(models.Model):
    purchase_item_id = models.AutoField(primary_key=True)

    purchase_invoice = models.ForeignKey(
        PurchaseInvoice,
        on_delete=models.CASCADE,
        db_column="purchase_invoice_id",
        related_name="items",
    )

    description = models.CharField(max_length=500)

    hsn_sac = models.CharField(max_length=50)

    quantity = models.DecimalField(max_digits=15, decimal_places=2)

    rate = models.DecimalField(max_digits=15, decimal_places=2)

    taxable_amount = models.DecimalField(max_digits=15, decimal_places=2)

    gst_rate = models.DecimalField(max_digits=5, decimal_places=2)

    cgst_amount = models.DecimalField(max_digits=15, decimal_places=2)

    sgst_amount = models.DecimalField(max_digits=15, decimal_places=2)

    igst_amount = models.DecimalField(max_digits=15, decimal_places=2)

    total_amount = models.DecimalField(max_digits=15, decimal_places=2)

    class Meta:
        db_table = "purchase_invoice_items"

    def __str__(self):
        return self.description


class GSTR3B(models.Model):
    gstr3b_id = models.AutoField(primary_key=True)

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        db_column="company_id",
        related_name="gstr3b_returns",
    )

    filing_period = models.CharField(max_length=20)

    outward_taxable = models.DecimalField(max_digits=15, decimal_places=2)

    outward_cgst = models.DecimalField(max_digits=15, decimal_places=2)

    outward_sgst = models.DecimalField(max_digits=15, decimal_places=2)

    outward_igst = models.DecimalField(max_digits=15, decimal_places=2)

    inward_taxable = models.DecimalField(max_digits=15, decimal_places=2)

    input_cgst = models.DecimalField(max_digits=15, decimal_places=2)

    input_sgst = models.DecimalField(max_digits=15, decimal_places=2)

    input_igst = models.DecimalField(max_digits=15, decimal_places=2)

    net_tax_payable = models.DecimalField(max_digits=15, decimal_places=2)
    status = models.CharField(max_length=20, default="Draft")

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "gstr3b"

    def __str__(self):
        return self.filing_period