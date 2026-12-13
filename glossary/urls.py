from django.urls import path
from . import views

urlpatterns = [
    path("terms/", views.terms_list, name="terms_list"),
    path("topics/add/", views.topics_add, name="topics_add"),
    path("terms/add/", views.terms_add, name="terms_add"),
    path("stats/", views.stats, name="stats"),
]
