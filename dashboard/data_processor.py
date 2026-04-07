"""
Dashboard Data Processor
Collects and processes real-time data from the security monitoring system
"""

import sys
import os
from datetime import datetime, timedelta
from typing import Dict, List

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from alerts.alert_manager import AlertManager
from alerts.logger import SystemLogger


class DashboardDataProcessor:
    """Processes and aggregates data for dashboard visualization"""
    
    def __init__(self, alert_manager: AlertManager, logger: SystemLogger):
        self.alert_manager = alert_manager
        self.logger = logger
    
    def get_alert_summary(self) -> Dict:
        """Get current alert statistics"""
        stats = self.alert_manager.get_statistics()
        
        return {
            "total": stats["total_alerts"],
            "active": stats["active_alerts"],
            "acknowledged": stats["acknowledged_alerts"],
            "resolved": stats["resolved_alerts"],
            "critical": stats["severity_breakdown"]["CRITICAL"],
            "high": stats["severity_breakdown"]["HIGH"],
            "medium": stats["severity_breakdown"]["MEDIUM"],
            "low": stats["severity_breakdown"]["LOW"],
            "timestamp": stats["timestamp"]
        }
    
    def get_alert_details(self, limit: int = 50) -> List[Dict]:
        """Get detailed alert information"""
        alerts = self.alert_manager.get_recent_alerts(limit)
        
        return [
            {
                "id": alert.alert_id,
                "threat": alert.threat_type,
                "severity": alert.severity,
                "source_ip": alert.source_ip,
                "device_id": alert.device_id,
                "description": alert.description,
                "timestamp": alert.timestamp,
                "status": alert.status,
                "time": alert.alert_time
            }
            for alert in alerts
        ]
    
    def get_severity_distribution(self) -> Dict:
        """Get alert severity breakdown for pie chart"""
        stats = self.alert_manager.get_statistics()
        
        return {
            "CRITICAL": stats["severity_breakdown"]["CRITICAL"],
            "HIGH": stats["severity_breakdown"]["HIGH"],
            "MEDIUM": stats["severity_breakdown"]["MEDIUM"],
            "LOW": stats["severity_breakdown"]["LOW"]
        }
    
    def get_threat_breakdown(self) -> Dict[str, int]:
        """Get threat count by type"""
        threat_count = {}
        
        for alert in self.alert_manager.alerts:
            threat = alert.threat_type
            threat_count[threat] = threat_count.get(threat, 0) + 1
        
        return threat_count
    
    def get_source_ip_distribution(self) -> Dict[str, int]:
        """Get threat count by source IP"""
        ip_count = {}
        
        for alert in self.alert_manager.alerts:
            ip = alert.source_ip
            ip_count[ip] = ip_count.get(ip, 0) + 1
        
        return ip_count
    
    def get_device_distribution(self) -> Dict[str, int]:
        """Get alerts by device"""
        device_count = {}
        
        for alert in self.alert_manager.alerts:
            device = alert.device_id
            device_count[device] = device_count.get(device, 0) + 1
        
        return device_count
    
    def get_threat_timeline(self) -> List[Dict]:
        """Get timeline data for trend chart"""
        timeline = self.alert_manager.get_threat_timeline()
        
        return [
            {
                "time": item["time"],
                "threat": item["threat"],
                "severity": item["severity"],
                "source": item["source"]
            }
            for item in timeline
        ]
    
    def get_critical_alerts(self) -> List[Dict]:
        """Get only critical alerts"""
        critical = self.alert_manager.get_alerts_by_severity("CRITICAL")
        
        return [
            {
                "id": alert.alert_id,
                "threat": alert.threat_type,
                "source_ip": alert.source_ip,
                "device_id": alert.device_id,
                "time": alert.alert_time
            }
            for alert in critical
        ]
    
    def get_status_overview(self) -> Dict:
        """Get system status overview"""
        total_alerts = len(self.alert_manager.alerts)
        active_alerts = len(self.alert_manager.get_active_alerts())
        critical_alerts = len(self.alert_manager.get_alerts_by_severity("CRITICAL"))
        
        threat_types = set()
        source_ips = set()
        devices = set()
        
        for alert in self.alert_manager.alerts:
            threat_types.add(alert.threat_type)
            source_ips.add(alert.source_ip)
            devices.add(alert.device_id)
        
        return {
            "total_alerts": total_alerts,
            "active_alerts": active_alerts,
            "critical_alerts": critical_alerts,
            "unique_threats": len(threat_types),
            "unique_sources": len(source_ips),
            "monitored_devices": len(devices),
            "system_status": "Normal" if critical_alerts == 0 else "🚨 CRITICAL",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    
    def get_alert_status_breakdown(self) -> Dict:
        """Get alerts breakdown by status"""
        status_count = {
            "ACTIVE": 0,
            "ACKNOWLEDGED": 0,
            "RESOLVED": 0
        }
        
        for alert in self.alert_manager.alerts:
            status_count[alert.status] += 1
        
        return status_count
    
    def export_report(self) -> Dict:
        """Generate complete report for export"""
        return {
            "summary": self.get_status_overview(),
            "alerts": self.get_alert_summary(),
            "severity_dist": self.get_severity_distribution(),
            "threat_breakdown": self.get_threat_breakdown(),
            "source_ips": self.get_source_ip_distribution(),
            "devices": self.get_device_distribution(),
            "timeline": self.get_threat_timeline(),
            "critical_alerts": self.get_critical_alerts(),
            "timestamp": datetime.now().isoformat()
        }
