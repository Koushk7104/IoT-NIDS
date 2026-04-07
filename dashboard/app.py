"""
Dashboard Application Runner
Start the interactive IoT-NIDS dashboard with live monitoring
"""

import sys
import os
import time
import threading
from datetime import datetime

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from detector.intrusion_detector import IntrusionDetector
from network.traffic_simulator import NetworkTrafficSimulator
from alerts.alert_manager import AlertManager
from alerts.logger import SystemLogger
from alerts.notification import NotificationCenter, critical_alert_handler, high_alert_handler
from dashboard.plotly_dashboard import PlotlyDashboard


class DashboardApp:
    """Main application runner for dashboard"""
    
    def __init__(self):
        # Initialize components
        self.detector = IntrusionDetector()
        self.traffic_sim = NetworkTrafficSimulator()
        self.alert_manager = AlertManager()
        self.logger = SystemLogger()
        self.notification_center = NotificationCenter()
        
        # Configure notifications
        self.notification_center.subscribe("CRITICAL", critical_alert_handler)
        self.notification_center.subscribe("HIGH", high_alert_handler)
        
        # Create dashboard
        self.dashboard = PlotlyDashboard(self.alert_manager, self.logger)
        
        self.monitoring_active = False
    
    def simulate_monitoring_thread(self, interval: int = 5):
        """Run continuous network monitoring in background"""
        self.monitoring_active = True
        round_num = 0
        
        while self.monitoring_active:
            try:
                round_num += 1
                print(f"\n[{datetime.now().strftime('%H:%M:%S')}] Monitoring round {round_num}...")
                
                # Generate traffic
                normal_traffic = self.traffic_sim.simulate_normal_traffic()
                traffic_log = normal_traffic.copy()
                
                # Add occasional threats
                if round_num % 3 == 0:
                    traffic_log.append(self.traffic_sim.simulate_unauthorized_access())
                if round_num % 4 == 0:
                    traffic_log.append(self.traffic_sim.simulate_ddos_attack())
                
                # Analyze
                threats = self.detector.analyze_traffic(traffic_log)
                
                # Process threats
                for threat in threats:
                    alert = self.alert_manager.create_alert(threat)
                    self.logger.log_threat_detection(threat)
                    self.notification_center.notify(threat)
                
                time.sleep(interval)
                
            except Exception as e:
                print(f"Error in monitoring thread: {e}")
                time.sleep(interval)
    
    def run(self, host='127.0.0.1', port=5000, monitoring_interval=5):
        """Start the application with dashboard and monitoring"""
        
        print("\n" + "="*70)
        print("🛡️  IoT-NIDS INTERACTIVE DASHBOARD")
        print("="*70)
        print(f"\n[✓] Initializing components...")
        print(f"    • Intrusion Detector: Ready")
        print(f"    • Traffic Simulator: Ready")
        print(f"    • Alert Manager: Ready")
        print(f"    • System Logger: Ready")
        print(f"\n[✓] Starting monitoring thread...")
        
        # Start monitoring thread
        monitor_thread = threading.Thread(
            target=self.simulate_monitoring_thread,
            args=(monitoring_interval,),
            daemon=True
        )
        monitor_thread.start()
        
        print(f"    • Monitoring: Running (interval: {monitoring_interval}s)")
        
        # Start dashboard
        print(f"\n[✓] Starting Flask dashboard server...")
        print(f"    • URL: http://{host}:{port}")
        print(f"    • Open your browser and navigate to: http://localhost:{port}")
        print(f"\n" + "="*70)
        print("Press Ctrl+C to stop the server")
        print("="*70 + "\n")
        
        try:
            self.dashboard.run(host=host, port=port, debug=False)
        except KeyboardInterrupt:
            print("\n[✓] Shutting down...")
            self.monitoring_active = False
            monitor_thread.join(timeout=2)
            print("[✓] Dashboard stopped")


def run_dashboard(host='127.0.0.1', port=5000, monitoring_interval=5):
    """Convenience function to run dashboard"""
    app = DashboardApp()
    app.run(host=host, port=port, monitoring_interval=monitoring_interval)


if __name__ == "__main__":
    import sys
    
    # Parse command line arguments
    host = sys.argv[1] if len(sys.argv) > 1 else '127.0.0.1'
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 5000
    interval = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    
    run_dashboard(host=host, port=port, monitoring_interval=interval)
