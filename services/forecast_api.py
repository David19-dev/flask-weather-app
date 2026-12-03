import openmeteo_requests
import pandas as pd
import requests_cache
import requests
from retry_requests import retry

# Setup the Open-Meteo API client with cache and retry on error
cache_session = requests_cache.CachedSession('.cache', expire_after = 3600) # Cache responses for 1 hour (3600 seconds)
retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2) # Retry up to 5 times with exponential backoff (0.2 seconds)
openmeteo = openmeteo_requests.Client(session = retry_session)

def get_hourly_weather_forecast(latitude, longitude):
   # Define the API endpoint and parameters for the Open-Meteo API
   url = "https://api.open-meteo.com/v1/forecast"
   # Define the parameters for the API request
   params = {
         "latitude": latitude,
         "longitude": longitude,
         "hourly": ["temperature_2m", "weather_code"],
         "forecast_days": 1,
         "timezone": "auto"
   } 
   # Make the API request to fetch the weather forecast
   try:
       response = openmeteo.weather_api(url, params=params)
       if isinstance(response, list) and len(response) > 0:
          hourly = response[0].Hourly()
          start_time = hourly.Time()
          interval = hourly.Interval()
          temperatures = hourly.Variables(0).ValuesAsNumpy()
          weather_codes = hourly.Variables(1).ValuesAsNumpy()
          timezone = response[0].Timezone().decode("utf-8")
          temperatures_f = (temperatures * 9/5) + 32 # Convert Celsius to Fahrenheit

          # Create a pandas DataFrame with the timestamps and temperatures
          timestamps = pd.date_range(start=pd.to_datetime(start_time, unit='s', utc=True).tz_convert(timezone), 
                periods=len(temperatures), 
                freq=f"{interval}s")
         
          weather_descriptions = [get_weather_code_description(code) for code in weather_codes]
          # Create a pandas DataFrame with the timestamps and temperatures  
          weather_data = pd.DataFrame({
                "Timestamp": timestamps, 
                "Temperature (°C)": temperatures.round(0).astype(int), 
                "Temperature (°F)": temperatures_f.round(0).astype(int), 
                "Weather Code": weather_codes.astype(int), 
                "Weather Description": weather_descriptions})
          print(f"\n{weather_data}")  # Print the weather data to the console
          return weather_data
       else:
           print("No weather data found for the given coordinates.")
           return None   
   except requests.exceptions.RequestException as e:
       print(f"Error fetching weather data: {e}")
       return None
   except Exception as e:
       print(f"An unexpected error occurred: {e}")
       print("No hourly temperature data available in the response.")
       return None

