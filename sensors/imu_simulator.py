import random
import time

class IMUSimulator:
    """IMU Sensor simulator (real environment replaced by hardware driver)"""
    def __init__(self):
        self.last_fall_time = 0
        self.fall_probability = 0.01  # Trigger 1 fall every 100 detections (for testing)
    
    def check_fall(self) -> bool:
        """Simulated fall detection algorithm"""
        # Real implementation should analyze acceleration + angular velocity mutation
        if time.time() - self.last_fall_time > 10:  # 10 seconds cooldown
            if random.random() < self.fall_probability:
                self.last_fall_time = time.time()
                print("\n[⚠️] IMU: Acceleration mutation detected (ax=8.2m/s², ay=-3.1m/s², az=1.8m/s²)")
                return True
        return False
    
    def force_fall(self):
        """Force trigger fall (for testing)"""
        print("\n[⚠️] IMU: Force triggering of fall event")
        self.last_fall_time = time.time()
        self.check_fall()  # Trigger main process