# Module 4: Alerts and Logging System

## 📋 Overview

Module 4 provides a comprehensive alerts and logging system for the Network Security Monitoring System. It consists of three main components that work together to detect, manage, and track security threats.

### Components

1. **AlertManager** - Manages security alerts with lifecycle tracking
2. **SystemLogger** - Comprehensive event logging system
3. **NotificationCenter** - Real-time notification routing for critical events

---

## 🚨 Alert Manager (`alert_manager.py`)

### Features

- **Alert Creation**: Convert detected threats into manageable alerts
- **Alert Lifecycle**: Track alerts through ACTIVE → ACKNOWLEDGED → RESOLVED states
- **Alert Filtering**: Search alerts by severity, device, IP address, or threat type
- **Statistics**: Generate real-time alert statistics and metrics
- **Alert Capacity**: Configurable limit with automatic cleanup

### Alert Severity Levels

```
CRITICAL  - Highest priority (e.g., DDoS attacks, brute force)
HIGH      - High priority (e.g., unauthorized devices, anomalies)
MEDIUM    - Medium priority (e.g., port scans, suspicious activity)
LOW       - Informational alerts
```

### Usage Example

```python
from alerts.alert_manager import AlertManager

# Initialize
alert_manager = AlertManager(max_alerts=1000)

# Create alert from threat
threat = {
    "threat_type": "DDoS Attack",
    "severity": "CRITICAL",
    "source_ip": "192.168.1.100",
    "device_id": "device_001",
    "description": "High packet volume detected",
    "timestamp": "2026-04-06 10:30:00"
}

alert = alert_manager.create_alert(threat)

# Manage alerts
alert_manager.acknowledge_alert(alert.alert_id, "ADMIN_1")
alert_manager.resolve_alert(alert.alert_id)

# Query alerts
active_alerts = alert_manager.get_active_alerts()
critical_alerts = alert_manager.get_alerts_by_severity("CRITICAL")
device_alerts = alert_manager.get_alerts_by_device("device_001")

# Get statistics
stats = alert_manager.get_statistics()
print(f"Active Alerts: {stats['active_alerts']}")
print(f"Critical Count: {stats['severity_breakdown']['CRITICAL']}")
```

### Key Methods

| Method | Description |
|--------|-------------|
| `create_alert(threat_dict)` | Create alert from threat data |
| `acknowledge_alert(alert_id, admin_id)` | Mark alert as acknowledged |
| `resolve_alert(alert_id)` | Mark alert as resolved |
| `get_active_alerts()` | Get all active alerts |
| `get_alerts_by_severity(severity)` | Filter by severity |
| `get_alerts_by_device(device_id)` | Filter by device |
| `get_alerts_by_ip(source_ip)` | Filter by source IP |
| `get_statistics()` | Get alert metrics |
| `get_recent_alerts(count)` | Get N most recent alerts |
| `clear_resolved_alerts()` | Delete resolved alerts |
| `get_threat_timeline()` | Get chronological threat list |

---

## 📝 System Logger (`logger.py`)

### Features

- **Multi-category Logging**: Events, threats, alerts, traffic, devices, system, errors
- **Persistent Storage**: Logs saved to disk with date/hour organization
- **Session Tracking**: Track monitoring session events
- **Event Search**: Search logs for keywords
- **Formatted Output**: Structured log messages with timestamps

### Log Files Generated

```
logs/
├── events_YYYY-MM-DD_HH.log       # General system events
├── threats_YYYY-MM-DD_HH.log      # Security threat detections
├── alerts_YYYY-MM-DD_HH.log       # Alert management actions
├── analysis_YYYY-MM-DD_HH.log     # Traffic analysis results
├── devices_YYYY-MM-DD_HH.log      # Device activity
├── system_YYYY-MM-DD_HH.log       # System status
└── errors_YYYY-MM-DD_HH.log       # Error log
```

### Usage Example

