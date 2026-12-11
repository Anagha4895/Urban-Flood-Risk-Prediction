
from django.contrib import admin
from .models import Prediction


@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'latitude',
        'longitude',
        'rainfall',
        'temperature',
        'humidity',
        'land_cover_name',
        'soil_type_name',
        'infrastructure_name',
        'historical_floods_name',
        'prediction_result',
        'created_at',
    )

    list_filter = (
        'prediction_result',
        'created_at',
    )

    ordering = ('-created_at',)

    @admin.display(description='Land Cover')
    def land_cover_name(self, obj):
        choices = {
            0: 'Agricultural',
            1: 'Desert',
            2: 'Forest',
            3: 'Urban',
            4: 'Water Body',
        }
        return choices.get(obj.land_cover, 'Unknown')

    @admin.display(description='Soil Type')
    def soil_type_name(self, obj):
        choices = {
            0: 'Clay',
            1: 'Loam',
            2: 'Peat',
            3: 'Sandy',
            4: 'Silt',
        }
        return choices.get(obj.soil_type, 'Unknown')

    @admin.display(description='Infrastructure')
    def infrastructure_name(self, obj):
        return 'Yes' if obj.infrastructure == 1 else 'No'

    @admin.display(description='Historical Floods')
    def historical_floods_name(self, obj):
        return 'Yes' if obj.historical_floods == 1 else 'No'
