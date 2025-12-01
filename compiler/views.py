from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import json
from .compiler_service import CodeCompiler

@csrf_exempt
@require_POST
def compile_code(request):
    try:
        data = json.loads(request.body)
        code = data.get('code', '')
        language = data.get('language', 'python')
        input_data = data.get('input', '')
        
        if language == 'python':
            result = CodeCompiler.compile_python(code, input_data)
        elif language == 'java':
            result = CodeCompiler.compile_java(code, input_data)
        elif language == 'cpp':
            result = CodeCompiler.compile_cpp(code, input_data)
        else:
            return JsonResponse({'error': 'Unsupported language'})
        
        return JsonResponse(result)
        
    except Exception as e:
        return JsonResponse({'error': str(e)})