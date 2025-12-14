from django.http import JsonResponse
from .models import Dht11


def Dlist(request):
    """
    GET /api/
    Retourne l'historique (liste) pour les graphes
    """
    qs = Dht11.objects.order_by("dt")
    data = [
        {
            "temp": obj.temp,
            "humidity": obj.humidity,
            "dt": obj.dt.isoformat() if obj.dt else None,
        }
        for obj in qs
    ]
    return JsonResponse(data, safe=False)


def latest(request):
    """
    GET /latest/
    Retourne la dernière mesure pour le dashboard
    """
    last = Dht11.objects.order_by("-dt").first()

    if last is None:
        return JsonResponse({"temp": None, "humidity": None, "dt": None})

    return JsonResponse({
        "temp": last.temp,
        "humidity": last.humidity,
        "dt": last.dt.isoformat() if last.dt else None,
    })
