import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods


@csrf_exempt
@require_http_methods(['GET', 'POST'])
def calculate(request):
    if request.method == 'GET':
        data = request.GET
    else:
        try:
            data = json.loads(request.body.decode('utf-8') or '{}')
        except (ValueError, json.JSONDecodeError):
            data = request.POST

    try:
        number1 = int(data.get('number1'))
        number2 = int(data.get('number2'))
    except (TypeError, ValueError):
        return JsonResponse({'error': 'number1 and number2 must be valid numbers'}, status=400)

    operation = data.get('operation')

    if operation in ('add', '+', 'plus'):
        result = number1 + number2
    elif operation in ('subtract', '-', 'minus'):
        result = number1 - number2
    elif operation in ('multiply', '*', 'times'):
        result = number1 * number2
    elif operation in ('divide', '/'):
        if number2 == 0:
            return JsonResponse({'error': 'Division by zero'}, status=400)
        result = number1 / number2
    else:
        return JsonResponse({'error': 'Invalid operation'}, status=400)

    return JsonResponse({
        'number1': number1,
        'number2': number2,
        'operation': operation,
        'result': result,
    })
