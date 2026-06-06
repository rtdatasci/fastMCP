from fastmcp import FastMCP

mcp = FastMCP(name="WeatherResourceServer")

@mcp.resource("config://weather-settings")
def get_weather_settings() -> dict:
    """Provides weather configuration."""
    return {
        "default_units": "metric",
        "default_location": "Berlin",
        "features_enabled": ["forecast", "alerts"]
    }

@mcp.resource("resource://welcome-message")
def welcome_message() -> str:
    """Returns a dynamic greeting for users based on time of day."""
    from datetime import datetime
    hour = datetime.now().hour
    if hour < 12:
        return "Good morning! Here's your weather update."
    elif hour < 18:
        return "Good afternoon! Need a forecast?"
    else:
        return "Good evening! Let's check the weather."