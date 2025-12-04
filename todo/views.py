from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Task

def home(request):
    tasks = Task.objects.filter(is_completed=False)
    completed_tasks = Task.objects.filter(is_completed=True)
    return render(request, 'home.html', {'tasks': tasks, 'completed_tasks': completed_tasks})

def addTask(request):
    if request.method == 'POST':
        task_name = request.POST.get('task')
        Task.objects.create(task=task_name)
        return redirect('home')
    return redirect('home')
