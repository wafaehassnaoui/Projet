from django.urls import path
from . import api, views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("api/", api.Dlist, name="api_list"),
    path("latest/", api.latest, name="latest"),

    path("graph/temp/", views.graph_temp, name="graph_temp"),
    path("graph/hum/", views.graph_hum, name="graph_hum"),
]
