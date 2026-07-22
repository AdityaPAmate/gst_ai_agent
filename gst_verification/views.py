from django.http import JsonResponse

from .services.validation.sales_invoice_validator import (
    validate_sales_invoice_totals_against_items,
)


def validate_sales_invoice_totals_api(request):
    """
    API endpoint for validating SalesInvoice totals
    against aggregated SalesInvoiceItem totals.
    """

    if request.method != "GET":
        return JsonResponse(
            {
                "status": "ERROR",
                "error": "Only GET method is allowed.",
            },
            status=405,
        )

    try:
        result = validate_sales_invoice_totals_against_items()

        return JsonResponse(
            result,
            status=200,
        )

    except Exception as e:
        return JsonResponse(
            {
                "status": "ERROR",
                "error": str(e),
            },
            status=500,
        )