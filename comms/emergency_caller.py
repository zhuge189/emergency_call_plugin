"""
simulation EmergencyCaller Modules - Full Support OM1 emergency call API
Returns a complete dictionary of results as expected by the plugin (containing 'answered', 'duration' fields)
"""
import time
import random
import json

class EmergencyCaller:
    def __init__(self, config=None):
        """
       Initialize emergency caller
        
        Args:
            config: Can be any of the following types:
                - List: Directly as a list of emergency contacts (e.g. ["110", "120"]）
                - Dictionary: Contains configuration items (such as {"contacts": ["110", "120"], ...}）
                - None: Use default contact
        """
        # Compatible processing: intelligent parsing based on parameter types
        if isinstance(config, list):
            # The plugin passes the contact list directly (e.g. self.config['emergency_contacts']）
            self.emergency_contacts = config
            self.config = {"contacts": config}
        elif isinstance(config, dict):
            # Plugin passes complete configuration dictionary
            self.config = config
            self.emergency_contacts = self.config.get("contacts", ["110", "120"])
        else:
            # No parameters or invalid parameters, use default value
            self.config = {}
            self.emergency_contacts = ["110", "120"]
        
        self.active_calls = {}
        self.call_counter = 0
        
        print(f"🚨 [MOCK] EmergencyCaller initialized (simulation mode)")
        print(f"   Contacts: {', '.join(self.emergency_contacts)}")
        print(f"   ⚠️  NO REAL CALLS WILL BE PLACED - Simulation only")
    
    def make_call(self, contacts=None, reason="Emergency", location=None, metadata=None, contact_index=None, **kwargs):
        """
        Make an emergency call (core method called by the plug-in)
        Returns the complete dictionary of results as expected by the plugin
        """
        self.call_counter += 1
        call_id = f"CALL_{int(time.time())}_{self.call_counter:03d}"
        
        # if provided contact_index，Prioritize contacts using this index
        if contact_index is not None and isinstance(self.emergency_contacts, list) and 0 <= contact_index < len(self.emergency_contacts):
            contacts = [self.emergency_contacts[contact_index]]
        else:
            contacts = contacts or self.emergency_contacts
        
        location_str = f"lat={location.get('latitude', 'N/A')}, lng={location.get('longitude', 'N/A')}" if location else "Unknown"
        
        print(f"\n📞 [MOCK] EMERGENCY CALL INITIATED [{call_id}]")
        print(f"   Reason: {reason}")
        print(f"   Location: {location_str}")
        print(f"   Contacts: {', '.join(contacts)}")
        if contact_index is not None:
            print(f"   Contact index: {contact_index}")
        if kwargs:
            print(f"   Extra params: {kwargs}")
        if metadata:
            print(f"   Metadata: {json.dumps(metadata, indent=2, ensure_ascii=False)}")
        
        # Simulate the call setup process
        time.sleep(0.5)
        success = random.random() < 0.95  # 95% success rate
        answered = success and (random.random() < 0.8)  # 80% Answer rate
        duration = random.randint(15, 120) if answered else 0
        
        status = "connected" if success else "failed"
        self.active_calls[call_id] = {
            "status": status,
            "contacts": contacts,
            "reason": reason,
            "answered": answered,
            "duration": duration,
            "timestamp": time.time()
        }
        
        if success:
            if answered:
                print(f"   ✅ Call connected and ANSWERED by {contacts[0]} (simulation)")
                print(f"   ⏱️  Call duration: {duration}s")
            else:
                print(f"   ⚠️  Call connected but NOT ANSWERED (voicemail - simulation)")
            print(f"   📞 Simulated voice message: 'Urgent help! Location: {location_str}'\n")
        else:
            print(f"   ❌ Call failed (network error - simulation)\n")
        # Return contains 'answered' and 'duration' complete dictionary of
        return {
            "success": success,
            "call_id": call_id,
            "status": status,
            "answered": answered,
            "duration": duration,
            "contacts_attempted": contacts,
            "timestamp": time.time(),
            "message": "Simulated call successful" if success else "Simulated call failed"
        }
    
    def initiate_call(self, reason="Emergency", location=None, metadata=None, **kwargs):
        """
        Compatible with older versions API (backwards compatible)
        """
        return self.make_call(
            contacts=self.emergency_contacts,
            reason=reason,
            location=location,
            metadata=metadata,
            **kwargs
        )
    
    def cancel_call(self, call_id):
        """
        Cancel a call in progress
        """
        if call_id in self.active_calls:
            self.active_calls[call_id]["status"] = "cancelled"
            self.active_calls[call_id]["answered"] = False
            print(f"🛑 [MOCK] Cancelled emergency call {call_id}")
            return {
                "success": True,
                "call_id": call_id,
                "status": "cancelled",
                "answered": False,
                "duration": 0
            }
        else:
            print(f"⚠️  [MOCK] Call {call_id} not found or already ended")
            return {
                "success": False,
                "call_id": call_id,
                "status": "not_found",
                "answered": False,
                "duration": 0
            }
    
    def get_call_status(self, call_id):
        """
        Get call status
        """
        return self.active_calls.get(call_id, {
            "status": "unknown",
            "answered": False,
            "duration": 0
        })
    
    def test_service(self):
        """
        Test emergency call service connectivity
        """
        print("✅ [MOCK] Emergency calling service test passed (simulation only)")
        return True
