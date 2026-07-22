from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        (
            "gst_verification",
            "0002_gstr3b_purchaseinvoice_purchaseinvoiceitem_supplier_and_more",
        ),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[],
            state_operations=[
                migrations.RenameField(
                    model_name="salesinvoiceitem",
                    old_name="unit_price",
                    new_name="rate",
                ),
                migrations.RenameField(
                    model_name="purchaseinvoiceitem",
                    old_name="unit_price",
                    new_name="rate",
                ),
            ],
        ),

        migrations.SeparateDatabaseAndState(
            database_operations=[],
            state_operations=[
                migrations.AddField(
                    model_name="company",
                    name="phone_number",
                    field=models.CharField(
                        max_length=20,
                        blank=True,
                        null=True,
                    ),
                ),
                migrations.AddField(
                    model_name="customer",
                    name="phone_number",
                    field=models.CharField(
                        max_length=20,
                        blank=True,
                        null=True,
                    ),
                ),
            ],
        ),

        migrations.AddField(
            model_name="gstr3b",
            name="status",
            field=models.CharField(
                default="Draft",
                max_length=20,
            ),
        ),

        migrations.AlterField(
            model_name="supplier",
            name="phone_number",
            field=models.CharField(
                max_length=20,
            ),
        ),
    ]