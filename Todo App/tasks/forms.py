from django import forms
from .models import Task

class TaskForm(forms.ModelForm):

    class Meta:
        model = Task
        fields = ["title", "description", "is_completed"]

    def clean_title(self):
        title = self.cleaned_data.get("title")

        if len(title.strip()) < 3:
            raise forms.ValidationError("Title muse be at lease 3 characters long.")
        return title