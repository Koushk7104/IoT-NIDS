import random
import time
from datetime import datetime
from devices.iot_devices import initialize_devices, RogueDevice

class NetworkTrafficSimulator:
    def __init__(self):
        self.devices = initialize_devices()
        self.rogue = RogueDevice()
        self.traffic_log = []
        self.authorized_ips = [d.ip_address for d in self.devices]

    def simulate_normal_traffic(self):
        traffic = []
        for device in self.devices:
            data = device.generate_data()
            packet = {
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "source_ip": device.ip_address,
                "device_id": device.device_id,
                "device_type": device.device_type,
                "packets_sent": data["packets_sent"],
                "authorized": True,
                "threat": None,
                "data": data
            }
            traffic.append(packet)
        return traffic

    def simulate_ddos_attack(self):
        victim_ip = random.choice(self.authorized_ips)
        packet = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "source_ip": self.rogue.ip_address,
            "device_id": self.rogue.device_id,
            "device_type": self.rogue.device_type,
            "packets_sent": random.randint(1000, 5000),
            "authorized": False,
            "threat": "DDoS Attack",
            "target_ip": victim_ip,
            "data": self.rogue.generate_data()
        }
        return packet

    def simulate_unauthorized_access(self):
        packet = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "source_ip": self.rogue.ip_address,
            "device_id": self.rogue.device_id,
            "device_type": "Unknown Device",
            "packets_sent": random.randint(10, 100),
            "authorized": False,
            "threat": "Unauthorized Device",
            "data": self.rogue.generate_data()
        }
        return packet

    def simulate_abnormal_sensor(self):
        device = random.choice(self.devices)
        data = device.generate_data()
        # Force abnormal values
        if device.device_type == "Smart Thermostat":
            data["temperature"] = random.uniform(80.0, 120.0)  # way too high
        data["packets_sent"] = random.randint(800, 2000)       # abnormal traffic

        packet = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "source_ip": device.ip_address,
            "device_id": device.device_id,
            "device_type": device.device_type,
            "packets_sent": data["packets_sent"],
            "authorized": True,
            "threat": "Abnormal Sensor Data",
            "data": data
        }
        return packet

    def generate_traffic(self, cycles=5):
        print(f"\n[NETWORK] Starting traffic simulation for {cycles} cycles...\n")
        all_traffic = []

        for i in range(cycles):
            print(f"--- Cycle {i+1} ---")

            # Normal traffic every cycle
            normal = self.simulate_normal_traffic()
            all_traffic.extend(normal)

            # Randomly inject attacks
            attack_chance = random.random()

            if attack_chance < 0.4:
                attack = self.simulate_ddos_attack()
                all_traffic.append(attack)
                print(f"[!] DDoS Attack injected from {attack['source_ip']}")

            elif attack_chance < 0.6:
                attack = self.simulate_unauthorized_access()
                all_traffic.append(attack)
                print(f"[!] Unauthorized device detected: {attack['source_ip']}")

            elif attack_chance < 0.75:
                attack = self.simulate_abnormal_sensor()
                all_traffic.append(attack)
                print(f"[!] Abnormal sensor data from {attack['source_ip']}")

            else:
                print("[OK] No attacks this cycle")

            time.sleep(0.5)

        self.traffic_log = all_traffic
        return all_traffic