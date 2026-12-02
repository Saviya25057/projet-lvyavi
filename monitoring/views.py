from django.shortcuts import render

# Create your views here.

import logging

from django.http import JsonResponse

logger = logging.getLogger(__name__)


def test_error(request):
    try:
        result = 10 / 0

    except ZeroDivisionError:
        logger.exception("Test error: Division by zero")

        return JsonResponse(
            {
                "status": "error",
                "message": "An error was detected and logged."
            },
            status=500
        )

