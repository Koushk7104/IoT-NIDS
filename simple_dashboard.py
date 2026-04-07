"""
Simple IoT-NIDS Dashboard (No External Dependencies)
Displays monitoring data in terminal with beautiful formatting
"""

import sys
import os
import time
import threading
from datetime import datetime

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from detector.intrusion_detector import IntrusionDetector
from network.traffic_simulator import NetworkTrafficSimulator
from alerts.alert_manager import AlertManager
from alerts.logger import SystemLogger
from alerts.notification import NotificationCenter, critical_alert_handler, high_alert_handler


class SimpleDashboard:
    """Terminal-based dashboard for real-time monitoring"""
    
    def __init__(self):
        self.detector = IntrusionDetector()
        self.traffic_sim = NetworkTrafficSimulator()
        self.alert_manager = AlertManager()
        self.logger = SystemLogger()
        self.notification_center = NotificationCenter()
        
        # Configure notifications
        self.notification_center.subscribe("CRITICAL", critical_alert_handler)
        self.notification_center.subscribe("HIGH", high_alert_handler)
        
        self.running = True
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        """Print dashboard header"""
        print("\n" + "="*80)
        print("  🔒 IoT-NIDS REAL-TIME MONITORING DASHBOARD")
        print("="*80)
        print(f"  Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*80 + "\n")
    
    def print_stats(self):
        """Print alert statistics"""
        stats = self.alert_manager.get_statistics()
        
        print("📊 ALERT STATISTICS")
        print("-" * 80)
        print(f"  Total Alerts:     {stats['total_alerts']:>3d}")
        print(f"  Active Alerts:    {stats['active_alerts']:>3d}")
        print(f"  Acknowledged:     {stats['acknowledged_alerts']:>3d}")
        print(f"  Resolved:         {stats['resolved_alerts']:>3d}")
        print()
        
        # Severity breakdown
        severity = stats.get('severity_breakdown', {})
        print("  Severity Breakdown:")
        print(f"    🔴 CRITICAL:     {severity.get('CRITICAL', 0):>3d}")
        print(f"    🟠 HIGH:         {severity.get('HIGH', 0):>3d}")
        print(f"    🟡 MEDIUM:       {severity.get('MEDIUM', 0):>3d}")
        print(f"    🟢 LOW:          {severity.get('LOW', 0):>3d}")
        print()
    
    def print_recent_alerts(self):
        """Print recent alerts"""
        alerts = self.alert_manager.get_recent_alerts(count=5)
        
        print("🚨 RECENT ALERTS (Top 5)")
        print("-" * 80)
        
        if not alerts:
            print("  ✓ No alerts yet")
        else:
            for i, alert in enumerate(reversed(alerts), 1):
                severity = alert.severity
                severity_icon = {
                    'CRITICAL': '🔴',
                    'HIGH': '🟠',
                    'MEDIUM': '🟡',
                    'LOW': '🟢'
                }.get(severity, '⚪')
                
                print(f"  {i}. {severity_icon} [{severity}] {alert.threat_type}")
                print(f"     Source: {alert.source_ip} | Device: {alert.device_id}")
                print(f"     Status: {alert.status} | Time: {alert.alert_time}")
                print()
        
        print()
    
    def print_threat_log(self):
        """Print recent threats detected"""
        events = self.logger.get_recent_events(count=5)
        threat_events = [e for e in events if e.get('type') == 'threat_detection']
        
        print("🎯 THREAT LOG (Last 5 Detections)")
        print("-" * 80)
        
        if not threat_events:
            print("  ✓ No recent threats")
        else:
            for i, event in enumerate(reversed(threat_events[-5:]), 1):
                print(f"  {i}. [{event.get('severity', 'UNKNOWN')}] {event.get('message', 'Unknown')}")
        
        print()
    
    def run_monitoring_loop(self):
        """Main monitoring loop"""
        try:
            self.clear_screen()
            cycle = 0
            
            while self.running:
                self.print_header()
                cycle += 1
                
                # Simulate traffic and detect threats
                try:
                    packets = self.traffic_sim.generate_traffic(cycles=1)
                    threats = self.detector.analyze_traffic(packets)
                    
                    # Create alerts for detected threats
                    for threat in threats:
                        alert = self.alert_manager.create_alert(threat)
                        
                        # Log the threat
                        self.logger.log_threat_detection(threat)
                        
                        # Notify
                        self.notification_center.notify(threat)
                except Exception as e:
                    print(f"  [!] Processing error: {str(e)}")
                
                # Display statistics
                self.print_stats()
                self.print_recent_alerts()
                self.print_threat_log()
                
                print("="*80)
                print("  Press Ctrl+C to stop monitoring...")
                print("="*80)
                
                time.sleep(3)  # Update every 3 seconds
                self.clear_screen()
        
        except KeyboardInterrupt:
            print("\n\n✓ Dashboard stopped")
            self.running = False
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            self.running = False
    
    def run(self):
        """Start the dashboard"""
        print("\n🚀 Starting IoT-NIDS Monitoring Dashboard...")
        print("⏳ Initializing components...")
        time.sleep(1)
        
        self.run_monitoring_loop()


if __name__ == "__main__":
    dashboard = SimpleDashboard()
    dashboard.run()
