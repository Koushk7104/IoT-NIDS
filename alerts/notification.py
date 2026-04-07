"""
Notification Center Module
Handles alerts and notifications for critical security events
"""

from datetime import datetime
from typing import List, Dict, Callable


class NotificationCenter:
    """Manages notifications for critical security events"""
    
    def __init__(self):
        self.subscribers: Dict[str, List[Callable]] = {
            "CRITICAL": [],
            "HIGH": [],
            "MEDIUM": [],
            "LOW": [],
            "ALL": []
        }
        self.notification_history: List[Dict] = []
        self.muted_threats: List[str] = []
    
    def subscribe(self, severity: str, callback: Callable) -> bool:
        """
        Subscribe to notifications for a specific severity level
        
        Args:
            severity: CRITICAL, HIGH, MEDIUM, LOW, or ALL
            callback: Function to call when notification occurs
        
        Returns:
            True if subscription successful
        """
        if severity in self.subscribers:
            self.subscribers[severity].append(callback)
            return True
        return False
    
    def unsubscribe(self, severity: str, callback: Callable) -> bool:
        """Unsubscribe from notifications"""
        if severity in self.subscribers and callback in self.subscribers[severity]:
            self.subscribers[severity].remove(callback)
            return True
        return False
    
    def notify(self, alert_dict: Dict) -> None:
        """
        Send notification to all subscribers for this severity level
        
        Args:
            alert_dict: Alert dictionary containing threat information
        """
        severity = alert_dict.get("severity")
        threat_type = alert_dict.get("threat_type")
        
        # Skip if threat is muted
        if threat_type in self.muted_threats:
            return
        
        # Store in history
        notification_record = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "severity": severity,
            "threat_type": threat_type,
            "source_ip": alert_dict.get("source_ip"),
            "device_id": alert_dict.get("device_id")
        }
        self.notification_history.append(notification_record)
        
        # Notify severity-specific subscribers
        if severity in self.subscribers:
            for callback in self.subscribers[severity]:
                try:
                    callback(alert_dict)
                except Exception as e:
                    print(f"[ERROR] Notification callback failed: {e}")
        
        # Notify ALL subscribers
        for callback in self.subscribers["ALL"]:
            try:
                callback(alert_dict)
            except Exception as e:
                print(f"[ERROR] Notification callback failed: {e}")
    
    def mute_threat_type(self, threat_type: str) -> None:
        """Temporarily mute notifications for a specific threat type"""
        if threat_type not in self.muted_threats:
            self.muted_threats.append(threat_type)
    
    def unmute_threat_type(self, threat_type: str) -> None:
        """Unmute notifications for a specific threat type"""
        if threat_type in self.muted_threats:
            self.muted_threats.remove(threat_type)
    
    def get_subscriber_count(self, severity: str = None) -> int:
        """Get number of subscribers for a severity level or all"""
        if severity:
            return len(self.subscribers.get(severity, []))
        return sum(len(subs) for subs in self.subscribers.values())
    
    def get_notification_history(self, count: int = 50) -> List[Dict]:
        """Get N most recent notifications"""
        return self.notification_history[-count:] if self.notification_history else []
    
    def get_notification_stats(self) -> Dict:
        """Get statistics about notifications"""
        severity_counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
        threat_types = {}
        
        for notification in self.notification_history:
            severity = notification.get("severity")
            threat_type = notification.get("threat_type")
            
            if severity in severity_counts:
                severity_counts[severity] += 1
            
            threat_types[threat_type] = threat_types.get(threat_type, 0) + 1
        
        return {
            "total_notifications": len(self.notification_history),
            "severity_breakdown": severity_counts,
            "threat_type_breakdown": threat_types,
            "muted_threats": self.muted_threats.copy(),
            "active_subscribers": self.get_subscriber_count()
        }
    
    def clear_history(self) -> int:
        """Clear notification history and return count of cleared items"""
        count = len(self.notification_history)
        self.notification_history = []
        return count


# Common notification handlers

def critical_alert_handler(alert_dict: Dict) -> None:
    """Handler for critical alerts - sends prominent notification"""
    print(f"\n{'='*70}")
    print(f"🚨 CRITICAL ALERT 🚨")
    print(f"{'='*70}")
    print(f"Threat Type: {alert_dict['threat_type']}")
    print(f"Severity: {alert_dict['severity']}")
    print(f"Source IP: {alert_dict['source_ip']}")
    print(f"Device ID: {alert_dict['device_id']}")
    print(f"Description: {alert_dict['description']}")
    print(f"Timestamp: {alert_dict['timestamp']}")
    print(f"{'='*70}\n")


def high_alert_handler(alert_dict: Dict) -> None:
    """Handler for high severity alerts"""
    print(f"\n[⚠️  HIGH ALERT] {alert_dict['threat_type']}")
    print(f"   Source: {alert_dict['source_ip']} | Device: {alert_dict['device_id']}")
    print(f"   Details: {alert_dict['description']}\n")


def standard_alert_handler(alert_dict: Dict) -> None:
    """Handler for standard alerts - logs to console"""
    severity = alert_dict['severity']
    print(f"[{severity}] {alert_dict['threat_type']} detected from {alert_dict['source_ip']}")
