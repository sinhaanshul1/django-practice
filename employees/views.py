import json
from django.http import JsonResponse

from employees.models import Employee

# Create your views here.
def getEmployees(request):
    employees = [
        {'name': employee.name, 'email': employee.email, 'age': employee.age, 'salary': employee.salary, 'department': employee.department} for employee in Employee.objects.all()
    ]
    
    return JsonResponse(employees, safe=False)
def getEmployeeById(request, id):
    try:
        employee = Employee.objects.get(id=id)
        employee_data = {
            'name': employee.name,
            'email': employee.email,
            'age': employee.age,
            'salary': employee.salary,
            'department': employee.department,
        }
        return JsonResponse(employee_data)
    except Employee.DoesNotExist:
        return JsonResponse({'error': 'Employee not found'}, status=404)

def employees(request):
    if request.method == 'GET':
        return getEmployees(request)
    elif request.method == 'POST':
        data = json.loads(request.body)
        employee = Employee.objects.create(
            name=data['name'],
            email=data['email'],
            age=data['age'],
            salary=data['salary'],
            department=data['department']
        )
        return JsonResponse({'message': 'Employee created successfully', 'id': employee.id})
    else:
        return JsonResponse({'error': 'Invalid request method'}, status=405)