# In Django, `urlpatterns` defines the URLs (routes) that users can visit in your web application and connects each URL to a corresponding **view function**.

Your code defines three routes:

```python
from django.urls import path
from . import views

urlpatterns = [
    path("", views.note_list, name="note_list"),
    path("edit/<int:pk>/", views.note_edit, name="note_edit"),
    path("delete/<int:pk>/", views.note_delete, name="note_delete"),
]
```

## **1. Understand each URL pattern**

Assuming your Django application is named `pages` and is included under `/`:

| URL          | View function | Purpose               |
| ------------ | ------------- | --------------------- |
| `/`          | `note_list`   | Display all pages     |
| `/edit/1/`   | `note_edit`   | Edit note with ID 1   |
| `/delete/1/` | `note_delete` | Delete note with ID 1 |

### **What does&#x20;**`<int:pk>`**&#x20;mean?**

- `int` means Django expects an integer.
- `pk` means Primary Key.
- Django captures the integer from the URL and passes it to your view function.

For example:

```url
/edit/5/
```

Django calls `note_edit` function from `views.py`:

```python
views.note_edit(request, pk=5)
```

## **2. Connect your application URLs to the main project**

In your main project's `urls.py`, include your application URLs.

For example:

**Project:&#x20;**`myproject/urls.py`

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("", include("pages.urls")),
    path("admin/", admin.site.urls),
]
```

Your application should have this structure:

```cmd
hello-django/
│
├── myproject/
│   ├── settings.py
│   └── urls.py
│
├── pages/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
└── manage.py
```

## **3. Create the corresponding view functions**

In `pages/views.py`:

```python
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
```

Here are the important database operations:

| Code                  | Purpose                                 |
| --------------------- | --------------------------------------- |
| `get_object_or_404()` | Retrieve a record using its primary key |
| `note.save()`         | Update the existing database record     |
| `note.delete()`       | Delete the database record              |

Notice that the delete operation only happens on a POST request, which is safer than deleting records through a simple GET link.

## **4. Use URL patterns in your HTML templates**

One of the most useful Django features is that you don't need to manually type URLs. You can reference the URL names defined in `urlpatterns`.

**Display notes and action links (**`note_list.html`**):**

```html
{% for note in notes %}
<div style="border: 1px solid #ccc; padding: 0.75rem; margin-bottom: 0.75rem;">
  <strong>{{ note.title }}</strong>
  <p>{{ note.content }}</p>
  <a href="{% url 'note_edit' note.id %}">Edit</a>
  <form
    method="post"
    action="{% url 'note_delete' note.id %}"
    style="display:inline; margin-left: 1rem;"
  >
    {% csrf_token %}
    <button type="submit">Delete</button>
  </form>
</div>
{% empty %}
<p>No notes yet.</p>
{% endfor %}
```

**Edit note (**`note_edit.html`**):**

```html
<form method="post">
  {% csrf_token %}
  <input
    type="text"
    name="title"
    value="{{ note.title }}"
    required
    style="width: 100%; margin-bottom: 0.5rem;"
  />
  <br />
  <textarea name="content" required style="width: 100%; height: 80px;">
    {{ note.content }}
  </textarea>
  <br />
  <button type="submit">Update</button>
  <a href="{% url 'note_list' %}">Cancel</a>
</form>
```

## **5. Understand how everything connects**

![Screenshot of How everthing connects](..\how-everything-connects.png)

**The important concept to remember:**

- `urls.py` determines WHERE a request goes.
- `views.py` determines WHAT happens.
- `models.py` defines HOW your application interacts with database records.
- HTML templates determine WHAT the user sees.

This is the basic request-response flow in Django.

You can next explore how Django's URL names (`name="note_edit"`) and the `{% url %}` template tag work together to avoid hardcoding URLs throughout your application.
