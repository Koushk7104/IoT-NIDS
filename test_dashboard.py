"""
Test suite for Dashboard Data Processor
"""

import unittest
from alerts.alert_manager import AlertManager
from alerts.logger import SystemLogger
from dashboard.data_processor import DashboardDataProcessor


class TestDashboardDataProcessor(unittest.TestCase):
    """Test cases for DashboardDataProcessor"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.alert_manager = AlertManager()
        self.logger = SystemLogger(log_directory="test_logs")
        self.processor = DashboardDataProcessor(self.alert_manager, self.logger)
        
        # Add sample alerts
        self.threat_samples = [
            {
                "threat_type": "DDoS Attack",
                "severity": "CRITICAL",
                "source_ip": "192.168.1.100",
                "device_id": "device_001",
                "description": "High packet volume",
                "timestamp": "2026-04-06 10:30:00"
            },
            {
                "threat_type": "Unauthorized Device",
                "severity": "HIGH",
                "source_ip": "192.168.1.150",
                "device_id": "device_rogue",
                "description": "Unknown device",
                "timestamp": "2026-04-06 10:31:00"
            },
            {
                "threat_type": "Port Scan",
                "severity": "MEDIUM",
                "source_ip": "192.168.1.200",
                "device_id": "device_002",
                "description": "Scanning activity",
                "timestamp": "2026-04-06 10:32:00"
            }
        ]
    
    def test_get_alert_summary(self):
        """Test alert summary generation"""
        for threat in self.threat_samples:
            self.alert_manager.create_alert(threat)
        
        summary = self.processor.get_alert_summary()
        
        self.assertEqual(summary["total"], 3)
        self.assertEqual(summary["active"], 3)
        self.assertEqual(summary["critical"], 1)
        self.assertEqual(summary["high"], 1)
        self.assertEqual(summary["medium"], 1)
    
    def test_get_alert_details(self):
        """Test detailed alert retrieval"""
        for threat in self.threat_samples:
            self.alert_manager.create_alert(threat)
        
        details = self.processor.get_alert_details(limit=10)
        
        self.assertEqual(len(details), 3)
        self.assertEqual(details[0]["threat"], "DDoS Attack")
        self.assertIn("id", details[0])
        self.assertIn("severity", details[0])
    
    def test_get_severity_distribution(self):
        """Test severity distribution"""
        for threat in self.threat_samples:
            self.alert_manager.create_alert(threat)
        
        dist = self.processor.get_severity_distribution()
        
        self.assertEqual(dist["CRITICAL"], 1)
        self.assertEqual(dist["HIGH"], 1)
        self.assertEqual(dist["MEDIUM"], 1)
        self.assertEqual(dist["LOW"], 0)
    
    def test_get_threat_breakdown(self):
        """Test threat type breakdown"""
        for threat in self.threat_samples:
            self.alert_manager.create_alert(threat)
        
        breakdown = self.processor.get_threat_breakdown()
        
        self.assertEqual(breakdown["DDoS Attack"], 1)
        self.assertEqual(breakdown["Unauthorized Device"], 1)
        self.assertEqual(breakdown["Port Scan"], 1)
    
    def test_get_source_ip_distribution(self):
        """Test source IP distribution"""
        for threat in self.threat_samples:
            self.alert_manager.create_alert(threat)
        
        dist = self.processor.get_source_ip_distribution()
        
        self.assertEqual(dist["192.168.1.100"], 1)
        self.assertEqual(dist["192.168.1.150"], 1)
        self.assertEqual(dist["192.168.1.200"], 1)
    
    def test_get_device_distribution(self):
        """Test device distribution"""
        for threat in self.threat_samples:
            self.alert_manager.create_alert(threat)
        
        dist = self.processor.get_device_distribution()
        
        self.assertEqual(dist["device_001"], 1)
        self.assertEqual(dist["device_rogue"], 1)
        self.assertEqual(dist["device_002"], 1)
    
    def test_get_threat_timeline(self):
        """Test threat timeline"""
        for threat in self.threat_samples:
            self.alert_manager.create_alert(threat)
        
        timeline = self.processor.get_threat_timeline()
        
        self.assertEqual(len(timeline), 3)
        self.assertIn("threat", timeline[0])
        self.assertIn("severity", timeline[0])
    
    def test_get_critical_alerts(self):
        """Test critical alerts retrieval"""
        for threat in self.threat_samples:
            self.alert_manager.create_alert(threat)
        
        critical = self.processor.get_critical_alerts()
        
        self.assertEqual(len(critical), 1)
        self.assertEqual(critical[0]["threat"], "DDoS Attack")
    
    def test_get_status_overview(self):
        """Test status overview"""
        for threat in self.threat_samples:
            self.alert_manager.create_alert(threat)
        
        overview = self.processor.get_status_overview()
        
        self.assertEqual(overview["total_alerts"], 3)
        self.assertEqual(overview["active_alerts"], 3)
        self.assertEqual(overview["unique_threats"], 3)
        self.assertEqual(overview["unique_sources"], 3)
    
    def test_get_alert_status_breakdown(self):
        """Test alert status breakdown"""
        for threat in self.threat_samples:
            self.alert_manager.create_alert(threat)
        
        # Acknowledge one
        alerts = self.alert_manager.get_active_alerts()
        if alerts:
            self.alert_manager.acknowledge_alert(alerts[0].alert_id)
        
        breakdown = self.processor.get_alert_status_breakdown()
        
        self.assertEqual(breakdown["ACTIVE"], 2)
        self.assertEqual(breakdown["ACKNOWLEDGED"], 1)
        self.assertEqual(breakdown["RESOLVED"], 0)
    
    def test_export_report(self):
        """Test report export"""
        for threat in self.threat_samples:
            self.alert_manager.create_alert(threat)
        
        report = self.processor.export_report()
        
        self.assertIn("summary", report)
        self.assertIn("alerts", report)
        self.assertIn("severity_dist", report)
        self.assertIn("threat_breakdown", report)
        self.assertIn("timestamp", report)
    
    def test_empty_data(self):
        """Test handling of empty data"""
        summary = self.processor.get_alert_summary()
        
        self.assertEqual(summary["total"], 0)
        self.assertEqual(summary["active"], 0)
        
        details = self.processor.get_alert_details()
        self.assertEqual(len(details), 0)


if __name__ == "__main__":
    unittest.main()
