import requests

def get_coordinates(location, state):
    # Construct the API URL with the provided location and state
    api_url = f"https://geocoding-api.open-meteo.com/v1/search?name={location}"
    # Initialize latitude and longitude to None
    latitude = None
    longitude = None
    
    try:
        response = requests.get(api_url)
        response.raise_for_status()  # Raise an error for bad responses (4xx or 5xx)
        
        data = response.json()
        if 'results' not in data or len(data['results']) == 0: # Check if the 'results' key exists and has at least one entry
            print(f"No results found for {location}")
            return None, None

        if state is None:
            # If state is not provided, just return the first result's coordinates
            latitude = data['results'][0]['latitude']
            longitude = data['results'][0]['longitude']
            location = get_title_formatted(location)
            print(f"Coordinates for {location}: Latitude = {latitude}, Longitude = {longitude}")
        else:
            # If state is provided, filter the results to find the matching state
            for result in data['results']:
                if case_insensitive_compare(result.get('admin1'), state): # Check if the state matches (case-insensitive)
                    latitude = result['latitude']
                    longitude = result['longitude']
                    location = get_title_formatted(location)
                    state = get_title_formatted(state)
                    print(f"Coordinates for {location}, {state}: Latitude = {latitude}, Longitude = {longitude}")
                    break
                elif case_insensitive_compare(result.get('country'), state): #if the state is not found, check if the country matches
                    latitude = result['latitude']
                    longitude = result['longitude']
                    location = get_title_formatted(location)
                    state = get_title_formatted(state)
                    print(f"Coordinates for {location}, {state}: Latitude = {latitude}, Longitude = {longitude}")
                    break
            if latitude is None or longitude is None:
                # If no matching state is found, return None
                state = get_title_formatted(state)
                print(f"No matching state found for {state}")
                return None, None    
        
        return latitude, longitude
    except requests.exceptions.RequestException as e:
        print(f"Error fetching coordinates: {e}")
        return None, None

def case_insensitive_compare(str1, str2):
    return str1.lower() == str2.lower()

def get_title_formatted(word: str) -> str:
    """
    Format a string to title case, handling special cases for certain words.
    
    Args:
        word (str): The input string to format
    
    Returns:
        str: The formatted string in title case.
    """
    return word.title()