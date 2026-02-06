"""
Mock the LocationService module - for development testing
The positioning service (GPS + SLAM + map) of the OM1 robot should be used during actual deployment.
"""
import time

class LocationService:
    def __init__(self, config=None):
        self.config = config or {}
        self.last_location = {
            "latitude": 39.9042,   # Beijing
            "longitude": 116.4074,
            "altitude": 50.0,
            "accuracy": 5.0,
            "timestamp": time.time(),
            "source": "mock_gps"
        }
        print("📍 [MOCK] LocationService initialized (fixed Beijing coordinates)")
    
    def get_current_location(self):
        """
        Get current location
        Returns: a dictionary containing information such as longitude, latitude, and precision.
        """
        self.last_location["timestamp"] = time.time()
        return self.last_location
    
    def get_address(self, location=None):
        """
        Convert coordinates to human-readable addresses (emulated)
        """
        loc = location or self.last_location
        return f"Near Dongcheng District, Beijing (lat={loc['latitude']:.4f}, lng={loc['longitude']:.4f})"
    
    def calculate_distance(self, loc1, loc2):
        """
        Calculate the distance between two points (simulation, return fixed value)
        """
        return 150.5  # mile
    
    def is_in_safe_zone(self, location=None):
        """
        Check if location is within safe area (simulation)
        """
        return True
    
    def start_tracking(self):
        print("🗺️  [MOCK] Location tracking started")
    
    def stop_tracking(self):
        print("⏹️  [MOCK] Location tracking stopped")
