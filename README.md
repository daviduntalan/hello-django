# Hello, World! in Django

To display "Hello, World!" in Django, you need to set up a project, create a view that returns an HTTP response, and map it to a URL. You can ignore or read the following hyperlinks: \
[1] (https://docs.djangoproject.com/en/6.1/intro/tutorial01/), \
[2] (https://learndjango.com/tutorials/django-hello-world) \
The steps below use the standard, modular approach recommended in the Official Django Tutorial.

## 0. Pre-requisite

1. GitHub CLI
2. Python/Django

#### Step 1: Generate an SSH key in WSL

```bash
ssh-keygen -t ed25519 -C "your@email.com"
```

#### Step 2: Copy your public key

```bash
cat ~/.ssh/id_ed25519.pub
```

Copy the entire ouput starting with ssh-ed25519...

#### Step 3: Add key to GitHub

#### Step 4: Switch your remote URL from HTTPS to SSH and push

```bash
git remote set-url origin git@github.com:daviduntalan/hello-django.git
git push -u origin main
```

## 1. Set Up the Environment and Project

Open your terminal and run the following commands to create a workspace, install Django, and generate your project: \
[1] (https://learndjango.com/tutorials/django-hello-world), \
[2] (https://www.youtube.com/watch?v=76ke335qaIQ)

```bash
# Create and navigate to a new project folder
mkdir hello-django
cd hello-django

# Create and activate a virtual environment
python -m venv venv
# On Windows use: venv\Scripts\activate
source venv/bin/activate

# Install Django and start a new project
pip install django
django-admin startproject myproject .
```

(`Note`: The trailing . creates the project in your current directory instead of making an extra nested folder.) \
[1] (https://learndjango.com/tutorials/django-hello-world)

## 2. Create an App

Django projects are divided into smaller modules called "apps". Create a new app called `pages`: \
[1] (https://www.youtube.com/watch?v=h7rvyDK70FA), \
[2] (https://www.w3schools.com/django/django_create_app.php), \
[3] (https://dev.to/codeitmichael/printing-hello-world-python-django-web-framework-2g89), \
[4] (https://docs.djangoproject.com/en/6.1/intro/tutorial01/)

```bash
python manage.py startapp pages
```

Open `myproject/settings.py` and register your new app inside the `INSTALLED_APPS` list, like the following: \
[1] (https://www.youtube.com/watch?v=s9_ffqanbps), \
[2] (https://www.youtube.com/watch?v=h7rvyDK70FA)

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'pages',  # Add your new app here
]
```

## 3. Create the View

Views handle the logic and determine what content gets sent back to the browser. Open `pages/views.py` and replace its contents with the following: \
[1] (https://www.w3schools.com/django/django_create_app.php), \
[2] (https://learndjango.com/tutorials/django-hello-world), \
[3] (https://docs.djangoproject.com/en/6.1/intro/tutorial01/), \
[4] (https://teclado.com/full-stack-web-development-with-django-5/writing-the-hello-world-app/)

```python
from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home_view(request):
    return HttpResponse("Hello, World!")
```

## 4. Configure the URLs

You need to connect your view to a web address. First, create a new file named `urls.py` inside your `pages` folder (`pages/`) and add this code: \
[1] (https://teclado.com/full-stack-web-development-with-django-5/writing-the-hello-world-app/), \
[2] (https://docs.djangoproject.com/en/6.1/intro/tutorial01/)

```python
from django.urls import path
from .views import home_view

urlpatterns = [
    path('', home_view, name='home'),
]
```

Next, tell the main project about your app's URLs. Open `myproject/urls.py` and update it to include pages.urls: \
[1] (https://www.youtube.com/watch?v=8K52HRoA4Sc), \
[2] (https://teclado.com/full-stack-web-development-with-django-5/writing-the-hello-world-app/)

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # these functions list with arguments will route
    # users that comes in via 127.0.0.1:8000/
    path('', include('pages.urls')), # -- this route to --> pages/urls.py
    path('admin/', admin.site.urls),
]
```

## 5. Run the Server

Start the local development server from your terminal: \
[1] (https://www.youtube.com/watch?v=s9_ffqanbps), \
[2] (https://www.youtube.com/watch?v=76ke335qaIQ)

```bash
python manage.py runserver
```

Open your web browser and go to http://127.0.0.1:8000. You should see "Hello, World!" displayed on the screen.

## Tapos na po!

&copy; 2026 by `David, Jr.`

![Screenshot of Workflow](ss-flow.png)

## Getting started with WSL container

This step-by-step guide will help you get started building and running Linux containers on Windows using `wslc.exe`, the container CLI that ships built in with WSL.

`wslc.exe` provides a familiar CLI for building, shipping, and running containerized apps.

## Overview of WSL container

A container is a tool used to create, deploy, and run applications. Containers enable developers to package an app with all of the parts it needs (libraries, frameworks, dependencies, etc) and ship it all out as one package. Using a container ensures that the app will run the same regardless of any customized settings or previously installed libraries on the computer running it that could differ from the machine that was used to write and test the app's code. This permits developers to focus on writing code without worrying about the system that code will be run on.

https://learn.microsoft.com/en-us/windows/wsl/tutorials/wsl-containers

![Docker workflow](docker-file-img-container.png)
https://www.hostinger.com/tutorials/docker-tutorial

## A complete, end-to-end walkthrough to configure Django app for PostgreSQL

Since your local project files (Containerfile, manage.py, myproject, pages) are still in C:\temp\WSL-Containers\hello-django, here is the complete, end-to-end walkthrough to configure your Django app for PostgreSQL, build your image, wire up both containers, and run CRUD operations.

### Step 1: Verify Your Local Project Files

Open `C:\temp\WSL-Containers\hello-django` and ensure these four files are set up:

#### 1. `requirements.txt` (adds the PostgreSQL driver):

```text
asgiref==3.13.0
Django==6.1.3
sqlparse==0.6.1
psycopg[binary]
```

#### 2. `Containerfile` (uses `python:3-slim` to keep the image ~150 MB instead of 1.2 GB):

```dockerfile
FROM python:3-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

#### 3. `myproject/settings.py` (make sure `'pages'` is in `INSTALLED_APPS`, and set `DATABASES` to connect to the `db` container):

```python
import os

INSTALLED_APPS = [
"django.contrib.admin",
"django.contrib.auth",
"django.contrib.contenttypes",
"django.contrib.sessions",
"django.contrib.messages",
"django.contrib.staticfiles",
"pages",
]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.environ.get("POSTGRES_DB", "hellodjango"),
        "USER": os.environ.get("POSTGRES_USER", "django_user"),
        "PASSWORD": os.environ.get("POSTGRES_PASSWORD", "secretpass"),
        "HOST": "db",
        "PORT": "5432",
    }
}
```

#### 4. `pages/models.py` (defines a simple `Note` table for CRUD):

```python
    from django.db import models

    class Note(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

        def __str__(self):
            return self.title
```

#### Check Images and Containers

```cmd
(venv) C:\temp\WSL-Containers\hello-django>wslc images
REPOSITORY   TAG       IMAGE ID       CREATED   SIZE

(venv) C:\temp\WSL-Containers\hello-django>wslc container list
CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES

(venv) C:\temp\WSL-Containers\hello-django>
```

## Step 2: Create Network, Volume, and Build the Image

Open Command Prompt in `C:\temp\WSL-Containers\hello-django` and run:

```cmd
1. Create the shared network and persistent volume (skip if they still exist)
   wslc network list
   wslc volume list
   wslc network create django-net
   wslc volume create pgdata

2. Build your Django image -- this will build upon on `Containerfile`
   wslc build -t hello-django-db .

3. Verify the image built
   wslc images
```

```cmd
C:\temp\WSL-Containers\hello-django>type Containerfile
FROM python:3-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

C:\temp\WSL-Containers\hello-django>wslc build -t hello-django .
[1/5] FROM docker.io/library/python:3-slim@sha256:b70a7fb3e60ceaf202ec9643be7d05cfddd334840ec58c54cda64242d743e41d
  | resolve docker.io/library/python:3-slim@sha256:b70a7fb3e60ceaf202ec9643be7d05cfddd334840ec58c54cda64242d743e41d
  | extracting sha256:63a24e37032aedd9924bf90bbefbd589dace5fa3f01e6e244c185b0ffdc32842
  | extracting sha256:15bd0a17d3ab52a2810dd4398d72a42de3f23b8cd7199d13ab5edb7e0ccecc93
  | extracting sha256:0d036bf243e766ba763c84276a2021bcc56fcf12d02aba19e6b26fe6213923a5
[2/5] WORKDIR /app
[3/5] COPY requirements.txt .
[4/5] RUN pip install --no-cache-dir -r requirements.txt
[5/5] COPY . .
exporting to image
  | exporting layers
  | writing image sha256:e33e578f189871d837e3b27ef574f6a949b2bfb952026bba66dcb4750e71ea3b
  | naming to docker.io/library/hello-django
```

NOTE: When we run `wslc build -t hello-django-db .` -- the Container file it reads and transform to Container images goes to this location: `%LOCALAPPDATA%\wslc\sessions`. You may verify it and check the images and container that runs using the following command:

### Other WSL command that's usefull (self-explanatory naman yung iba)

```cmd
wslc stop container_id -- kung gusto mong itigil ang running container
wslc container prune -- kung gusto mong linisin lahat ng stopped containers
wslc rmi image_id -- kung gusto mong iremove ang image
wslc network remove network_id
wslc volume remove volume_name
```

## Step 3: Launch Both Containers & Run Migrations

Start PostgreSQL first, then your Django container on the same django-net network:

:: 1. Start PostgreSQL (this automatically pulls postgres:17)

```cmd
wslc run -d --name db --network django-net -e POSTGRES_DB=hellodjango -e POSTGRES_USER=django_user -e POSTGRES_PASSWORD=secretpass -v pgdata:/var/lib/postgresql/data postgres:17
```

output...

```cmd
Unable to find image 'postgres:17' locally
17: Pulling from library/postgres
40748add9f4f: Already exists
c5d30bae042e: Pull complete
09a41098055b: Pull complete
cab0e189e71d: Pull complete
5560a5ec5caf: Pull complete
2149995cda83: Pull complete
7bc04a78df3b: Pull complete
9c65968cf2ec: Pull complete
bc01b986a545: Pull complete
56af9fffdfa1: Pull complete
41741ad8f18b: Pull complete
6c01c7b031f6: Pull complete
a7589d02dec6: Pull complete
Digest: sha256:97fb53376be3e4fb1a8a61421daa69dcc3bf2fa39bda3259f5245f9a455af1a9
Status: Downloaded newer image for postgres:17
49c0ba5c02fb19ce9323e6df040e434776b8a48d3a9a860d15f8cb65e20b8336

(venv) C:\temp\WSL-Containers\hello-django>wslc images
REPOSITORY        TAG       IMAGE ID       CREATED         SIZE
hello-django-db   latest    1f7f56033a76   9 minutes ago   236MB
postgres          17        27aa017e1766   2 weeks ago     471MB
```

next command to execute...

:: 2. Start your Django app container

```cmd
wslc run -d --name django --network django-net -p 8000:8000 hello-django-db
```

:: 3. Create and apply migrations into PostgreSQL

```cmd
wslc exec django python manage.py makemigrations
wslc exec django python manage.py migrate
```

(Verify both are up with wslc container list—you should see both db and django running.)

### Create super user inside your django container

```cmd
C:\temp\WSL-Containers\hello-django>wslc exec -it django python manage.py createsuperuser
Username (leave blank to use 'root'): admin
Email address: admin@gmail.com
Password: admin
Password (again): admin
The password is too similar to the username.
This password is too short. It must contain at least 8 characters.
This password is too common.
Bypass password validation and create user anyway? [y/N]: y
Superuser created successfully.
```

## Step 4: Test CRUD Operations

Open the Django shell inside your running django container:

```cmd
wslc exec -it django python manage.py shell
```

Run Create, Read, Update, and Delete against PostgreSQL:

```python
from pages.models import Note

# CREATE

note = Note.objects.create(title="Hello Postgres", content="First entry")

# READ

print(Note.objects.all())

# UPDATE

note.content = "Updated entry"
note.save()

# DELETE

note.delete()
exit()
```

Would you like to add HTML pages/forms to perform CRUD from your browser (http://127.0.0.1:8000), or set up Django Admin (/admin) next?

You can set up both in just a few minutes—Django Admin gives you an instant database dashboard with almost zero code, while custom HTML views and templates give you a public-facing CRUD interface at http://127.0.0.1:8000.

## Part 1: Enable Django Admin (`/admin`)

Register your `Note` model in `pages/admin.py`:

```python
from django.contrib import admin
from .models import Note

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "created_at")
```

(Once you rebuild/restart in Part 3, you'll run `createsuperuser` to log in at `http://127.0.0.1:8000/admin`.)

## Part 2: Add Custom Browser CRUD Pages (`http://127.0.0.1:8000`)

### 1. Create Views (`pages/views.py`)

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

### 2. Wire Up URLs

Create `pages/urls.py`:

```python
from django.urls import path
from . import views

urlpatterns = [
    path("", views.note_list, name="note_list"),
    path("edit/<int:pk>/", views.note_edit, name="note_edit"),
    path("delete/<int:pk>/", views.note_delete, name="note_delete"),
]
```

Include pages.urls in myproject/urls.py:

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("pages.urls")),
]
```

### 3. Create HTML Templates

Create the folder `pages\templates\pages\` and add these two files: \
• `pages/templates/pages/note_list.html` (Create, Read, and Delete):

```html
<!DOCTYPE html>
<html>
  <head>
    <title>Postgres Notes</title>
  </head>
  <body style="font-family: sans-serif; max-width: 600px; margin: 2rem auto;">
    <h1>Create a Note</h1>
    <form method="post">
      {% csrf_token %}
      <input
        type="text"
        name="title"
        placeholder="Title"
        required
        style="width: 100%; margin-bottom: 0.5rem;"
      /><br />
      <textarea
        name="content"
        placeholder="Write something..."
        required
        style="width: 100%; height: 80px;"
      ></textarea
      ><br />
      <button type="submit">Save to Postgres</button>
    </form>

    <hr />
    <h2>Saved Notes</h2>
    {% for note in notes %}
    <div
      style="border: 1px solid #ccc; padding: 0.75rem; margin-bottom: 0.75rem;"
    >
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
  </body>
</html>
```

• pages/templates/pages/note_edit.html (Update):

```html
<!DOCTYPE html>
<html>
  <head>
    <title>Edit Note</title>
  </head>
  <body style="font-family: sans-serif; max-width: 600px; margin: 2rem auto;">
    <h1>Edit Note</h1>
    <form method="post">
      {% csrf_token %}
      <input
        type="text"
        name="title"
        value="{{ note.title }}"
        required
        style="width: 100%; margin-bottom: 0.5rem;"
      /><br />
      <textarea name="content" required style="width: 100%; height: 80px;">
{{ note.content }}</textarea
      ><br />
      <button type="submit">Update</button>
      <a href="{% url 'note_list' %}">Cancel</a>
    </form>
  </body>
</html>
```

## Part 3: Rebuild, Restart & Create Admin User

Run these commands in C:\temp\WSL-Containers\hello-django:

```cmd
:: 1. Rebuild image with the new views, templates, and admin config
wslc build -t hello-django-db .

:: 2. Recreate the django container
wslc container stop django
wslc container rm django
wslc run -d --name django --network django-net -p 8000:8000 hello-django-db

:: 3. Create an admin login account
wslc exec -it django python manage.py createsuperuser
```

Now open your browser to: \
• `http://127.0.0.1:8000/` to create, view, edit, and delete notes. \
• `http://127.0.0.1:8000/admin/` to log in and see those exact same notes inside Django's admin panel.
