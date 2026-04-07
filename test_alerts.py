"""
Test suite for Alert Manager Module
Tests alert creation, management, and statistics
"""

import unittest
from datetime import datetime
from alerts.alert_manager import Alert, AlertManager


class TestAlert(unittest.TestCase):
    """Test cases for Alert class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.alert_data = {
            "threat_type": "DDoS Attack",
            "severity": "CRITICAL",
            "source_ip": "192.168.1.100",
            "device_id": "device_001",
            "description": "Unauthorized access attempt",
            "timestamp": "2026-04-06 10:30:00"
        }
    
    def test_alert_creation(self):
        """Test alert creation"""
        alert = Alert(**self.alert_data)
        
        self.assertEqual(alert.threat_type, "DDoS Attack")
        self.assertEqual(alert.severity, "CRITICAL")
        self.assertEqual(alert.status, "ACTIVE")
        self.assertIsNotNone(alert.alert_id)
        self.assertTrue(alert.alert_id.startswith("ALERT-"))
    
    def test_alert_acknowledge(self):
        """Test alert acknowledgement"""
        alert = Alert(**self.alert_data)
        alert.acknowledge("ADMIN_1")
        
        self.assertEqual(alert.status, "ACKNOWLEDGED")
        self.assertEqual(alert.acknowledged_by, "ADMIN_1")
    
    def test_alert_resolve(self):
        """Test alert resolution"""
        alert = Alert(**self.alert_data)
        alert.resolve()
        
        self.assertEqual(alert.status, "RESOLVED")
        self.assertIsNotNone(alert.resolved_at)
    
    def test_alert_to_dict(self):
        """Test alert conversion to dictionary"""
        alert = Alert(**self.alert_data)
        alert_dict = alert.to_dict()
        
        self.assertEqual(alert_dict["threat_type"], "DDoS Attack")
        self.assertEqual(alert_dict["severity"], "CRITICAL")
        self.assertIn("alert_id", alert_dict)


class TestAlertManager(unittest.TestCase):
    """Test cases for AlertManager class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.manager = AlertManager(max_alerts=100)
        self.threat_samples = [
            {
                "threat_type": "DDoS Attack",
                "severity": "CRITICAL",
                "source_ip": "192.168.1.100",
                "device_id": "device_001",
                "description": "High packet volume detected",
                "timestamp": "2026-04-06 10:30:00"
            },
            {
                "threat_type": "Unauthorized Device",
                "severity": "HIGH",
                "source_ip": "192.168.1.150",
                "device_id": "device_unknown",
                "description": "Unknown device attempting connection",
                "timestamp": "2026-04-06 10:31:00"
            },
            {
                "threat_type": "Port Scan",
                "severity": "MEDIUM",
                "source_ip": "192.168.1.200",
                "device_id": "device_002",
                "description": "Port scanning activity detected",
                "timestamp": "2026-04-06 10:32:00"
            }
        ]
    
    def test_create_alert(self):
        """Test alert creation via manager"""
        alert = self.manager.create_alert(self.threat_samples[0])
        
        self.assertIsNotNone(alert)
        self.assertEqual(alert.threat_type, "DDoS Attack")
        self.assertEqual(len(self.manager.alerts), 1)
        self.assertEqual(self.manager.alert_stats["total"], 1)
        self.assertEqual(self.manager.alert_stats["active"], 1)
    
    def test_acknowledge_alert(self):
        """Test alert acknowledgement via manager"""
        alert = self.manager.create_alert(self.threat_samples[0])
        result = self.manager.acknowledge_alert(alert.alert_id, "ADMIN")
        
        self.assertTrue(result)
        self.assertEqual(alert.status, "ACKNOWLEDGED")
        self.assertEqual(self.manager.alert_stats["active"], 0)
        self.assertEqual(self.manager.alert_stats["acknowledged"], 1)
    
    def test_resolve_alert(self):
        """Test alert resolution via manager"""
        alert = self.manager.create_alert(self.threat_samples[0])
        self.manager.acknowledge_alert(alert.alert_id)
        result = self.manager.resolve_alert(alert.alert_id)
        
        self.assertTrue(result)
        self.assertEqual(alert.status, "RESOLVED")
        self.assertEqual(self.manager.alert_stats["resolved"], 1)
    
    def test_get_active_alerts(self):
        """Test retrieving active alerts"""
        for threat in self.threat_samples:
            self.manager.create_alert(threat)
        
        active = self.manager.get_active_alerts()
        self.assertEqual(len(active), 3)
    
    def test_get_alerts_by_severity(self):
        """Test filtering alerts by severity"""
        for threat in self.threat_samples:
            self.manager.create_alert(threat)
        
        critical = self.manager.get_alerts_by_severity("CRITICAL")
        self.assertEqual(len(critical), 1)
        
        high = self.manager.get_alerts_by_severity("HIGH")
        self.assertEqual(len(high), 1)
    
    def test_get_alerts_by_device(self):
        """Test filtering alerts by device"""
        for threat in self.threat_samples:
            self.manager.create_alert(threat)
        
        device_alerts = self.manager.get_alerts_by_device("device_001")
        self.assertEqual(len(device_alerts), 1)
    
    def test_get_alerts_by_ip(self):
        """Test filtering alerts by IP"""
        for threat in self.threat_samples:
            self.manager.create_alert(threat)
        
        ip_alerts = self.manager.get_alerts_by_ip("192.168.1.100")
        self.assertEqual(len(ip_alerts), 1)
    
    def test_get_alert_by_id(self):
        """Test retrieving specific alert by ID"""
        alert = self.manager.create_alert(self.threat_samples[0])
        retrieved = self.manager.get_alert_by_id(alert.alert_id)
        
        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved.alert_id, alert.alert_id)
    
    def test_get_statistics(self):
        """Test alert statistics"""
        for threat in self.threat_samples:
            self.manager.create_alert(threat)
        
        stats = self.manager.get_statistics()
        
        self.assertEqual(stats["total_alerts"], 3)
        self.assertEqual(stats["active_alerts"], 3)
        self.assertEqual(stats["severity_breakdown"]["CRITICAL"], 1)
        self.assertEqual(stats["severity_breakdown"]["HIGH"], 1)
        self.assertEqual(stats["severity_breakdown"]["MEDIUM"], 1)
    
    def test_get_recent_alerts(self):
        """Test retrieving recent alerts"""
        for threat in self.threat_samples:
            self.manager.create_alert(threat)
        
        recent = self.manager.get_recent_alerts(2)
        self.assertEqual(len(recent), 2)
    
    def test_max_alerts_capacity(self):
        """Test alert capacity limit"""
        small_manager = AlertManager(max_alerts=2)
        
        for threat in self.threat_samples:
            small_manager.create_alert(threat)
        
        # Should only keep last 2 due to max_alerts limit
        self.assertEqual(len(small_manager.alerts), 2)
    
    def test_clear_resolved_alerts(self):
        """Test clearing resolved alerts"""
        for threat in self.threat_samples:
            alert = self.manager.create_alert(threat)
            alert.resolve()
        
        removed = self.manager.clear_resolved_alerts()
        self.assertEqual(removed, 3)
        self.assertEqual(len(self.manager.alerts), 0)
    
    def test_get_threat_timeline(self):
        """Test threat timeline generation"""
        for threat in self.threat_samples:
            self.manager.create_alert(threat)
        
        timeline = self.manager.get_threat_timeline()
        
        self.assertEqual(len(timeline), 3)
        self.assertIn("time", timeline[0])
        self.assertIn("threat", timeline[0])
        self.assertIn("severity", timeline[0])


if __name__ == "__main__":
    unittest.main()
