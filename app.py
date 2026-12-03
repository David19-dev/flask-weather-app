from flask import Flask
from flask import render_template, request
from services.coordonnates_api import get_coordinates
from services.forecast_api import (
    get_hourly_weather_forecast,
    get_hourly_wind_speed_forecast,
    get_hourly_precipitation_forecast,
    get_hourly_cloud_cover_forecast,
    get_current_weather_forecast,
    get_daily_weather_forecast
)

#Tu crées une instance de ton application Flask.
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/weather', methods=['POST'])
def weather():
    location = request.form.get('location')  # Get the city from the form submission
    state = request.form.get('state')  # Get the state or country from the form submission
    if state == '':
        state = None  # If the state field is empty, set it to None
    print(f"Location: {location}, State: {state}")  # Print the values to the console
    if not location:
        return render_template('index.html', error="Please enter a location.")
    else:
        latitude, longitude = get_coordinates(location, state)  # Call the function to get coordinates
        print(f"Latitude: {latitude}, Longitude: {longitude}")  # Print the coordinates to the consoles
        if latitude is None or longitude is None:
            return render_template('index.html', error="Could not find coordinates for the given location and state.")
    
    # Call the function to get the weather forecast
    weather_hourly_data = get_hourly_weather_forecast(latitude, longitude)
    if weather_hourly_data is not None:
        weather_hourly_data = weather_hourly_data.to_dict('records')  # Convert the DataFrame to a list of dictionaries  
    print(f"Weather Data: {weather_hourly_data}")  # Print the weather data to the console

    weather_wind_data = get_hourly_wind_speed_forecast(latitude, longitude)
    if weather_wind_data is not None:
        weather_wind_data = weather_wind_data.to_dict('records')  # Convert the DataFrame to a list of dictionaries
    print(f"Wind Speed Data: {weather_wind_data}")  # Print the wind speed data to the console

    weather_precipitation_data = get_hourly_precipitation_forecast(latitude, longitude)
    if weather_precipitation_data is not None:
        weather_precipitation_data = weather_precipitation_data.to_dict('records')  # Convert the DataFrame to a list of dictionaries
    print(f"Precipitation Data: {weather_precipitation_data}")  # Print the precipitation data to the console

    weather_cloud_cover_data = get_hourly_cloud_cover_forecast(latitude, longitude)
    if weather_cloud_cover_data is not None:
        weather_cloud_cover_data = weather_cloud_cover_data.to_dict('records')  # Convert the DataFrame to a list of dictionaries
    print(f"Cloud Cover Data: {weather_cloud_cover_data}")  # Print the cloud cover data to the console

    weather_current_data = get_current_weather_forecast(latitude, longitude)
    print(f"Current Weather Data: {weather_current_data}")  # Print the current weather data to the console

    weather_daily_data = get_daily_weather_forecast(latitude, longitude)
    if weather_daily_data is not None:
        weather_daily_data = weather_daily_data.to_dict('records')  # Convert the DataFrame to a list of dictionaries
    print(f"Daily Weather Data: {weather_daily_data}")  # Print the daily weather data to the console

    background_class = None # Initialize background_class to None

    if weather_current_data:
        weather_code = weather_current_data.get("weather_code")
        is_day = weather_current_data.get("Is Day")
        background_class = get_weather_background(weather_code, is_day)
        print('================================ ==============================  ====================')
        print(f"Weather Code: {weather_code}, Is Day: {is_day}")  # Print the weather code and is_day to the console
        print(f"Background Class: {background_class}")  # Print the background class to the console
        print('================================ ==============================  ====================')


    return render_template('index.html', 
        location=location, 
        state=state, 
        latitude=latitude, 
        longitude=longitude, 
        weather_current_data=weather_current_data,
        weather_hourly_data=weather_hourly_data,
        weather_wind_data=weather_wind_data,
        weather_precipitation_data=weather_precipitation_data,
        weather_cloud_cover_data=weather_cloud_cover_data, 
        weather_daily_data=weather_daily_data,
        background_class=background_class
            )


def get_weather_background(weather_code, is_day):
    if weather_code == 0:
        return "clear-day" if is_day else "clear-night"

    elif weather_code in [1, 2, 3]:
        return "cloudy"

    elif weather_code in [45, 48]:
        return "fog"

    elif weather_code in [51, 53, 55, 56, 57,
                          61, 63, 65, 66, 67,
                          80, 81, 82]:
        return "rain"

    elif weather_code in [71, 73, 75, 77, 85, 86]:
        return "snow"

    elif weather_code in [95, 96, 99]:
        return "thunderstorm"

    return "cloudy"


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
