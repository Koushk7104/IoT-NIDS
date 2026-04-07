"""
Test suite for System Logger Module
Tests logging functionality and file operations
"""

import unittest
import os
import shutil
from datetime import datetime
from alerts.logger import SystemLogger


class TestSystemLogger(unittest.TestCase):
    """Test cases for SystemLogger class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_log_dir = "test_logs"
        self.logger = SystemLogger(log_directory=self.test_log_dir)
    
    def tearDown(self):
        """Clean up test files"""
        if os.path.exists(self.test_log_dir):
            shutil.rmtree(self.test_log_dir)
    
    def test_logger_initialization(self):
        """Test logger initialization"""
        self.assertTrue(os.path.exists(self.test_log_dir))
        self.assertIsNotNone(self.logger.session_start)
        self.assertEqual(len(self.logger.events_log), 0)
    
    def test_log_event(self):
        """Test general event logging"""
        self.logger.log_event(
            event_type="TEST",
            message="Test event",
            severity="INFO"
        )
        
        self.assertEqual(len(self.logger.events_log), 1)
        event = self.logger.events_log[0]
        self.assertEqual(event["type"], "TEST")
        self.assertEqual(event["message"], "Test event")
    
    def test_log_thread_detection(self):
        """Test threat detection logging"""
        threat = {
            "threat_type": "DDoS Attack",
            "severity": "CRITICAL",
            "source_ip": "192.168.1.100",
            "device_id": "device_001",
            "description": "High packet volume"
        }
        
        self.logger.log_threat_detection(threat)
        
        # Check that log file was created
        log_files = os.listdir(self.test_log_dir)
        self.assertTrue(any("threats" in f for f in log_files))
    
    def test_log_alert_action(self):
        """Test alert action logging"""
        self.logger.log_alert_action(
            action="acknowledge",
            alert_id="ALERT-12345",
            details={"admin": "ADMIN_1"}
        )
        
        log_files = os.listdir(self.test_log_dir)
        self.assertTrue(any("alerts" in f for f in log_files))
    
    def test_log_traffic_analysis(self):
        """Test traffic analysis logging"""
        self.logger.log_traffic_analysis(
            packets_analyzed=100,
            threats_found=5,
            duration=2.34
        )
        
        log_files = os.listdir(self.test_log_dir)
        self.assertTrue(any("analysis" in f for f in log_files))
    
    def test_log_device_activity(self):
        """Test device activity logging"""
        self.logger.log_device_activity(
            device_id="camera_01",
            device_type="Smart Camera",
            ip_address="192.168.1.10",
            activity="motion detected"
        )
        
        log_files = os.listdir(self.test_log_dir)
        self.assertTrue(any("devices" in f for f in log_files))
    
    def test_log_system_info(self):
        """Test system information logging"""
        self.logger.log_system_info(
            message="System started",
            info={"version": "1.0", "status": "active"}
        )
        
        log_files = os.listdir(self.test_log_dir)
        self.assertTrue(any("system" in f for f in log_files))
    
    def test_log_error(self):
        """Test error logging"""
        self.logger.log_error(
            error_message="Connection timeout",
            error_type="TIMEOUT"
        )
        
        log_files = os.listdir(self.test_log_dir)
        self.assertTrue(any("errors" in f for f in log_files))
    
    def test_get_recent_events(self):
        """Test retrieving recent events"""
        for i in range(5):
            self.logger.log_event(
                event_type="TEST",
                message=f"Test event {i}",
                severity="INFO"
            )
        
        recent = self.logger.get_recent_events(3)
        self.assertEqual(len(recent), 3)
    
    def test_search_logs(self):
        """Test log file searching"""
        self.logger.log_event(
            event_type="TEST",
            message="Searching for this",
            severity="INFO"
        )
        
        matches = self.logger.search_logs("Searching", log_type="events")
        self.assertGreater(len(matches), 0)
    
    def test_get_session_summary(self):
        """Test session summary generation"""
        # Log multiple events
        self.logger.log_event("TYPE1", "Message 1", "INFO")
        self.logger.log_event("TYPE2", "Message 2", "WARNING")
        self.logger.log_event("TYPE1", "Message 3", "ERROR")
        
        summary = self.logger.get_session_summary()
        
        self.assertEqual(summary["total_events"], 3)
        self.assertIn("INFO", summary["severity_breakdown"])
        self.assertIn("TYPE1", summary["event_type_breakdown"])


if __name__ == "__main__":
    unittest.main()
