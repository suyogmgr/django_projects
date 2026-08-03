from django.urls import path

from tasks.views import create_task, delete_task, task_list, update_task


urlpatterns = [
    path('', task_list, name="task_list"),
    path('create/', create_task, name="create_task"),
    path('update/<int:id>/', update_task, name="update_task"),
    path('delete/<int:id>/', delete_task, name="delete_task")
]
