from django.db import models

class Dht11(models.Model):
    temp = models.FloatField(null=True)
    humidity = models.FloatField(null=True)
    dt = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return f"{self.dt} | T={self.temp} | H={self.humidity}"
