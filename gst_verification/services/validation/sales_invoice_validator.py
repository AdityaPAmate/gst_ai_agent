"""
Sales Invoice Consistency Validation

This module validates whether the totals stored in each SalesInvoice
are consistent with the aggregated values of its related
SalesInvoiceItem records.

Validation performed for each SalesInvoice:

1. Sum of item taxable_amount == SalesInvoice.taxable_amount
2. Sum of item cgst_amount == SalesInvoice.cgst_amount
3. Sum of item sgst_amount == SalesInvoice.sgst_amount
4. Sum of item igst_amount == SalesInvoice.igst_amount
5. Sum of item total_amount == SalesInvoice.invoice_total

This validation is read-only.
It does not modify or update database records.
"""

from decimal import Decimal

from django.db.models import Sum

from gst_verification.models import SalesInvoice


def validate_sales_invoice_totals_against_items():
    """
    Validate all SalesInvoice records against the aggregated
    values of their related SalesInvoiceItem records.

    Returns:
        dict: Validation summary containing:
            - status
            - total_invoices_checked
            - matched_invoices
            - mismatched_invoices
            - results
    """

    # --------------------------------------------------
    # STEP 1: Get all SalesInvoice records
    # --------------------------------------------------
    sales_invoices = SalesInvoice.objects.all().order_by("sales_invoice_id")

    results = []

    total_invoices_checked = 0
    matched_invoices = 0
    mismatched_invoices = 0

    # --------------------------------------------------
    # STEP 2: Process each SalesInvoice
    # --------------------------------------------------
    for sales_invoice in sales_invoices:

        total_invoices_checked += 1

        # --------------------------------------------------
        # STEP 3: Aggregate all related SalesInvoiceItem data
        # --------------------------------------------------
        item_totals = sales_invoice.items.aggregate(
            taxable_amount=Sum("taxable_amount"),
            cgst_amount=Sum("cgst_amount"),
            sgst_amount=Sum("sgst_amount"),
            igst_amount=Sum("igst_amount"),
            total_amount=Sum("total_amount"),
        )

        # --------------------------------------------------
        # STEP 4: Handle invoice with no items
        # --------------------------------------------------
        if all(value is None for value in item_totals.values()):
            mismatched_invoices += 1

            results.append(
                {
                    "sales_invoice_id": sales_invoice.sales_invoice_id,
                    "invoice_number": sales_invoice.invoice_number,
                    "status": "MISMATCH",
                    "mismatches": [],
                    "error": "No SalesInvoiceItem records found for this invoice.",
                }
            )

            continue

        # --------------------------------------------------
        # STEP 5: Convert NULL aggregation results to Decimal("0.00")
        # --------------------------------------------------
        calculated_taxable_amount = (
            item_totals["taxable_amount"] or Decimal("0.00")
        )

        calculated_cgst_amount = (
            item_totals["cgst_amount"] or Decimal("0.00")
        )

        calculated_sgst_amount = (
            item_totals["sgst_amount"] or Decimal("0.00")
        )

        calculated_igst_amount = (
            item_totals["igst_amount"] or Decimal("0.00")
        )

        calculated_invoice_total = (
            item_totals["total_amount"] or Decimal("0.00")
        )

        # --------------------------------------------------
        # STEP 6: Store all mismatches
        # --------------------------------------------------
        mismatches = []

        # ----------------------------------------------
        # Check taxable_amount
        # ----------------------------------------------
        if sales_invoice.taxable_amount != calculated_taxable_amount:
            mismatches.append(
                {
                    "field": "taxable_amount",
                    "sales_invoice": f"{sales_invoice.taxable_amount:.2f}",
                    "calculated_from_items": f"{calculated_taxable_amount:.2f}",
                }
            )

        # ----------------------------------------------
        # Check CGST
        # ----------------------------------------------
        if sales_invoice.cgst_amount != calculated_cgst_amount:
            mismatches.append(
                {
                    "field": "cgst_amount",
                    "sales_invoice": f"{sales_invoice.cgst_amount:.2f}",
                    "calculated_from_items": f"{calculated_cgst_amount:.2f}",
                }
            )

        # ----------------------------------------------
        # Check SGST
        # ----------------------------------------------
        if sales_invoice.sgst_amount != calculated_sgst_amount:
            mismatches.append(
                {
                    "field": "sgst_amount",
                    "sales_invoice": f"{sales_invoice.sgst_amount:.2f}",
                    "calculated_from_items": f"{calculated_sgst_amount:.2f}",
                }
            )

        # ----------------------------------------------
        # Check IGST
        # ----------------------------------------------
        if sales_invoice.igst_amount != calculated_igst_amount:
            mismatches.append(
                {
                    "field": "igst_amount",
                    "sales_invoice": f"{sales_invoice.igst_amount:.2f}",
                    "calculated_from_items": f"{calculated_igst_amount:.2f}",
                }
            )

        # ----------------------------------------------
        # Check invoice_total
        # ----------------------------------------------
        if sales_invoice.invoice_total != calculated_invoice_total:
            mismatches.append(
                {
                    "field": "invoice_total",
                    "sales_invoice": f"{sales_invoice.invoice_total:.2f}",
                    "calculated_from_items": f"{calculated_invoice_total:.2f}",
                }
            )

        # --------------------------------------------------
        # STEP 7: Determine invoice validation status
        # --------------------------------------------------
        if len(mismatches) == 0:
            invoice_status = "MATCH"
            matched_invoices += 1
        else:
            invoice_status = "MISMATCH"
            mismatched_invoices += 1

        # --------------------------------------------------
        # STEP 8: Add result for current invoice
        # --------------------------------------------------
        results.append(
            {
                "sales_invoice_id": sales_invoice.sales_invoice_id,
                "invoice_number": sales_invoice.invoice_number,
                "status": invoice_status,
                "mismatches": mismatches,
            }
        )

    # --------------------------------------------------
    # STEP 9: Determine overall validation status
    # --------------------------------------------------
    if mismatched_invoices == 0:
        overall_status = "MATCH"
    else:
        overall_status = "MISMATCH"

    # --------------------------------------------------
    # STEP 10: Return complete validation result
    # --------------------------------------------------
    return {
        "status": overall_status,
        "total_invoices_checked": total_invoices_checked,
        "matched_invoices": matched_invoices,
        "mismatched_invoices": mismatched_invoices,
        "results": results,
    }