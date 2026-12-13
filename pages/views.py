# Create your views here.

# from django.shortcuts import render
# from django.http import HttpResponse

# def home_view(request):
#     return HttpResponse("<h1>Hello, World! ~ /home/david/my-projects/wsl-container-demo/hello-django/pages/views.py</h1>")

from django.shortcuts import render, redirect, get_object_or_404
from .models import Note

def note_list(request):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")
        if title and content:
            Note.objects.create(title=title, content=content)
        return redirect("note_list")

    notes = Note.objects.all().order_by("-created_at")
    return render(request, "pages/note_list.html", {"notes": notes})

def note_edit(request, pk):
    note = get_object_or_404(Note, pk=pk)
    if request.method == "POST":
        note.title = request.POST.get("title")
        note.content = request.POST.get("content")
        note.save()
        return redirect("note_list")
    return render(request, "pages/note_edit.html", {"note": note})

def note_delete(request, pk):
    note = get_object_or_404(Note, pk=pk)
    if request.method == "POST":
        note.delete()
    return redirect("note_list")
