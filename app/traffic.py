import os
import requests
from dotenv import load_dotenv
import json

load_dotenv()

TOMTOM_API_KEY = os.getenv("TOMTOM_API_KEY")

def get_traffic_incidents(sw_lat, sw_lon, ne_lat, ne_lon, category_filter=None):
    """
    Fetch traffic incidents in a bounding box.
    Categories: 0=Unknown, 1=Accident, 2=Fog, 3=Dangerous Conditions, 4=Rain,
                5=Ice, 6=Jam, 7=Lane Closed, 8=Road Closed, 9=Road Works,
                10=Wind, 11=Flooding, 14=Broken Down Vehicle
    """
    BASE_URL = "https://api.tomtom.com/traffic/services/5/incidentDetails"
    
    bbox = f"{sw_lon},{sw_lat},{ne_lon},{ne_lat}"
    
    params = {
        "key": TOMTOM_API_KEY,
        "bbox": bbox,
        "fields": "{incidents{type,geometry{type,coordinates},properties{iconCategory,magnitudeOfDelay,events{description,code,iconCategory},startTime,endTime,from,to,length,delay,roadNumbers,timeValidity}}}",
        "language": "en-US",
        "timeValidityFilter": "present"
    }
    
    # Add category filter if specified, otherwise get all
    if category_filter:
        params["categoryFilter"] = category_filter
    
    response = requests.get(BASE_URL, params=params)
    
    print(f"Request URL: {response.url}")
    
    if response.status_code != 200:
        print(f"Error: {response.status_code}")
        print(f"Response: {response.text}")
        response.raise_for_status()
    
    return response.json()


def get_traffic_flow_tile(zoom, x, y, style="absolute"):
    """
    Get traffic flow tile as PNG image.
    style: 'absolute' (actual speeds), 'relative' (compared to free-flow), 'relative-delay'
    
    For Accra (zoom 12): tiles around x=2046, y=2044
    Use https://www.maptiler.com/google-maps-coordinates-tile-bounds-projection/ to find tiles
    """
    TILE_URL = f"https://api.tomtom.com/traffic/map/4/tile/flow/{style}/{zoom}/{x}/{y}.png"
    
    params = {
        "key": TOMTOM_API_KEY,
        "tileSize": 512
    }
    
    response = requests.get(TILE_URL, params=params)
    
    if response.status_code == 200:
        filename = f"traffic_tile_{style}_{zoom}_{x}_{y}.png"
        with open(filename, "wb") as f:
            f.write(response.content)
        print(f"✓ Traffic tile saved as '{filename}'")
        return True
    else:
        print(f"✗ Failed to get tile: {response.status_code}")
        return False


def lat_lon_to_tile(lat, lon, zoom):
    """
    Convert lat/lon to tile coordinates for a given zoom level
    """
    import math
    n = 2.0 ** zoom
    x = int((lon + 180.0) / 360.0 * n)
    y = int((1.0 - math.log(math.tan(math.radians(lat)) + 
            (1 / math.cos(math.radians(lat)))) / math.pi) / 2.0 * n)
    return (x, y)


def get_multiple_traffic_tiles(lat, lon, zoom=12, radius=1):
    """
    Get multiple tiles around a center point to cover an area
    radius: number of tiles in each direction (1 = 3x3 grid, 2 = 5x5 grid)
    """
    center_x, center_y = lat_lon_to_tile(lat, lon, zoom)
    
    print(f"\nFetching {(2*radius+1)**2} tiles around ({lat}, {lon})")
    print(f"Center tile: x={center_x}, y={center_y}, zoom={zoom}\n")
    
    tiles_fetched = 0
    for dx in range(-radius, radius + 1):
        for dy in range(-radius, radius + 1):
            x = center_x + dx
            y = center_y + dy
            if get_traffic_flow_tile(zoom, x, y, style="absolute"):
                tiles_fetched += 1
    
    print(f"\n✓ Successfully fetched {tiles_fetched} tiles")


def print_incidents(incidents_data):
    """
    Pretty print traffic incidents
    """
    incidents = incidents_data.get('incidents', [])
    
    if not incidents:
        print("No incidents found")
        return
    
    print(f"\n{'='*60}")
    print(f"Found {len(incidents)} traffic incident(s)")
    print(f"{'='*60}\n")
    
    for idx, incident in enumerate(incidents, 1):
        props = incident.get('properties', {})
        
        print(f"{idx}. Location: {props.get('from', 'Unknown')} → {props.get('to', 'Unknown')}")
        
        # Get event descriptions
        events = props.get('events', [])
        if events:
            for event in events:
                print(f"   Type: {event.get('description', 'Unknown')}")
        
        print(f"   Icon Category: {props.get('iconCategory', 'Unknown')}")
        
        delay = props.get('delay', 0)
        if delay > 0:
            print(f"   Delay: {delay} seconds ({delay/60:.1f} minutes)")
        
        length = props.get('length', 0)
        if length > 0:
            print(f"   Length: {length} meters ({length/1000:.2f} km)")
        
        magnitude = props.get('magnitudeOfDelay', 0)
        if magnitude > 0:
            print(f"   Magnitude of Delay: {magnitude}")
        
        print()


if __name__ == "__main__":
    # Accra bounding box
    SW_LAT, SW_LON = 5.40, -0.40
    NE_LAT, NE_LON = 5.80,  0.10
    
    # Accra center coordinates
    ACCRA_CENTER_LAT = 5.6037
    ACCRA_CENTER_LON = -0.1870
    
    print("=" * 60)
    print("ACCRA TRAFFIC DATA FETCHER")
    print("=" * 60)
    
    # 1. Try to get traffic incidents (all categories)
    print("\n1. Fetching Traffic Incidents...")
    print("-" * 60)
    try:
        incidents = get_traffic_incidents(SW_LAT, SW_LON, NE_LAT, NE_LON)
        print_incidents(incidents)
    except Exception as e:
        print(f"Error fetching incidents: {e}")
    
    # 2. Get traffic flow tiles for visual representation
    print("\n2. Fetching Traffic Flow Tiles...")
    print("-" * 60)
    try:
        # Fetch a 3x3 grid of tiles centered on Accra
        get_multiple_traffic_tiles(ACCRA_CENTER_LAT, ACCRA_CENTER_LON, zoom=12, radius=1)
    except Exception as e:
        print(f"Error fetching tiles: {e}")
    
    print("\n" + "=" * 60)
    print("DONE!")
    print("=" * 60)
    print("\nNote: If no incidents were found, it could mean:")
    print("  - Traffic is currently clear in Accra")
    print("  - TomTom has limited incident coverage in this region")
    print("  - Check the generated PNG tiles for visual traffic flow data")