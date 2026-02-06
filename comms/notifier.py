"""
Simulation Notifier module - full support OM1 notify API
"""
import json
import time
import random

class Notifier:
    def __init__(self, config=None):
        """
        Initialize notifier
        Args:
            config: Can be a dictionary (standard configuration) or a list (emergency contact list)
        """
        # Compatible processing: if a list is passed in, it will be automatically converted to a dictionary
        if isinstance(config, list):
            self.config = {"contacts": config, "channels": ["console"]}
        else:
            self.config = config or {}
        
        self.channels = self.config.get("channels", ["console"])
        self.contacts = self.config.get("contacts", ["110", "120"])
        self.phone = self.config.get("phone", "+8613800138000")
        self.email = self.config.get("email", "emergency@example.com")
        
        print(f"📧 [MOCK] Notifier initialized")
        print(f"   Channels: {self.channels}")
        print(f"   Contacts: {self.contacts}")
    
    def send_alert(self, message, priority="high", metadata=None):
        """Send general alert"""
        alert_id = f"ALERT_{int(time.time())}"
        print(f"\n🚨 [{priority.upper()}] EMERGENCY ALERT [{alert_id}]")
        print(f"   Message: {message}")
        print(f"   Contacts: {', '.join(self.contacts)}")
        if metadata:
            print(f"   Metadata: {json.dumps(metadata, indent=2, ensure_ascii=False)}")
        print()
        return {"success": True, "alert_id": alert_id, "contacts_notified": self.contacts}
    
    def send_push(self, message, title="Emergency Alert", priority="high", metadata=None):
        """Send push notification (Family App)"""
        push_id = f"PUSH_{int(time.time())}"
        print(f"\n📱 [MOCK PUSH] To Family App [{push_id}]")
        print(f"   Title: {title}")
        print(f"   Message: {message}")
        if metadata:
            print(f"   Data: {json.dumps(metadata, indent=2, ensure_ascii=False)}")
        print("   ✅ Simulated delivery to 2 family members\n")
        return {"success": True, "push_id": push_id, "delivered_to": 2}
    
    def send_sms(self, message, recipients=None):
        """sending a text message"""
        sms_id = f"SMS_{int(time.time())}"
        recipients = recipients or [self.phone]
        print(f"\n✉️  [MOCK SMS] [{sms_id}]")
        for recipient in recipients:
            print(f"   To {recipient}: {message[:70]}...")
        print("   ✅ Simulated SMS delivery\n")
        return {"success": True, "sms_id": sms_id, "recipients": recipients}
    
    def send_email(self, subject, body, recipients=None):
        """Send email"""
        email_id = f"EMAIL_{int(time.time())}"
        recipients = recipients or [self.email]
        print(f"\n📧 [MOCK EMAIL] [{email_id}]")
        print(f"   Subject: {subject}")
        print(f"   To: {', '.join(recipients)}")
        print(f"   Body preview: {body[:100]}...")
        print("   ✅ Simulated email delivery\n")
        return {"success": True, "email_id": email_id, "recipients": recipients}
    
    def test_connection(self):
        """test connection"""
        print("✅ [MOCK] Notifier connection test passed")
        return True
    
    def cancel_notification(self, notification_id):
        """Cancel notice"""
        print(f"🛑 [MOCK] Cancelled notification {notification_id}")
        return {"success": True}
