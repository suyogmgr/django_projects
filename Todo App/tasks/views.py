from django.shortcuts import get_object_or_404, redirect, render

from tasks.forms import TaskForm
from tasks.models import Task
from django.contrib import messages
# Create your views here.
def task_list(request):

    tasks = Task.objects.all()

    return render(request, "index.html", {"tasks": tasks})


def create_task(request):

    if request.method == "POST":
        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, f'Task was created sucessfully.')
            return redirect("task_list")
    else:
        form = TaskForm()

    return render(request, 'create_task.html', { "form": form,
                                                "title": "Create Task",
                                                 "button": "Create"})

def update_task(request, id):
    task = get_object_or_404(Task, id=id)

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect("task_list")
    else:
        form = TaskForm(instance=task)


    return render(request, 'create_task.html', {"form": form,
                                                "title": "Update Task",
                                                "button": "Update"})
 
def delete_task(request, id):
    task = get_object_or_404(Task, id=id)

    if request.method == "POST":
        task.delete() 
        messages.success(request, f'"{task.description}" was deleted sucessfully.')
        print("Message queued")
        return redirect("task_list")

    return render(request, 'delete_task.html', {"task": task})