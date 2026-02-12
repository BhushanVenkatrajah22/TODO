from django.shortcuts import render, redirect
from .models import Task

# Show all tasks
def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'list.html', {'tasks': tasks})

# Add new task
def add_task(request):
    if request.method == "POST":
        title = request.POST['title']
        Task.objects.create(title=title)
        return redirect('task_list')
    return redirect('task_list')

# Mark task as completed
def complete_task(request, id):
    task = Task.objects.get(id=id)
    task.completed = True
    task.save()
    return redirect('task_list')

# Delete task
def delete_task(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('task_list')
