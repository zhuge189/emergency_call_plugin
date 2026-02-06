#!/usr/bin/env python3
"""
OM1 Emergency Call Plugin
Comply with OM1 Module API specification：https://github.com/OpenMind/OM1/blob/main/docs/module_api.md
"""
import os
import time
import yaml
import json
import threading
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from sensors.imu_simulator import IMUSimulator
from sensors.voice_trigger import VoiceTrigger
from comms.notifier import Notifier
from comms.emergency_caller import EmergencyCaller
from utils.location import LocationService
from utils.privacy_guard import PrivacyGuard

class EmergencyCallPlugin:
    def __init__(self, config_path: str = "config.yaml"):
        # Load configuration
        with open(config_path, 'r', encoding='utf-8') as f:
            self.config = yaml.safe_load(f)
        
        # Initialize submodule
        self.imu = IMUSimulator() if self.config.get('simulation_mode') else None
        self.voice = VoiceTrigger(keywords=[ "help", "fall"])
        self.notifier = Notifier(self.config['emergency_contacts'])
        self.caller = EmergencyCaller(self.config['emergency_contacts'])
        self.location = LocationService()
        self.privacy = PrivacyGuard(retention_hours=self.config['privacy']['video_retention_hours'])
        
        # Status managementStatus management
        self.is_active = False
        self.current_emergency_id = None
        self.emergency_start_time = None
        self.cancel_requested = False
        
        print(f"[✅] EmergencyCallPlugin v1.0 Loaded (simulation mode: {self.config.get('simulation_mode', False)})")

    def start(self):
        """Start plug-in monitoring"""
        self.is_active = True
        print("[📡] The emergency call plug-in has been started and is monitoring...")
        
        # Start multi-thread listening
        threading.Thread(target=self._listen_imu, daemon=True).start()
        threading.Thread(target=self._listen_voice, daemon=True).start()
        print("[💡] Test tip: Enter in the terminal 'TRIGGER_FALL' Simulating a fall event")

    def _listen_imu(self):
        """IMU Fall detection monitoring"""
        while self.is_active:
            if self.imu and self.imu.check_fall():
                self._trigger_emergency("fall_detection", "User fall detected")
            time.sleep(0.1)

    def _listen_voice(self):
        """Voice keyword monitoring"""
        while self.is_active:
            keyword = self.voice.listen_once(timeout=0.5)
            if keyword:
                self._trigger_emergency("voice_trigger", f"Voice trigger: '{keyword}'")
            time.sleep(0.1)

    def _trigger_emergency(self, trigger_type: str, description: str):
        """Trigger emergency procedures"""
        if self.cancel_requested:
            print("[⏸️] During cancellation request, skip this trigger")
            return
            
        self.current_emergency_id = f"EMG-{int(time.time())}"
        self.emergency_start_time = datetime.now()
        self.cancel_requested = False
        
        print(f"\n[🚨] EMERGENCY TRIGGERED (ID: {self.current_emergency_id})")
        print(f"    Trigger type: {trigger_type}")
        print(f"    describe: {description}")
        print(f"    location: {self.location.get_current_location()}")
        
        # Start a 15-second cancellation countdown (the user can cancel by voice)
        cancel_thread = threading.Thread(
            target=self._countdown_and_respond,
            args=(15, trigger_type, description),
            daemon=True
        )
        cancel_thread.start()

    def _countdown_and_respond(self, countdown_sec: int, trigger_type: str, description: str):
        """Countdown and graded responses"""
        for sec in range(countdown_sec, 0, -1):
            if self.cancel_requested:
                print(f"[✅] User is in {countdown_sec-sec+1}s Cancel help within")
                self._cancel_emergency()
                return
            print(f"    Countdown: {sec}s (Say 'Cancel' to abort)", end='\r')
            time.sleep(1)
        
        # The countdown ends and a graded response is executed.
        self._execute_response(trigger_type, description)

    def _execute_response(self, trigger_type: str, description: str):
        """Implement level three emergency response"""
        # === Level 1: Notify family members ===
        print("\n[📤] Level 1: Push notifications to family members App...")
        location = self.location.get_current_location()
        message = (
            f"⚠️ emergency help (ID: {self.current_emergency_id})\n"
            f"📍 location: {location}\n"
            f"⏰ time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"🚨 reason: {description}"
        )
        self.notifier.send_push(message)
        self.notifier.send_sms(message)
        
        # === Level 2: phone call ===
        print("[📞] Level 2: Call emergency contact number...")
        call_result = self.caller.make_call(
            contact_index=0,
            message=f"The robot has detected an emergency, please check the App notification and respond immediately"
        )
        
        if not call_result['answered']:
            print("[🔥] Level 3: The contact did not answer the call and was escalated to the emergency center....")
            # This should be connected 120/119 API (Test mode prints only)
            print(f"    [SIM] Simulate dialing 120: The patient is located at {location}, suspected of falling")
            print(f"    [SIM] Structured data sent: {{'age': 78, 'condition': 'fall', 'location': '{location}'}}")
        
        # Start video recording (privacy protection mode)
        print("[📹] Start live video recording (encrypted storage, automatically deleted after 72 hours)")
        video_path = self.privacy.start_recording(self.current_emergency_id)
        print(f"    Save video to: {video_path}")

    def _cancel_emergency(self):
        """Cancel current emergency procedures"""
        self.cancel_requested = True
        self.current_emergency_id = None
        self.privacy.stop_recording()
        print("[✅] The emergency process has been cancelled, and the video has been deleted")

    def cancel_via_voice(self):
        """Voice cancellation interface (called by OM1 voice module)"""
        if self.current_emergency_id:
            self.cancel_requested = True
            print("[🗣️] Voice command 'Cancel' received")

    def get_status(self) -> Dict:
        """Return plug-in status (called by OM1 Dashboard)"""
        return {
            "plugin_name": "emergency_call",
            "version": "1.0",
            "is_active": self.is_active,
            "current_emergency_id": self.current_emergency_id,
            "uptime_seconds": int(time.time() - self.emergency_start_time.timestamp()) 
                if self.emergency_start_time else 0,
            "simulation_mode": self.config.get('simulation_mode', False)
        }

# =============== OM1 Module Entry Point ===============
def create_module(config_path: str = "config.yaml"):
    """OM1 Standard module factory functions"""
    return EmergencyCallPlugin(config_path)

if __name__ == "__main__":
    # local test mode
    plugin = create_module()
    plugin.start()
    
    # Simulate console interaction
    while True:
        cmd = input("\n[⌨️] Enter command (TRIGGER_FALL / CANCEL / STATUS / QUIT): ").strip().upper()
        if cmd == "TRIGGER_FALL":
            if plugin.imu:
                plugin.imu.force_fall()
        elif cmd == "CANCEL":
            plugin.cancel_via_voice()
        elif cmd == "STATUS":
            print(json.dumps(plugin.get_status(), indent=2, ensure_ascii=False))
        elif cmd == "QUIT":
            print("Exit plugin...")
            break