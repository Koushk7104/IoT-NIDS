from network.traffic_simulator import NetworkTrafficSimulator

sim = NetworkTrafficSimulator()
traffic = sim.generate_traffic(cycles=5)

print(f"\n[DONE] Total packets captured: {len(traffic)}")
threats = [t for t in traffic if t['threat'] is not None]
print(f"[DONE] Threats detected in traffic: {len(threats)}")