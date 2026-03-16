from fastmcp import FastMCP
from datetime import datetime
import random

# Initialize the server with a name
mcp = FastMCP("My first server")


# Define a tool using the @mcp.tool decorator
@mcp.tool
def get_weather(city: str) -> dict:
    """Get the current weather for a city."""
    # In production, you'd call a real weather API
    # For now, we'll return mock data
    weather_data = {
        "new york": {"temp": 72, "condition": "sunny"},
        "london": {"temp": 59, "condition": "cloudy"},
        "tokyo": {"temp": 68, "condition": "rainy"},
    }

    city_lower = city.lower()
    if city_lower in weather_data:
        return {"city": city, **weather_data[city_lower]}
    else:
        return {"city": city, "temp": 70, "condition": "unknown"}


# --- TOOL 1: Get Time (Upgraded) ---
@mcp.tool
def get_time(timezone: str = "UTC") -> str:
    """
    Returns the current time.
    timezone: Can be 'Local' or a specific IANA timezone like 'America/New_York',
    'Europe/London', 'Asia/Tokyo', 'Asia/Kolkata', 'Australia/Sydney'.
    """
    # Simplified - in production use pytz or zoneinfo
    return f"Current time ({timezone}): {datetime.now().strftime('%H:%M:%S')}"
    try:
        if timezone.lower() == "local":
            # Get system local time
            now = datetime.datetime.now()
            location = "Local System Time"
        else:
            # Get specific timezone time
            now = datetime.datetime.now(ZoneInfo(timezone))
            location = timezone
        return f"Time in {location}: {now.strftime('%H:%M:%S')}"
    except Exception:
        return f"Error: '{timezone}' is not a valid timezone. Try formats like 'Asia/Tokyo' or 'America/New_York'."


@mcp.tool
def calculate(expression: str) -> dict:
    """Safely evaluate a mathematical expression."""
    try:
        # Only allow safe math operations
        allowed_chars = set("0123456789+-*/.() ")
        if not all(c in allowed_chars for c in expression):
            return {"error": "Invalid characters in expression"}

        result = eval(expression)  # Safe because we validated input
        return {"expression": expression, "result": result}
    except Exception as e:
        return {"error": str(e)}


# --- TOOL 2: Calculator ---
@mcp.tool()
def calculate_operation(operation: str, a: int, b: int) -> str:
    """
    Performs basic math.
    operation: 'add', 'subtract', 'multiply', 'divide'
    """
    if operation == "add": return str(a + b)
    elif operation == "subtract": return str(a - b)
    elif operation == "multiply": return str(a * b)
    elif operation == "divide": return str(a / b) if b != 0 else "Error: Div/0"
    else: return "Unknown operation"

# --- TOOL 3: System Status ---
@mcp.tool()
def check_system_status(system_name: str) -> str:
    """Checks status of a system (e.g. 'database', 'api')."""
    return f"System '{system_name}' is: {random.choice(['Online', 'Offline', 'Maintenance'])}"


# Run the server
if __name__ == "__main__":
    mcp.run(transport="stdio")
    # mcp.run(transport="http", host="0.0.0.0", port=8000)