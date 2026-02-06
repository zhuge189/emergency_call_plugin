"""
simulation VoiceTrigger module - for development testing
Full support for what plugins expect API：keywords, listen_once, listen_for_trigger, start/stop
"""
import time
import random
import threading

class VoiceTrigger:
    def __init__(self, keywords=None, config=None, sensitivity=0.7, sample_rate=16000):
        """
        Analog voice trigger initialization
        
        Args:
            keywords: Trigger word list (parameters passed by the plug-in)
            config: Configuration dictionary (optional)
            sensitivity: Sensitivity (0.0-1.0)
            sample_rate: Sampling rate (Hz)
        """
        self.keywords = keywords or ["help", "emergency"]
        self.config = config or {}
        self.sensitivity = sensitivity
        self.sample_rate = sample_rate
        self.active = False
        self._lock = threading.Lock()
        
        print(f"🎤 [MOCK] VoiceTrigger initialized")
        print(f"   Keywords: {self.keywords}")
        print(f"   Sensitivity: {self.sensitivity}")
        print(f"   Sample rate: {self.sample_rate} Hz")
    
    def listen_once(self, timeout=1.0):
        """
        Simulate single voice monitoring (the plug-in is called in the background thread)
        Returns: the detected keyword string, or None (not detected after timeout)
        """
        with self._lock:
            if not self.active:
                # Quick return to inactive state
                time.sleep(min(timeout, 0.1))
                return None
            
            #  Simulate listening process
            print(f"👂 [MOCK] Single listen (timeout={timeout}s)...")
            time.sleep(min(timeout, 0.3))  # Simulate short-term monitoring
            
            # Random simulation 15% detection probability
            if random.random() < 0.15:
                detected = random.choice(self.keywords)
                print(f"✅ [MOCK] Detected keyword: '{detected}'")
                return detected
            
            # not detected
            return None
    
    def listen_for_trigger(self, timeout=5):
        """
        Simulate continuous listening until triggered (for main loop)
        Return: True means the trigger word is detected, False means timeout
        """
        print(f"👂 [MOCK] Listening for trigger words {self.keywords} (timeout={timeout}s)...")
        elapsed = 0
        interval = 0.5
        
        while elapsed < timeout:
            if self.listen_once(interval):
                return True
            elapsed += interval
        
        print("⏳ [MOCK] No trigger detected within timeout")
        return False
    
    def start(self):
        with self._lock:
            self.active = True
        print("🔊 [MOCK] VoiceTrigger started")
    
    def stop(self):
        with self._lock:
            self.active = False
        print("🔇 [MOCK] VoiceTrigger stopped")
    
    def is_active(self):
        return self.active
