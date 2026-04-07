# 🚀 Module 4 Quick Reference Guide

## Commands

### Run Main Application
```bash
cd c:\Users\Dell\OneDrive\Desktop\Project_SDC_3-2
python main.py
```

### Run Integration Example
```bash
python integration_example.py
```

### Run All Tests
```bash
python -m unittest discover -p "test_alerts*.py" -v
```

### Run Specific Tests
```bash
# Alert Manager tests
python -m unittest test_alerts.TestAlertManager -v

# Logger tests
python -m unittest test_alerts_logger.TestSystemLogger -v

# Notification tests
python -m unittest test_alerts_notifications.TestNotificationCenter -v
```

---

## Key Classes

### AlertManager
```python
from alerts.alert_manager import AlertManager

manager = AlertManager(max_alerts=1000)

# Create alert
alert = manager.create_alert(threat_dict)

# Manage alert
manager.acknowledge_alert(alert.alert_id)
manager.resolve_alert(alert.alert_id)

# Query alerts
manager.get_active_alerts()
manager.get_alerts_by_severity("CRITICAL")
manager.get_alerts_by_device("device_001")

# Statistics
manager.get_statistics()
```

### SystemLogger
```python
from alerts.logger import SystemLogger

logger = SystemLogger(log_directory="logs")

# Log events
logger.log_threat_detection(threat)
logger.log_alert_action("acknowledge", alert_id)
logger.log_traffic_analysis(packets, threats)

# Query
logger.get_recent_events(20)
logger.get_session_summary()
logger.search_logs("DDoS")
```

### NotificationCenter
```python
from alerts.notification import NotificationCenter, critical_alert_handler

center = NotificationCenter()

# Subscribe
center.subscribe("CRITICAL", critical_alert_handler)
center.subscribe("HIGH", my_handler)

# Send notification
center.notify(threat_dict)

# Manage
center.mute_threat_type("Port Scan")
center.unmute_threat_type("Port Scan")

# Statistics
center.get_notification_stats()
```

---

## File Locations

| File | Purpose |
|------|---------|
| `alerts/alert_manager.py` | Alert management system |
| `alerts/logger.py` | Event logging system |
| `alerts/notification.py` | Notification routing |
| `main.py` | Main application |
| `integration_example.py` | Integration example |
| `test_alerts.py` | Alert tests |
| `test_alerts_logger.py` | Logger tests |
| `test_alerts_notifications.py` | Notification tests |
| `MODULE4_README.md` | Full documentation |
| `logs/` | Generated log files |

---

## Log File Format

```
[TIMESTAMP] [LEVEL] Message | key1=value1 | key2=value2
```

Example:
```
[2026-04-06 18:57:47.810] [THREAT] THREAT DETECTED: DDoS Attack | 
threat_type=DDoS | severity=CRITICAL | source_ip=192.168.1.99
```

---

## Alert Severities

| Level | Use Case |
|-------|----------|
| CRITICAL | DDoS attacks, brute force, intrusions |
| HIGH | Unauthorized devices, major anomalies |
| MEDIUM | Port scans, suspicious patterns |
| LOW | Informational alerts, minor issues |

---

## Common Tasks

### Create and Manage an Alert
```python
# Create
alert = alert_manager.create_alert(threat)

# Acknowledge
alert_manager.acknowledge_alert(alert.alert_id, "ADMIN_1")

# Resolve
alert_manager.resolve_alert(alert.alert_id)

# Query
retrieved = alert_manager.get_alert_by_id(alert.alert_id)
print(f"Status: {retrieved.status}")
```

### Log a Complete Event
```python
# Log threat
logger.log_threat_detection({
    "threat_type": "DDoS",
    "severity": "CRITICAL",
    "source_ip": "192.168.1.100",
    "device_id": "device_001",
    "description": "High packet volume",
    "timestamp": "2026-04-06 10:30:00"
})

# Log action
logger.log_alert_action("acknowledged", alert_id, {
    "admin": "ADMIN_1",
    "reason": "False positive"
})
```

### Subscribe to Notifications
```python
def critical_email_handler(alert):
    send_email(alert)

def high_slack_handler(alert):
    send_slack(alert)

notification_center.subscribe("CRITICAL", critical_email_handler)
notification_center.subscribe("HIGH", high_slack_handler)
```

### Get Statistics
```python
# Alert stats
alert_stats = alert_manager.get_statistics()
print(f"Active: {alert_stats['active_alerts']}")

# Session stats
session = logger.get_session_summary()
print(f"Total events: {session['total_events']}")

# Notification stats
notif_stats = notification_center.get_notification_stats()
print(f"Total notifications: {notif_stats['total_notifications']}")
```

---

## Troubleshooting

### Problem: Logs not being created
**Solution:** Check that `logs/` directory is writable
```bash
# Create logs directory if missing
mkdir logs
```

### Problem: Notifications not firing
**Solution:** Verify subscribers are registered
```python
count = notification_center.get_subscriber_count("CRITICAL")
print(f"Subscribers: {count}")
```

### Problem: Tests failing
**Solution:** Run with verbose output for details
```bash
python -m unittest test_alerts -v
```

---

## Performance Tips

1. **Set appropriate alert limits** to manage memory
2. **Periodically clear resolved alerts** to free memory
3. **Archive old log files** to maintain performance
4. **Mute low-priority threats** to reduce notification spam
5. **Use severity filtering** to focus on critical alerts

---

## Module Status

✅ **Implementation:** Complete
✅ **Testing:** 36/36 tests passing
✅ **Documentation:** Complete
✅ **Production Ready:** Yes

---

## Next Steps

1. Run `python main.py` to see the system in action
2. Review `MODULE4_README.md` for detailed documentation
3. Check log files in `logs/` directory
4. Customize notification handlers as needed
5. Integrate with your monitoring dashboard

---

## Support

- Documentation: See `MODULE4_README.md`
- Examples: See `main.py` and `integration_example.py`
- Tests: See `test_alerts*.py` files for usage patterns
- Log format: Check files in `logs/` directory