def get_hourly_wind_speed_forecast(latitude, longitude):
    # Define the API endpoint and parameters for the Open-Meteo API
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "wind_speed_10m", # Set the hourly parameter to retrieve wind speed data at 10 meters above ground
        "wind_speed_unit": "mph",  # Set wind speed unit to miles per hour
        "forecast_days": 1,
        "timezone": "auto"
    }
    try:
        response = openmeteo.weather_api(url, params=params)
        if isinstance(response, list) and len(response) > 0:
            hourly = response[0].Hourly()
            start_time = hourly.Time()
            interval = hourly.Interval()
            wind_speeds = hourly.Variables(0).ValuesAsNumpy()
            timezone = response[0].Timezone().decode("utf-8")
            
            # Create a pandas DataFrame with the timestamps and wind speeds
            timestamps = pd.date_range(start=pd.to_datetime(start_time, unit='s', utc=True).tz_convert(timezone), 
                                       periods=len(wind_speeds), 
                                       freq=f"{interval}s")
            wind_data = pd.DataFrame({"Timestamp": timestamps, "Wind Speed (mph)": wind_speeds.astype(int)})
            print(f"\n{wind_data}")  # Print the wind speed data to the console
            return wind_data
        else:
            print("No wind speed data found for the given coordinates.")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Error fetching wind speed data: {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        print("No hourly wind speed data available in the response.")
        return None

def get_hourly_precipitation_forecast(latitude, longitude):
    # Define the API endpoint and parameters for the Open-Meteo API
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "precipitation",
        "forecast_days": 1,
        "timezone": "auto"
    }
    try:
        response = openmeteo.weather_api(url, params=params)
        if isinstance(response, list) and len(response) > 0:
            hourly = response[0].Hourly()
            start_time = hourly.Time()
            interval = hourly.Interval()
            precipitation = hourly.Variables(0).ValuesAsNumpy()
            timezone = response[0].Timezone().decode("utf-8")

            # Create a pandas DataFrame with the timestamps and precipitation
            timestamps = pd.date_range(start=pd.to_datetime(start_time, unit='s', utc=True).tz_convert(timezone), 
                                       periods=len(precipitation), 
                                       freq=f"{interval}s")
            precipitation_data = pd.DataFrame({"Timestamp": timestamps, "Precipitation (mm)": precipitation})
            print(f"\n{precipitation_data}")  # Print the precipitation data to the console
            return precipitation_data
        else:
            print("No precipitation data found for the given coordinates.")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Error fetching precipitation data: {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        print("No hourly precipitation data available in the response.")
        return None

def get_hourly_cloud_cover_forecast(latitude, longitude):
    # Define the API endpoint and parameters for the Open-Meteo API
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "cloud_cover",
        "forecast_days": 1,
        "timezone": "auto"
    }
    try:
        response = openmeteo.weather_api(url, params=params)
        if isinstance(response, list) and len(response) > 0:
            hourly = response[0].Hourly()
            start_time = hourly.Time()
            interval = hourly.Interval()
            cloud_cover = hourly.Variables(0).ValuesAsNumpy()
            timezone = response[0].Timezone().decode("utf-8")

            # Create a pandas DataFrame with the timestamps and cloud cover
            timestamps = pd.date_range(start=pd.to_datetime(start_time, unit='s', utc=True).tz_convert(timezone), 
                                       periods=len(cloud_cover), 
                                       freq=f"{interval}s")
            cloud_cover_data = pd.DataFrame({"Timestamp": timestamps, "Cloud Cover (%)": cloud_cover.astype(int)})
            print(f"\n{cloud_cover_data}")  # Print the cloud cover data to the console
            return cloud_cover_data
        else:
            print("No cloud cover data found for the given coordinates.")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Error fetching cloud cover data: {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        print("No hourly cloud cover data available in the response.")
        return None

def get_current_weather_forecast(latitude, longitude):
    # Define the API endpoint and parameters for the Open-Meteo API
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": ["temperature_2m", "apparent_temperature", "wind_speed_10m", "wind_direction_10m", "is_day", "weather_code"], # Set the current parameter to retrieve current weather data
        "wind_speed_unit": "mph",  # Set wind speed unit to miles per hour
        "temperature_unit": "fahrenheit",  # Set temperature unit to Fahrenheit
        "timezone": "auto"
    }
    try:
        response = openmeteo.weather_api(url, params=params)
        if isinstance(response, list) and len(response) > 0:
            timezone = response[0].Timezone().decode("utf-8")
            current_weather = response[0].Current()
            temperature = current_weather.Variables(0).Value()
            apparent_temperature = current_weather.Variables(1).Value()
            wind_speed = current_weather.Variables(2).Value()
            wind_direction = current_weather.Variables(3).Value()
            current_weather_data = {
                "Temperature (°F)": round(temperature, 0),
                "Apparent Temperature (°F)": round(apparent_temperature, 0),
                "Wind Speed (mph)": round(wind_speed, 0),
                "Wind Direction (°)": round(wind_direction, 0),
                "Is Day": current_weather.Variables(4).Value(),
                "Weather Description": get_weather_code_description(current_weather.Variables(5).Value()),
                "weather_code": int(current_weather.Variables(5).Value())
            }
            print(f"\nCurrent Weather Data:\n{current_weather_data}")  # Print the current weather data to the console
            return current_weather_data
        else:
            print("No current weather data found for the given coordinates.")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Error fetching current weather data: {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        print("No current weather data available in the response.")
        return None


def get_daily_weather_forecast(latitude, longitude):
    # Define the API endpoint and parameters for the Open-Meteo API
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": ["weather_code", "temperature_2m_max", "temperature_2m_min", "wind_speed_10m_max", "wind_direction_10m_dominant", "sunrise", "sunset", "precipitation_probability_max"],
        "forecast_days": 7,
        "wind_speed_unit": "mph",  # Set wind speed unit to miles per hour
        "temperature_unit": "fahrenheit",  # Set temperature unit to Fahrenheit
        "timezone": "auto"
    }
    try:
        response = openmeteo.weather_api(url, params=params)
        if isinstance(response, list) and len(response) > 0:
            # define the daily weather data structure
            daily = response[0].Daily()
            # extract the daily weather timestamps
            start_time = daily.Time()
            end_time = daily.TimeEnd()
            interval = daily.Interval()
            timezone = response[0].Timezone().decode("utf-8")
            # extract the daily weather variables
            weather_codes = daily.Variables(0).ValuesAsNumpy()
            max_temperatures = daily.Variables(1).ValuesAsNumpy().round(0).astype(int)
            min_temperatures = daily.Variables(2).ValuesAsNumpy().round(0).astype(int)
            max_wind_speeds = daily.Variables(3).ValuesAsNumpy().round(0).astype(int)
            dominant_wind_directions = daily.Variables(4).ValuesAsNumpy().round(0).astype(int)
            sunrise_times = daily.Variables(5).ValuesAsNumpy()
            sunset_times = daily.Variables(6).ValuesAsNumpy()
            probabilities_of_precipitation = daily.Variables(7).ValuesAsNumpy()
            weather_descriptions = [get_weather_code_description(code) for code in weather_codes]

            # setting up the daily weather data structure
            daily_data_timestamps ={"date": pd.date_range(start=pd.to_datetime(start_time, unit='s', utc=True).tz_convert(timezone).strftime('%Y-%m-%d'),
                                                  end=pd.to_datetime(end_time, unit='s', utc=True).tz_convert(timezone).strftime('%Y-%m-%d'),
                                                  freq= pd.to_timedelta(interval, unit='s'),
                                                  inclusive="left"
                                                        )
                                                    }
            daily_data_timestamps["weather_description"] = weather_descriptions
            daily_data_timestamps["weather_code"] = weather_codes.astype(int)
            daily_data_timestamps["max_temperature"] = max_temperatures
            daily_data_timestamps["min_temperature"] = min_temperatures
            daily_data_timestamps["max_wind_speed"] = max_wind_speeds
            daily_data_timestamps["dominant_wind_direction"] = dominant_wind_directions
            daily_data_timestamps["sunrise"] = pd.to_datetime(sunrise_times, unit='s', utc=True).tz_convert(timezone).strftime('%I:%M %p')
            daily_data_timestamps["sunset"] = pd.to_datetime(sunset_times, unit='s', utc=True).tz_convert(timezone).strftime('%I:%M %p')
            daily_data_timestamps["probability_of_precipitation"] = probabilities_of_precipitation

            # create a pandas DataFrame with the daily weather data
            daily_weather_data = pd.DataFrame(daily_data_timestamps)
            print(f"\n{daily_weather_data}")  # Print the daily weather data to the console
            return daily_weather_data
        else:
            print("No daily weather data found for the given coordinates.")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Error fetching daily weather data: {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        print("No daily weather data available in the response.")
        return None

def get_weather_code_description(weather_code):
    weather_code_mapping = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Drizzle: Light intensity",
        53: "Drizzle: Moderate intensity",
        55: "Drizzle: Dense intensity",
        56: "Freezing Drizzle: Light intensity",
        57: "Freezing Drizzle: Dense intensity",
        61: "Rain: Slight intensity",
        63: "Rain: Moderate intensity",
        65: "Rain: Heavy intensity",
        66: "Freezing Rain: Light intensity",
        67: "Freezing Rain: Heavy intensity",
        71: "Snow fall: Slight intensity",
        73: "Snow fall: Moderate intensity",
        75: "Snow fall: Heavy intensity",
        77: "Snow grains",
        80: "Rain showers: Slight intensity",
        81: "Rain showers: Moderate intensity",
        82: "Rain showers: Violent intensity",
        85: "Snow showers slight",
        86: "Snow showers heavy",
        95: "Thunderstorm with slight or moderate rain",
        96: "Thunderstorm with slight hail",
        99: "Thunderstorm with heavy hail"
    }
    return weather_code_mapping.get(weather_code, "Unknown weather code")