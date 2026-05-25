from django.shortcuts import render, redirect

from .forms import TaskForm
from .models import TaskStorage

storage = TaskStorage()


def task_list(request):
    tasks = storage.get_all()
    form = TaskForm()
    return render(request, 'tasks/task_list.html', {'tasks': tasks, 'form': form})


def task_add(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            storage.add(**form.cleaned_data)
    return redirect('task_list')


def task_delete(request, task_id):
    storage.delete(task_id)
    return redirect('task_list')
