from django.urls import path

from glossary import views


urlpatterns = [
    path("terms/", views.term_list, name="term_list"),
    path("topics/add/", views.add_topic, name="add_topic"),
    path("terms/add/", views.add_term, name="add_term"),
    path("stats/", views.stats, name="stats"),
]
