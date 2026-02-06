class GPSSensor:
    def __init__(self, config=None): 
        self.config = config or {}
        print("📍 [MOCK] GPSSensor (fixed Beijing coordinates)")
    def get_location(self):
        return {"latitude": 39.9042, "longitude": 116.4074, "accuracy": 5.0}
