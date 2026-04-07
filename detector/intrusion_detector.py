import random
from datetime import datetime

class IntrusionDetector:
    def __init__(self):
        self.authorized_ips = [
            "192.168.1.10",
            "192.168.1.11",
            "192.168.1.20",
            "192.168.1.30",
            "192.168.1.40"
        ]
        self.packet_threshold = 500       # max normal packets
        self.temp_threshold = 60.0        # max normal temperature
        self.detected_threats = []

    def check_unauthorized_device(self, packet):
        if packet["source_ip"] not in self.authorized_ips:
            return {
                "threat_type": "Unauthorized Device",
                "severity": "HIGH",
                "source_ip": packet["source_ip"],
                "device_id": packet["device_id"],
                "description": f"Unknown device {packet['source_ip']} attempted to connect to the network.",
                "timestamp": packet["timestamp"]
            }
        return None

    def check_ddos(self, packet):
        if packet["packets_sent"] > self.packet_threshold:
            return {
                "threat_type": "DDoS / Flood Attack",
                "severity": "CRITICAL",
                "source_ip": packet["source_ip"],
                "device_id": packet["device_id"],
                "description": f"Device {packet['device_id']} sent {packet['packets_sent']} packets — exceeds threshold of {self.packet_threshold}.",
                "timestamp": packet["timestamp"]
            }
        return None

    def check_abnormal_sensor(self, packet):
        data = packet.get("data", {})
        temp = data.get("temperature", None)
        if temp and temp > self.temp_threshold:
            return {
                "threat_type": "Abnormal Sensor Data",
                "severity": "MEDIUM",
                "source_ip": packet["source_ip"],
                "device_id": packet["device_id"],
                "description": f"Thermostat {packet['device_id']} reported abnormal temperature: {temp}°C.",
                "timestamp": packet["timestamp"]
            }
        return None

    def check_brute_force(self, packet):
        data = packet.get("data", {})
        attack = data.get("attack_type", None)
        if attack == "brute_force":
            return {
                "threat_type": "Brute Force Attack",
                "severity": "CRITICAL",
                "source_ip": packet["source_ip"],
                "device_id": packet["device_id"],
                "description": f"Brute force attack detected from {packet['source_ip']}.",
                "timestamp": packet["timestamp"]
            }
        return None

    def check_port_scan(self, packet):
        data = packet.get("data", {})
        attack = data.get("attack_type", None)
        if attack == "port_scan":
            return {
                "threat_type": "Port Scan",
                "severity": "MEDIUM",
                "source_ip": packet["source_ip"],
                "device_id": packet["device_id"],
                "description": f"Port scanning activity detected from {packet['source_ip']}.",
                "timestamp": packet["timestamp"]
            }
        return None

    def analyze_packet(self, packet):
        threats_found = []

        checks = [
            self.check_unauthorized_device(packet),
            self.check_ddos(packet),
            self.check_abnormal_sensor(packet),
            self.check_brute_force(packet),
            self.check_port_scan(packet)
        ]

        for result in checks:
            if result:
                threats_found.append(result)
                self.detected_threats.append(result)

        return threats_found

    def analyze_traffic(self, traffic_log):
        print("\n[DETECTOR] Analyzing network traffic...\n")
        all_threats = []

        for packet in traffic_log:
            threats = self.analyze_packet(packet)
            if threats:
                for t in threats:
                    print(f"[{t['severity']}] {t['threat_type']} — {t['description']}")
                all_threats.extend(threats)

        print(f"\n[DETECTOR] Analysis complete. {len(all_threats)} threat(s) found.")
        return all_threats