
import pickle
import numpy as np

from pathlib import Path
from django.conf import settings
from django.shortcuts import render, redirect

from .models import Prediction


# Load trained Random Forest model
MODEL_PATH = Path(settings.BASE_DIR) / 'flood_model.pkl'

with open(MODEL_PATH, 'rb') as file:
    flood_model = pickle.load(file)


def home(request):
    return render(request, 'prediction/home.html')


def about(request):
    return render(request, 'prediction/about.html')


def predictions(request):

    if request.method == 'POST':

        try:
            latitude = float(request.POST.get('latitude'))
            longitude = float(request.POST.get('longitude'))
            rainfall = float(request.POST.get('rainfall'))
            temperature = float(request.POST.get('temperature'))
            humidity = float(request.POST.get('humidity'))
            river_discharge = float(request.POST.get('river_discharge'))
            water_level = float(request.POST.get('water_level'))
            elevation = float(request.POST.get('elevation'))
            population_density = float(request.POST.get('population_density'))

            infrastructure = int(request.POST.get('infrastructure'))
            historical_floods = int(request.POST.get('historical_floods'))
            land_cover = int(request.POST.get('land_cover'))
            soil_type = int(request.POST.get('soil_type'))

            # Prepare input using NumPy
            user_data = np.array([[
                latitude,
                longitude,
                rainfall,
                temperature,
                humidity,
                river_discharge,
                water_level,
                elevation,
                population_density,
                infrastructure,
                historical_floods,
                land_cover,
                soil_type
            ]])

            # Predict flood occurrence
            result = int(flood_model.predict(user_data)[0])

            # Save prediction to database
            Prediction.objects.create(
                latitude=latitude,
                longitude=longitude,
                rainfall=rainfall,
                temperature=temperature,
                humidity=humidity,
                river_discharge=river_discharge,
                water_level=water_level,
                elevation=elevation,
                population_density=population_density,
                infrastructure=infrastructure,
                historical_floods=historical_floods,
                land_cover=land_cover,
                soil_type=soil_type,
                prediction_result=result
            )

            message = (
                "Flood Occurrence Predicted"
                if result == 1
                else "No Flood Occurrence Predicted"
            )

            request.session['prediction_result_once'] = {
                'success': True,
                'result': message,
                'prediction_value': result
            }

            return redirect('predictions')

        except (ValueError, TypeError):
            return render(
                request,
                'prediction/predictions.html',
                {
                    'success': False,
                    'error': 'Please enter valid values in all fields.'
                }
            )

    # Display result only once after submission
    prediction_data = request.session.pop(
        'prediction_result_once', None
    )

    context = {'success': False}

    if prediction_data:
        context.update(prediction_data)

    return render(
        request,
        'prediction/predictions.html',
        context
    )


def prediction_history(request):

    records = Prediction.objects.all().order_by('-created_at')

    total_predictions = records.count()

    flood_count = records.filter(
        prediction_result=1
    ).count()

    no_flood_count = records.filter(
        prediction_result=0
    ).count()

    context = {
        'records': records,
        'total_predictions': total_predictions,
        'flood_count': flood_count,
        'no_flood_count': no_flood_count,
    }

    return render(
        request,
        'prediction/history.html',
        context
    )
