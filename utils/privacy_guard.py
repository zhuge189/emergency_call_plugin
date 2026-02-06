"""
Mock the PrivacyGuard module - for development testing
Supports the retention_hours parameter expected by the plugin
"""
import time
import hashlib

class PrivacyGuard:
    def __init__(self, retention_hours=None, config=None, consent_granted=True):
        """
        Initialize privacy guard
        
        Args:
            retention_hours: Number of hours to retain video/audio data (parameter passed by plugin)
            config: Configuration dictionary (optional)
            consent_granted: Is the user authorized?
        """
        self.config = config or {}
        self.retention_hours = retention_hours or self.config.get("data_retention_days", 30) * 24
        self.consent_granted = consent_granted
        self.data_retention_days = self.retention_hours / 24
        
        print(f"🛡️  [MOCK] PrivacyGuard initialized")
        print(f"   Retention: {self.retention_hours} hours ({self.data_retention_days:.1f} days)")
        print(f"   Consent: {'granted' if self.consent_granted else 'denied'}")
    
    def check_consent(self, purpose="emergency_call"):
        """
        Check if the user has granted permission to use the data for a specific purpose
        """
        if not self.consent_granted:
            print(f"⚠️  [MOCK] Consent denied for purpose: {purpose}")
            return False
        
        print(f"✅ [MOCK] Consent granted for purpose: {purpose}")
        return True
    
    def anonymize_location(self, location):
        """
        Anonymize location data (simulation)
        """
        if not location:
            return None
        
        anonymized = {
            "latitude": round(location.get("latitude", 0), 1),
            "longitude": round(location.get("longitude", 0), 1),
            "accuracy": location.get("accuracy", 0) * 2,
            "anonymized_at": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        print(f"👤 [MOCK] Location anonymized: {anonymized}")
        return anonymized
    
    def log_privacy_event(self, event_type, metadata=None):
        """
        Logging privacy-related events (simulation)
        """
        print(f"📝 [MOCK] Privacy event logged: {event_type}")
        if metadata:
            print(f"   Metadata: {metadata}")
        return True
    
    def should_mask_data(self, data_type="location"):
        """
        Determine whether specific types of data should be blocked
        """
        return False
    
    def get_retention_policy(self):
        """
        Get data retention policy
        """
        return {
            "retention_hours": self.retention_hours,
            "retention_days": self.data_retention_days,
            "auto_delete": True,
            "last_review": time.strftime("%Y-%m-%d")
        }
