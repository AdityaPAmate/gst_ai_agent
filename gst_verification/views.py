import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .services.agent.sales_validation_agent import (
    ask_sales_validation_agent,
)


@csrf_exempt
def sales_validation_agent_api(request):
    if request.method != "POST":
        return JsonResponse(
            {
                "status": "ERROR",
                "error": "Only POST method is allowed.",
            },
            status=405,
        )

    try:
        data = json.loads(request.body)

        question = data.get("question", "").strip()

        if not question:
            return JsonResponse(
                {
                    "status": "ERROR",
                    "error": "Question is required.",
                },
                status=400,
            )

        answer = ask_sales_validation_agent(question)

        return JsonResponse(
            {
                "status": "SUCCESS",
                "question": question,
                "answer": answer,
            },
            status=200,
        )

    except json.JSONDecodeError:
        return JsonResponse(
            {
                "status": "ERROR",
                "error": "Invalid JSON request body.",
            },
            status=400,
        )

    except Exception as e:
        return JsonResponse(
            {
                "status": "ERROR",
                "error": str(e),
            },
            status=500,
        )