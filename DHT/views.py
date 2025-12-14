from django.shortcuts import render

def dashboard(request):
    return render(request, "dashboard.html")

def graph_temp(request):
    return render(request, "graph_temp.html")

def graph_hum(request):
    return render(request, "graph_hum.html")
