from network.traffic_simulator import NetworkTrafficSimulator
from detector.intrusion_detector import IntrusionDetector

sim = NetworkTrafficSimulator()
traffic = sim.generate_traffic(cycles=5)

detector = IntrusionDetector()
threats = detector.analyze_traffic(traffic)

print(f"\n--- Threat Summary ---")
for t in threats:
    print(f"[{t['severity']}] {t['threat_type']} from {t['source_ip']} at {t['timestamp']}")