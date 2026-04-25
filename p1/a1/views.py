from django.shortcuts import render,redirect,get_object_or_404
from .models import *
def create_task(req):
    if req.method == 'POST':
        title = req.POST.get('title')
        t = task(task=title)
        t.save()
        return redirect('/')
    else:
        tasks = task.objects.all()
        return render(req, 'index.html', {'tasks': tasks})
def delete_task(req,id):
    t = task.objects.get(id=id)
    t.delete()
    return redirect('/')
def toggle_task(req, id):
    t = task.objects.get(id=id)
    t.completed = not t.completed
    t.save()
    return redirect('/')

