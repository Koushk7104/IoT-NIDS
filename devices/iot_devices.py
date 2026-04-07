import random
import time
from datetime import datetime

class IoTDevice:
    def __init__(self, device_id, device_type, ip_address):
        self.device_id = device_id
        self.device_type = device_type
        self.ip_address = ip_address
        self.is_authorized = True
        self.status = "active"

    def get_info(self):
        return {
            "device_id": self.device_id,
            "type": self.device_type,
            "ip": self.ip_address,
            "authorized": self.is_authorized,
            "status": self.status,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

class SmartCamera(IoTDevice):
    def __init__(self, device_id, ip_address):
        super().__init__(device_id, "Smart Camera", ip_address)

    def generate_data(self):
        return {
            **self.get_info(),
            "motion_detected": random.choice([True, False]),
            "packets_sent": random.randint(50, 200),
            "resolution": "1080p"
        }

class SmartThermostat(IoTDevice):
    def __init__(self, device_id, ip_address):
        super().__init__(device_id, "Smart Thermostat", ip_address)

    def generate_data(self):
        return {
            **self.get_info(),
            "temperature": round(random.uniform(18.0, 30.0), 1),
            "humidity": round(random.uniform(30.0, 70.0), 1),
            "packets_sent": random.randint(10, 50)
        }

class MotionSensor(IoTDevice):
    def __init__(self, device_id, ip_address):
        super().__init__(device_id, "Motion Sensor", ip_address)

    def generate_data(self):
        return {
            **self.get_info(),
            "motion": random.choice([True, False]),
            "sensitivity": random.choice(["low", "medium", "high"]),
            "packets_sent": random.randint(5, 30)
        }

class SmartLock(IoTDevice):
    def __init__(self, device_id, ip_address):
        super().__init__(device_id, "Smart Lock", ip_address)

    def generate_data(self):
        return {
            **self.get_info(),
            "locked": random.choice([True, False]),
            "last_access": datetime.now().strftime("%H:%M:%S"),
            "packets_sent": random.randint(5, 20)
        }

# Unauthorized rogue device (simulates attacker)
class RogueDevice(IoTDevice):
    def __init__(self):
        super().__init__("ROGUE-001", "Unknown Device", "192.168.1.99")
        self.is_authorized = False

    def generate_data(self):
        return {
            **self.get_info(),
            "packets_sent": random.randint(500, 2000),  # floods traffic
            "attack_type": random.choice(["port_scan", "brute_force", "ddos"])
        }


def initialize_devices():
    devices = [
        SmartCamera("CAM-001", "192.168.1.10"),
        SmartCamera("CAM-002", "192.168.1.11"),
        SmartThermostat("THERM-001", "192.168.1.20"),
        MotionSensor("MOTION-001", "192.168.1.30"),
        SmartLock("LOCK-001", "192.168.1.40"),
    ]
    return devices