from datetime import date
from overdue.models import Task

class OverdueChecker:
    
    @staticmethod
    def check_and_update_overdue_tasks():
        """Mark tasks as OVERDUE if due_date is past and status is not DONE"""
        today = date.today()
        
        # Find tasks that are past due date and not done/overdue
        overdue_tasks = Task.objects.filter(
            due_date__lt=today,
            status__in=['pending', 'in_progress']
        )
        
        # Update their status to 'overdue'
        updated_count = overdue_tasks.update(status='overdue')
        
        return {
            'success': True,
            'message': f'Updated {updated_count} tasks to overdue',
            'updated_count': updated_count
        }
    
    @staticmethod
    def can_update_status(task_id, new_status):
        """Check if task status can be updated"""
        task = Task.objects.get(id=task_id)
        
        # Overdue tasks cannot move back to in_progress
        if task.status == 'overdue' and new_status == 'in_progress':
            return False, 'Overdue tasks cannot be moved to In Progress'
        
        return True, 'Status update allowed'
    
    @staticmethod
    def get_overdue_tasks():
        """Get all overdue tasks"""
        return Task.objects.filter(status='overdue')