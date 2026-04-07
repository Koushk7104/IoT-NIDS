"""
Test suite for Notification Center Module
Tests notification routing and subscriber management
"""

import unittest
from alerts.notification import NotificationCenter


class TestNotificationCenter(unittest.TestCase):
    """Test cases for NotificationCenter class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.notification_center = NotificationCenter()
        self.alert_sample = {
            "threat_type": "DDoS Attack",
            "severity": "CRITICAL",
            "source_ip": "192.168.1.100",
            "device_id": "device_001",
            "description": "High packet volume"
        }
        self.call_log = []
    
    def callback_handler(self, alert_dict):
        """Callback handler for notifications"""
        self.call_log.append(alert_dict)
    
    def test_subscribe_to_severity(self):
        """Test subscribing to severity level"""
        result = self.notification_center.subscribe("CRITICAL", self.callback_handler)
        self.assertTrue(result)
        self.assertEqual(len(self.notification_center.subscribers["CRITICAL"]), 1)
    
    def test_subscribe_invalid_severity(self):
        """Test subscribing to invalid severity"""
        result = self.notification_center.subscribe("INVALID", self.callback_handler)
        self.assertFalse(result)
    
    def test_unsubscribe(self):
        """Test unsubscribing from notifications"""
        self.notification_center.subscribe("CRITICAL", self.callback_handler)
        result = self.notification_center.unsubscribe("CRITICAL", self.callback_handler)
        
        self.assertTrue(result)
        self.assertEqual(len(self.notification_center.subscribers["CRITICAL"]), 0)
    
    def test_notify_critical_alert(self):
        """Test notification for critical alert"""
        self.notification_center.subscribe("CRITICAL", self.callback_handler)
        self.notification_center.notify(self.alert_sample)
        
        self.assertEqual(len(self.call_log), 1)
        self.assertEqual(self.call_log[0]["threat_type"], "DDoS Attack")
    
    def test_notify_all_subscribers(self):
        """Test notification to ALL subscribers"""
        self.notification_center.subscribe("ALL", self.callback_handler)
        self.notification_center.notify(self.alert_sample)
        
        self.assertEqual(len(self.call_log), 1)
    
    def test_notify_respects_severity_filter(self):
        """Test that notifications only go to subscribed severity"""
        self.notification_center.subscribe("HIGH", self.callback_handler)
        self.notification_center.notify(self.alert_sample)
        
        # Should not trigger callback because severity is CRITICAL, not HIGH
        self.assertEqual(len(self.call_log), 0)
    
    def test_mute_threat_type(self):
        """Test muting threat type"""
        self.notification_center.subscribe("CRITICAL", self.callback_handler)
        self.notification_center.mute_threat_type("DDoS Attack")
        self.notification_center.notify(self.alert_sample)
        
        # Should not trigger because threat is muted
        self.assertEqual(len(self.call_log), 0)
    
    def test_unmute_threat_type(self):
        """Test unmuting threat type"""
        self.notification_center.subscribe("CRITICAL", self.callback_handler)
        self.notification_center.mute_threat_type("DDoS Attack")
        self.notification_center.unmute_threat_type("DDoS Attack")
        self.notification_center.notify(self.alert_sample)
        
        # Should trigger because threat is unmuted
        self.assertEqual(len(self.call_log), 1)
    
    def test_get_subscriber_count(self):
        """Test getting subscriber count"""
        self.notification_center.subscribe("CRITICAL", self.callback_handler)
        self.notification_center.subscribe("HIGH", self.callback_handler)
        
        critical_count = self.notification_center.get_subscriber_count("CRITICAL")
        total_count = self.notification_center.get_subscriber_count()
        
        self.assertEqual(critical_count, 1)
        self.assertGreater(total_count, 0)
    
    def test_get_notification_history(self):
        """Test retrieving notification history"""
        self.notification_center.subscribe("CRITICAL", self.callback_handler)
        
        for i in range(5):
            self.notification_center.notify(self.alert_sample)
        
        history = self.notification_center.get_notification_history(3)
        self.assertEqual(len(history), 3)
    
    def test_get_notification_stats(self):
        """Test notification statistics"""
        self.notification_center.subscribe("CRITICAL", self.callback_handler)
        
        for i in range(3):
            self.notification_center.notify(self.alert_sample)
        
        stats = self.notification_center.get_notification_stats()
        
        self.assertEqual(stats["total_notifications"], 3)
        self.assertEqual(stats["severity_breakdown"]["CRITICAL"], 3)
        self.assertIn("DDoS Attack", stats["threat_type_breakdown"])
    
    def test_clear_history(self):
        """Test clearing notification history"""
        self.notification_center.subscribe("CRITICAL", self.callback_handler)
        
        for i in range(5):
            self.notification_center.notify(self.alert_sample)
        
        cleared = self.notification_center.clear_history()
        
        self.assertEqual(cleared, 5)
        self.assertEqual(len(self.notification_center.notification_history), 0)


if __name__ == "__main__":
    unittest.main()
