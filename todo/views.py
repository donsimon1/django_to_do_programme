from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from todo.forms import TaskForm
from todo.models import Task

# Create your views here.


def index(request):
    form = TaskForm()
    tasks = Task.objects.filter(is_completed=False).order_by('-updated_at')
    completed_tasks = Task.objects.filter(
        is_completed=True).order_by('-updated_at')
    context = {
        'form': form,
        'tasks': tasks,
        'completed_tasks': completed_tasks
    }
    return render(request, 'todo/index.html', context)


def add_task(request):
    if request.method == "POST":
        tasks = TaskForm(request.POST)
        if tasks.is_valid():
            tasks.save()
            messages.success(request, "Task added successfully.")
            return redirect('todo_index')
    return render(request, 'todo/add_task.html', {'tasks': tasks})


def mark_as_done(request, pk):
    if request.method == "GET":
        task = get_object_or_404(Task, pk=pk)
        # the first pk is from the model, the second pk is from the url
        task.is_completed = True
        task.save()
        messages.success(request, "Task marked as completed.")
        return redirect('todo_index')
    return render(request, 'todo/index.html')

def mark_as_undone(request, pk):
    if request.method == "GET":
        task = get_object_or_404(Task, pk=pk)
        # the first pk is from the model, the second pk is from the url
        task.is_completed = False
        task.save()
        messages.success(request, "Task marked as not completed.")
        return redirect('todo_index')
    return render(request, 'todo/index.html')

def delete_task(request, pk):
    if request.method == "GET":
        task = get_object_or_404(Task, pk=pk)
        task.delete()
        messages.success(request, "Task deleted successfully.")
        return redirect('todo_index')
    return render(request, 'todo/index.html')

def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, "Task updated successfully.")
            return redirect('todo_index')
    else:
        form = TaskForm(instance=task)
    return render(request, 'todo/edit_task.html', {'form': form, 'task': task})  
