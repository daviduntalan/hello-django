# from django.urls import path
# from .views import home_view

# urlpatterns = [
#     path('', home_view, name='home'),
# ]

from django.urls import path
from . import views

urlpatterns = [
    path("", views.note_list, name="note_list"),
    path("edit/<int:pk>/", views.note_edit, name="note_edit"),
    path("delete/<int:pk>/", views.note_delete, name="note_delete"),
]
