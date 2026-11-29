from django.shortcuts import render, redirect
from .models import Task
from .forms import TaskForm


def home(request):

    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')

    else:
        form = TaskForm()

    tasks = Task.objects.all()

    pending_count = Task.objects.filter(status='Pending').count()
    completed_count = Task.objects.filter(status='Completed').count()

    context = {
        'tasks': tasks,
        'form': form,
        'pending_count': pending_count,
        'completed_count': completed_count,
    }

    return render(request, 'home.html', context)


def edit_task(request, id):

    task = Task.objects.get(id=id)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect('home')

    else:
        form = TaskForm(instance=task)

    context = {
        'form': form
    }

    return render(request, 'edit.html', context)

def delete_task(request, id):

    task = Task.objects.get(id=id)

    if request.method == 'POST':
        task.delete()
        return redirect('home')

    context = {
        'task': task
    }

    return render(request, 'delete.html', context)  