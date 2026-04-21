from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Task

def home(request):
    tasks = Task.objects.all()

    if request.method == "POST":
        title = request.POST.get("title")
        if title:
            Task.objects.create(title=title)

    return render(request, "home.html", {"tasks": tasks})


def mark_done(request, id):
    task = Task.objects.get(id=id)
    task.done = True
    task.save()
    return redirect("/")


def delete_task(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect("/")