```python
from alerts.logger import SystemLogger

# Initialize
logger = SystemLogger(log_directory="logs")

# Log events
logger.log_event("STARTUP", "System started", severity="INFO")

# Log threat detection
threat = {...}
logger.log_threat_detection(threat)

# Log alert actions
logger.log_alert_action("acknowledged", "ALERT-12345", {"admin": "ADMIN_1"})

# Log traffic analysis
logger.log_traffic_analysis(packets_analyzed=100, threats_found=5, duration=2.34)

# Log device activity
logger.log_device_activity(
    device_id="camera_01",
    device_type="Smart Camera",
    ip_address="192.168.1.10",
    activity="motion detected"
)

# Query logs
recent_events = logger.get_recent_events(20)
summary = logger.get_session_summary()

# Search logs
matches = logger.search_logs("DDoS", log_type="threats")
```

### Log Message Format

```
[TIMESTAMP] [LEVEL] Message | key1=value1 | key2=value2
[2026-04-06 10:30:45.123] [THREAT] THREAT DETECTED | threat_type=DDoS | severity=CRITICAL
```

---

## 🔔 Notification Center (`notification.py`)

### Features

- **Severity-based Routing**: Route notifications based on threat severity
- **Callback Subscribers**: Multiple handlers for different severity levels
- **Threat Muting**: Temporarily suppress notifications for specific threats
- **History Tracking**: Track all notifications sent
- **Statistics**: Notification metrics and breakdowns

### Notification Handlers

The module includes pre-built handlers:

```python
# Critical alerts - prominent display
critical_alert_handler(alert_dict)

# High severity alerts
high_alert_handler(alert_dict)

# Standard alerts
standard_alert_handler(alert_dict)
```

### Usage Example

```python
from alerts.notification import (
    NotificationCenter, 
    critical_alert_handler,
    high_alert_handler
)

# Initialize
notification_center = NotificationCenter()

# Subscribe to notifications
notification_center.subscribe("CRITICAL", critical_alert_handler)
notification_center.subscribe("HIGH", high_alert_handler)
notification_center.subscribe("ALL", my_custom_handler)

# Send notifications
alert = {"threat_type": "DDoS", "severity": "CRITICAL", ...}
notification_center.notify(alert)

# Manage notifications
notification_center.mute_threat_type("Port Scan")
notification_center.unmute_threat_type("Port Scan")

# Get statistics
stats = notification_center.get_notification_stats()
history = notification_center.get_notification_history(50)
```

### Custom Notification Handler

```python
def my_email_handler(alert_dict):
    send_email_alert(alert_dict)

def my_slack_handler(alert_dict):
    send_slack_message(alert_dict)

notification_center.subscribe("CRITICAL", my_email_handler)
notification_center.subscribe("HIGH", my_slack_handler)
```

---

## 🔗 Integration with Main System

### Complete Workflow

```python
from detector.intrusion_detector import IntrusionDetector
from network.traffic_simulator import NetworkTrafficSimulator
from alerts.alert_manager import AlertManager
from alerts.logger import SystemLogger
from alerts.notification import NotificationCenter, critical_alert_handler

# 1. Initialize all components
detector = IntrusionDetector()
traffic_sim = NetworkTrafficSimulator()
alert_manager = AlertManager()
logger = SystemLogger()
notification_center = NotificationCenter()

# 2. Configure notifications
notification_center.subscribe("CRITICAL", critical_alert_handler)

# 3. Log startup
logger.log_system_info("Monitoring started", {"status": "active"})

# 4. Simulate and analyze traffic
traffic_log = traffic_sim.simulate_normal_traffic()
threats = detector.analyze_traffic(traffic_log)

# 5. Create alerts and log events
for threat in threats:
    alert = alert_manager.create_alert(threat)
    logger.log_threat_detection(threat)
    notification_center.notify(threat)

# 6. Generate reports
stats = alert_manager.get_statistics()
summary = logger.get_session_summary()
print(f"Total alerts: {stats['total_alerts']}")
```

---

## 📊 Running Tests

### Test Alert Manager

```bash
python -m unittest test_alerts.TestAlert -v
python -m unittest test_alerts.TestAlertManager -v
```

