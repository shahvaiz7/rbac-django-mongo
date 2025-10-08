from django.db import models

class ClimateRecord(models.Model):
    location = models.CharField(max_length=100)
    date = models.DateField()
    temperature = models.FloatField()
    rainfall = models.FloatField()
    co2_level = models.FloatField()

    def __str__(self):
        return f"{self.location} - {self.date}"
