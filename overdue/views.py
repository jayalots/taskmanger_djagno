from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .services.overdue_checker import OverdueChecker
from .models import Task
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
@api_view(['POST'])
def check_overdue_tasks(request):
    """Endpoint to manually trigger overdue check"""
    result = OverdueChecker.check_and_update_overdue_tasks()
    return Response(result, status=status.HTTP_200_OK)


@csrf_exempt
@api_view(['GET'])
def get_overdue_tasks(request):
    """Get all overdue tasks"""
    tasks = OverdueChecker.get_overdue_tasks()
    data = [
        {
            'id': task.id,
            'title': task.title,
            'status': task.status,
            'due_date': task.due_date,
        }
        for task in tasks
    ]
    return Response({
        'success': True,
        'data': data
    })


@csrf_exempt
@api_view(['POST'])
def can_update_status(request):
    """Check if task status can be updated"""
    task_id = request.data.get('task_id')
    new_status = request.data.get('new_status')
    
    allowed, message = OverdueChecker.can_update_status(task_id, new_status)
    
    return Response({
        'success': allowed,
        'message': message,
        'can_update': allowed
    })