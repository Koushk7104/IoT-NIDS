"""
System Logger Module
Handles logging of all system events, security incidents, and operations
"""

import os
from datetime import datetime
from typing import Dict, List


class SystemLogger:
    """Comprehensive logging system for the security monitoring network"""
    
    def __init__(self, log_directory: str = "logs"):
        self.log_directory = log_directory
        self.current_date = datetime.now().strftime("%Y-%m-%d")
        self.events_log = []
        self.session_start = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Create logs directory if it doesn't exist
        if not os.path.exists(log_directory):
            os.makedirs(log_directory)
    
    def _get_log_filename(self, log_type: str) -> str:
        """Generate log filename based on type and date"""
        date_str = datetime.now().strftime("%Y-%m-%d")
        hour_str = datetime.now().strftime("%H")
        return os.path.join(self.log_directory, f"{log_type}_{date_str}_{hour_str}.log")
    
    def _format_message(self, level: str, message: str, details: Dict = None) -> str:
        """Format log message with timestamp and details"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
        
        if details:
            details_str = " | ".join([f"{k}={v}" for k, v in details.items()])
            return f"[{timestamp}] [{level}] {message} | {details_str}"
        return f"[{timestamp}] [{level}] {message}"
    
    def log_event(self, event_type: str, message: str, severity: str = "INFO", details: Dict = None) -> None:
        """Log a general system event"""
        formatted_msg = self._format_message(severity, message, details)
        
        # Store in memory
        self.events_log.append({
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type": event_type,
            "severity": severity,
            "message": message,
            "details": details or {}
        })
        
        # Write to file
        try:
            with open(self._get_log_filename("events"), "a") as f:
                f.write(formatted_msg + "\n")
        except Exception as e:
            print(f"[ERROR] Failed to write to events log: {e}")
    
    def log_threat_detection(self, threat_dict: Dict) -> None:
        """Log a detected security threat"""
        message = f"THREAT DETECTED: {threat_dict['threat_type']} (Severity: {threat_dict['severity']})"
        
        details = {
            "threat_type": threat_dict["threat_type"],
            "severity": threat_dict["severity"],
            "source_ip": threat_dict["source_ip"],
            "device_id": threat_dict["device_id"],
            "description": threat_dict["description"]
        }
        
        formatted_msg = self._format_message("THREAT", message, details)
        
        # Write to threat-specific log
        try:
            with open(self._get_log_filename("threats"), "a") as f:
                f.write(formatted_msg + "\n")
        except Exception as e:
            print(f"[ERROR] Failed to write to threats log: {e}")
    
    def log_alert_action(self, action: str, alert_id: str, details: Dict = None) -> None:
        """Log alert management actions (acknowledge, resolve, etc.)"""
        message = f"Alert {action.upper()}: {alert_id}"
        
        if details is None:
            details = {}
        details["alert_id"] = alert_id
        details["action"] = action
        
        formatted_msg = self._format_message("ALERT", message, details)
        
        try:
            with open(self._get_log_filename("alerts"), "a") as f:
                f.write(formatted_msg + "\n")
        except Exception as e:
            print(f"[ERROR] Failed to write to alerts log: {e}")
    
    def log_traffic_analysis(self, packets_analyzed: int, threats_found: int, duration: float = None) -> None:
        """Log traffic analysis results"""
        message = f"Traffic analysis: {packets_analyzed} packets analyzed, {threats_found} threats detected"
        
        details = {
            "packets_analyzed": packets_analyzed,
            "threats_found": threats_found
        }
        
        if duration:
            details["duration_seconds"] = round(duration, 2)
        
        formatted_msg = self._format_message("ANALYSIS", message, details)
        
        try:
            with open(self._get_log_filename("analysis"), "a") as f:
                f.write(formatted_msg + "\n")
        except Exception as e:
            print(f"[ERROR] Failed to write to analysis log: {e}")
    
    def log_device_activity(self, device_id: str, device_type: str, ip_address: str, activity: str) -> None:
        """Log device activity"""
        message = f"Device {device_id} ({device_type}): {activity}"
        
        details = {
            "device_id": device_id,
            "device_type": device_type,
            "ip_address": ip_address,
            "activity": activity
        }
        
        formatted_msg = self._format_message("DEVICE", message, details)
        
        try:
            with open(self._get_log_filename("devices"), "a") as f:
                f.write(formatted_msg + "\n")
        except Exception as e:
            print(f"[ERROR] Failed to write to devices log: {e}")
    
    def log_system_info(self, message: str, info: Dict = None) -> None:
        """Log general system information or status"""
        formatted_msg = self._format_message("INFO", message, info)
        
        try:
            with open(self._get_log_filename("system"), "a") as f:
                f.write(formatted_msg + "\n")
        except Exception as e:
            print(f"[ERROR] Failed to write to system log: {e}")
    
    def log_error(self, error_message: str, error_type: str = "UNKNOWN", details: Dict = None) -> None:
        """Log system errors"""
        formatted_msg = self._format_message("ERROR", error_message, details)
        
        try:
            with open(self._get_log_filename("errors"), "a") as f:
                f.write(formatted_msg + "\n")
        except Exception as e:
            print(f"[ERROR] Failed to write to errors log: {e}")
    
    def get_recent_events(self, count: int = 20) -> List[Dict]:
        """Get N most recent logged events"""
        return self.events_log[-count:] if self.events_log else []
    
    def search_logs(self, keyword: str, log_type: str = "events") -> List[str]:
        """Search for keyword in log file"""
        matches = []
        try:
            log_file = self._get_log_filename(log_type)
            if os.path.exists(log_file):
                with open(log_file, "r") as f:
                    for line in f:
                        if keyword.lower() in line.lower():
                            matches.append(line.rstrip())
        except Exception as e:
            print(f"[ERROR] Failed to search logs: {e}")
        
        return matches
    
    def get_session_summary(self) -> Dict:
        """Get summary of current session"""
        total_events = len(self.events_log)
        
        severity_count = {}
        for event in self.events_log:
            severity = event.get("severity", "UNKNOWN")
            severity_count[severity] = severity_count.get(severity, 0) + 1
        
        event_types = {}
        for event in self.events_log:
            event_type = event.get("type", "UNKNOWN")
            event_types[event_type] = event_types.get(event_type, 0) + 1
        
        return {
            "session_start": self.session_start,
            "session_duration": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "total_events": total_events,
            "severity_breakdown": severity_count,
            "event_type_breakdown": event_types
        }