### Test Logger

```bash
python -m unittest test_alerts_logger.TestSystemLogger -v
```

### Test Notifications

```bash
python -m unittest test_alerts_notifications.TestNotificationCenter -v
```

### Run All Tests

```bash
python -m unittest discover -p "test_alerts*.py" -v
```

---

## 🚀 Examples

### Example 1: Basic Alert Management

See [integration_example.py](integration_example.py) for a complete example showing:
- Traffic simulation
- Threat detection
- Alert creation and management
- Comprehensive reporting

Run with:
```bash
python integration_example.py
```

### Example 2: Main Application

See [main.py](main.py) for the production monitoring system that:
- Runs continuous traffic analysis
- Detects and manages threats
- Displays real-time statistics
- Generates session reports

Run with:
```bash
python main.py
```

---

## 📈 Statistics and Reporting

### Alert Statistics

```python
stats = alert_manager.get_statistics()
# Returns:
{
    'total_alerts': 5,
    'active_alerts': 2,
    'acknowledged_alerts': 2,
    'resolved_alerts': 1,
    'severity_breakdown': {
        'CRITICAL': 1,
        'HIGH': 2,
        'MEDIUM': 2,
        'LOW': 0
    },
    'timestamp': '2026-04-06 10:30:00'
}
```

### Notification Statistics

```python
notif_stats = notification_center.get_notification_stats()
# Returns:
{
    'total_notifications': 5,
    'severity_breakdown': {'CRITICAL': 1, 'HIGH': 2, ...},
    'threat_type_breakdown': {'DDoS Attack': 2, 'Port Scan': 1, ...},
    'muted_threats': ['Threat_A'],
    'active_subscribers': 3
}
```

### Session Summary

```python
session = logger.get_session_summary()
# Returns:
{
    'session_start': '2026-04-06 10:30:00',
    'session_duration': '2026-04-06 10:35:00',
    'total_events': 15,
    'severity_breakdown': {'INFO': 10, 'WARNING': 3, 'ERROR': 2},
    'event_type_breakdown': {'THREAT': 5, 'DEVICE': 4, ...}
}
```

---

## 📋 Class Hierarchy

```
AlertManager
├── Alert (managed items)
├── AlertSeverity (enum)
└── Statistics tracking

SystemLogger
├── Log file management
├── Event tracking
└── Session management

NotificationCenter
├── Subscriber management
├── Severity routing
├── History tracking
└── Muting capabilities
```

---

## ⚙️ Configuration

### AlertManager Configuration

```python
# Set maximum alert capacity
alert_manager = AlertManager(max_alerts=5000)
```

### SystemLogger Configuration

```python
# Set custom log directory
logger = SystemLogger(log_directory="custom_logs")
```

### NotificationCenter Configuration

```python
# Subscribe to specific levels
notification_center.subscribe("CRITICAL", handler1)
notification_center.subscribe("HIGH", handler2)
notification_center.subscribe("ALL", handler3)  # All threats

# Subscribe multiple handlers to same level
notification_center.subscribe("CRITICAL", email_handler)
notification_center.subscribe("CRITICAL", slack_handler)
notification_center.subscribe("CRITICAL", sms_handler)
```

---

## 🔒 Best Practices

1. **Always acknowledge critical alerts** to ensure they're reviewed
2. **Periodically clear resolved alerts** to manage memory
3. **Configure multiple notification handlers** for high-severity threats
4. **Archive old logs** to maintain system performance
5. **Subscribe to critical alerts** with external services (email, Slack, SMS)
6. **Review alert statistics** regularly for threat analysis
7. **Use threat muting** carefully to avoid suppressing real threats
8. **Monitor log file sizes** and implement log rotation

---

## 📞 Support

For issues or questions about Module 4:
1. Check the test files for usage examples
2. Review the docstrings in each module
3. Run the integration example for complete workflow
4. Check the generated log files for debugging

---

## 📄 License

Part of the Network Security Monitoring System (Module 4)
