"""
Alert Manager Module
Manages threat detection alerts and tracks alert history
"""

from datetime import datetime
from enum import Enum
from typing import List, Dict, Optional


class AlertSeverity(Enum):
    """Alert severity levels"""
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class Alert:
    """Represents a security alert"""
    
    def __init__(self, threat_type: str, severity: str, source_ip: str, 
                 device_id: str, description: str, timestamp: str):
        self.alert_id = self._generate_id()
        self.threat_type = threat_type
        self.severity = severity
        self.source_ip = source_ip
        self.device_id = device_id
        self.description = description
        self.timestamp = timestamp
        self.alert_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.status = "ACTIVE"  # ACTIVE, ACKNOWLEDGED, RESOLVED
        self.acknowledged_by = None
        self.resolved_at = None
        
    def _generate_id(self) -> str:
        """Generate unique alert ID"""
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S%f")
        return f"ALERT-{timestamp}"
    
    def acknowledge(self, admin_id: str = "SYSTEM") -> None:
        """Acknowledge an alert"""
        self.status = "ACKNOWLEDGED"
        self.acknowledged_by = admin_id
        
    def resolve(self) -> None:
        """Mark alert as resolved"""
        self.status = "RESOLVED"
        self.resolved_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
    def to_dict(self) -> Dict:
        """Convert alert to dictionary"""
        return {
            "alert_id": self.alert_id,
            "threat_type": self.threat_type,
            "severity": self.severity,
            "source_ip": self.source_ip,
            "device_id": self.device_id,
            "description": self.description,
            "timestamp": self.timestamp,
            "alert_time": self.alert_time,
            "status": self.status,
            "acknowledged_by": self.acknowledged_by,
            "resolved_at": self.resolved_at
        }


class AlertManager:
    """Manages all security alerts"""
    
    def __init__(self, max_alerts: int = 1000):
        self.alerts: List[Alert] = []
        self.max_alerts = max_alerts
        self.alert_stats = {
            "total": 0,
            "active": 0,
            "acknowledged": 0,
            "resolved": 0
        }
        self.severity_count = {
            "CRITICAL": 0,
            "HIGH": 0,
            "MEDIUM": 0,
            "LOW": 0
        }
        
    def create_alert(self, threat_dict: Dict) -> Alert:
        """Create an alert from detected threat"""
        alert = Alert(
            threat_type=threat_dict["threat_type"],
            severity=threat_dict["severity"],
            source_ip=threat_dict["source_ip"],
            device_id=threat_dict["device_id"],
            description=threat_dict["description"],
            timestamp=threat_dict["timestamp"]
        )
        
        self.alerts.append(alert)
        self._update_stats(alert)
        
        # Remove oldest alerts if exceeding max
        if len(self.alerts) > self.max_alerts:
            self.alerts.pop(0)
            
        return alert
    
    def _update_stats(self, alert: Alert) -> None:
        """Update alert statistics"""
        self.alert_stats["total"] += 1
        self.alert_stats["active"] += 1
        self.severity_count[alert.severity] += 1
        
    def acknowledge_alert(self, alert_id: str, admin_id: str = "SYSTEM") -> bool:
        """Acknowledge an alert"""
        for alert in self.alerts:
            if alert.alert_id == alert_id:
                if alert.status == "ACTIVE":
                    alert.acknowledge(admin_id)
                    self.alert_stats["active"] -= 1
                    self.alert_stats["acknowledged"] += 1
                    return True
        return False
    
    def resolve_alert(self, alert_id: str) -> bool:
        """Resolve an alert"""
        for alert in self.alerts:
            if alert.alert_id == alert_id:
                if alert.status in ["ACTIVE", "ACKNOWLEDGED"]:
                    if alert.status == "ACTIVE":
                        self.alert_stats["active"] -= 1
                    elif alert.status == "ACKNOWLEDGED":
                        self.alert_stats["acknowledged"] -= 1
                    alert.resolve()
                    self.alert_stats["resolved"] += 1
                    return True
        return False
    
    def get_active_alerts(self) -> List[Alert]:
        """Get all active alerts"""
        return [a for a in self.alerts if a.status == "ACTIVE"]
    
    def get_alerts_by_severity(self, severity: str) -> List[Alert]:
        """Get alerts filtered by severity"""
        return [a for a in self.alerts if a.severity == severity]
    
    def get_alerts_by_device(self, device_id: str) -> List[Alert]:
        """Get all alerts for a specific device"""
        return [a for a in self.alerts if a.device_id == device_id]
    
    def get_alerts_by_ip(self, source_ip: str) -> List[Alert]:
        """Get all alerts from a specific IP"""
        return [a for a in self.alerts if a.source_ip == source_ip]
    
    def get_alert_by_id(self, alert_id: str) -> Optional[Alert]:
        """Get a specific alert by ID"""
        for alert in self.alerts:
            if alert.alert_id == alert_id:
                return alert
        return None
    
    def get_statistics(self) -> Dict:
        """Get alert statistics"""
        return {
            "total_alerts": self.alert_stats["total"],
            "active_alerts": self.alert_stats["active"],
            "acknowledged_alerts": self.alert_stats["acknowledged"],
            "resolved_alerts": self.alert_stats["resolved"],
            "severity_breakdown": self.severity_count.copy(),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    
    def get_recent_alerts(self, count: int = 10) -> List[Alert]:
        """Get N most recent alerts"""
        return self.alerts[-count:] if self.alerts else []
    
    def clear_resolved_alerts(self) -> int:
        """Remove all resolved alerts and return count"""
        initial_count = len(self.alerts)
        self.alerts = [a for a in self.alerts if a.status != "RESOLVED"]
        removed = initial_count - len(self.alerts)
        return removed
    
    def get_threat_timeline(self) -> List[Dict]:
        """Get timeline of all threats in chronological order"""
        timeline = []
        for alert in sorted(self.alerts, key=lambda a: a.alert_time):
            timeline.append({
                "time": alert.alert_time,
                "threat": alert.threat_type,
                "severity": alert.severity,
                "source": alert.source_ip,
                "status": alert.status
            })
        return timeline
