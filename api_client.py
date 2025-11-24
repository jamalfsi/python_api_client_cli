import requests  # Library to make HTTP requests to APIs
import json      # Library to work with JSON data
import time      # For timing and caching logic
from functools import wraps  # To create decorators

# ============================================
# DECORATORS
# ============================================

def timer(func):
    """Measure how long a function takes to run"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"⏱️  {func.__name__} took {elapsed:.2f}s")
        return result
    return wrapper


def handle_api_errors(func):
    """Catch and display errors when API calls fail"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except requests.exceptions.RequestException as e:
            # Network error or bad response
            print(f"❌ API Error: {str(e)}")
            return None
        except Exception as e:
            # Any other error
            print(f"❌ Unexpected Error: {str(e)}")
            return None
    return wrapper


# ============================================
# API CLIENT CLASS
# ============================================

class APIClient:
    """
    Main class for fetching data from various APIs.
    
    Methods:
        get_weather() - Fetch weather data
        get_stock() - Fetch stock market data
        display_json() - Pretty-print JSON data
    """
    
    def __init__(self):
        """
        Initialize APIClient.
        
        Line-by-line:
        - Set base URLs for different APIs
        - Initialize cache dictionary to store responses
        """
        # Free weather API (no key needed!)
        self.weather_base_url = "https://api.open-meteo.com/v1/forecast"
        
        # For demonstration - you can add stock API later
        self.stock_base_url = "https://api.example.com/stock"  # Placeholder
        
        # Cache to avoid repeated API calls
        self.cache = {}
    
    @timer
    @handle_api_errors
    def get_weather(self, location, days=7):
        """
        Fetch weather forecast for a location.
        
        Args:
            location (str): City name (e.g., "Riyadh")
            days (int): Number of days to forecast
        
        Returns:
            dict: Weather data in JSON format
        
        Line-by-line:
        - Build request parameters for the API
        - Make GET request to weather API
        - Parse JSON response
        - Cache the result
        - Return weather data
        """
        # For simplicity, we use Riyadh coordinates
        # In real app, you'd geocode the location first
        coords = {
            "Riyadh": {"lat": 24.7136, "lon": 46.6753},
            "Jeddah": {"lat": 21.4858, "lon": 39.1925},
            "Dubai": {"lat": 25.2048, "lon": 55.2708}
        }
        
        if location not in coords:
            print(f"❌ Location '{location}' not found. Using Riyadh.")
            location = "Riyadh"
        
        lat = coords[location]["lat"]
        lon = coords[location]["lon"]
        
        # Build API request parameters
        params = {
            "latitude": lat,
            "longitude": lon,
            "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
            "timezone": "auto",
            "forecast_days": days
        }
        
        print(f"🌤️  Fetching {days}-day weather forecast for {location}...")
        
        # Make the API call
        response = requests.get(self.weather_base_url, params=params)
        response.raise_for_status()  # Raise error if request failed
        
        # Parse JSON response
        data = response.json()
        
        # Cache the result
        cache_key = f"weather_{location}_{days}"
        self.cache[cache_key] = data
        
        return data
    
    def display_weather(self, data):
        """
        Display weather data in readable format.
        
        Line-by-line:
        - Extract daily weather arrays from data
        - Loop through each day and print forecast
        - Format temperature and precipitation nicely
        """
        if not data:
            print("No weather data to display")
            return
        
        daily = data.get("daily", {})
        dates = daily.get("time", [])
        max_temps = daily.get("temperature_2m_max", [])
        min_temps = daily.get("temperature_2m_min", [])
        precipitation = daily.get("precipitation_sum", [])
        
        print("\n📅 Weather Forecast:")
        print("="*60)
        
        for i, date in enumerate(dates):
            print(f"{date}:  High: {max_temps[i]}°C  Low: {min_temps[i]}°C  Rain: {precipitation[i]}mm")
        
        print("="*60 + "\n")
    
    def display_json(self, data):
        """
        Pretty-print JSON data.
        
        Line-by-line:
        - Convert data to formatted JSON string
        - Print with indentation for readability
        """
        print(json.dumps(data, indent=2))
