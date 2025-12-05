from django.shortcuts import render, redirect,get_object_or_404
from django.http import HttpResponse
from .models import Task

def home(request):
    tasks = Task.objects.filter(is_completed=False)
    completed_tasks = Task.objects.filter(is_completed=True)
    print(completed_tasks)
    return render(request, 'home.html', {'tasks': tasks, 'completed_tasks': completed_tasks})

def addTask(request):
    if request.method == 'POST':
        task_name = request.POST.get('task')
        Task.objects.create(task=task_name)
        return redirect('home')
    return redirect('home')

def mark_as_done(request,pk):
    task=get_object_or_404(Task,pk=pk)
    task.is_completed=True
    task.save()
    return redirect('home')
def mark_as_undone(request,pk):
    task=get_object_or_404(Task,pk=pk)
    task.is_completed=False
    task.save()
    return redirect('home')
def edit_task(request, pk):
    get_task=get_object_or_404(Task,pk=pk)
    if request.method=='POST':
        new_task=request.POST['task']
        get_task.task=new_task
        get_task.save()
        return redirect('home')
        
    else:
        context={
            'get_task':get_task,
        }
        return render(request,'edit_task.html',context)
def delete_task(request,pk):
    task=get_object_or_404(Task,pk=pk)
    task.delete()
    return redirect('home')



