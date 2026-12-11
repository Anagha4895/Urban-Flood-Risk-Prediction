from django.db import models


class Prediction(models.Model):
    latitude = models.FloatField()
    longitude = models.FloatField()
    rainfall = models.FloatField()
    temperature = models.FloatField()
    humidity = models.FloatField()
    river_discharge = models.FloatField()
    water_level = models.FloatField()
    elevation = models.FloatField()
    population_density = models.FloatField()

    infrastructure = models.IntegerField()
    historical_floods = models.IntegerField()
    land_cover = models.IntegerField()
    soil_type = models.IntegerField()

    prediction_result = models.IntegerField(
        choices=[
            (0, 'No Flood'),
            (1, 'Flood Occurred')
        ],
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prediction {self.id}"