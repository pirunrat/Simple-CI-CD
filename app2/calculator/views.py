from django.http import JsonResponse

OPERATIONS = {"add", "subtract", "multiply", "divide"}


def calculate(request):
    operation = request.GET.get("operation")
    a = request.GET.get("a")
    b = request.GET.get("b")

    if operation not in OPERATIONS:
        return JsonResponse(
            {"error": f"operation must be one of {sorted(OPERATIONS)}"}, status=400
        )

    try:
        a = float(a)
        b = float(b)
    except (TypeError, ValueError):
        return JsonResponse({"error": "a and b must be numbers"}, status=400)

    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        if b == 0:
            return JsonResponse({"error": "Cannot divide by zero"}, status=400)
        result = a / b

    return JsonResponse({"operation": operation, "a": a, "b": b, "result": result})
