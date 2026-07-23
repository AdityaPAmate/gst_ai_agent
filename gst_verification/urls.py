from django.urls import path

from .views import (
    sales_validation_agent_api,
)


urlpatterns = [
    path(
        "agent/sales-validation/",
        sales_validation_agent_api,
        name="sales-validation-agent",
    ),
]