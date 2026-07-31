from django.shortcuts import redirect, render

from tasks.forms import TaskForm
from tasks.models import Task

# Create your views here.
def task_list(request):

    tasks = Task.objects.all()

    return render(request, "index.html", {"tasks": tasks})


def create_task(request):

    if request.method == "POST":
        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("task_list")
    else:
        form = TaskForm()

    return render(request, 'create_task.html', { "form": form })

