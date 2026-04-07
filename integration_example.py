"""
Integration Example for Alerts and Logging Module
Shows how to use AlertManager, SystemLogger, and NotificationCenter together
"""

import time
from datetime import datetime
from detector.intrusion_detector import IntrusionDetector
from network.traffic_simulator import NetworkTrafficSimulator
from alerts.alert_manager import AlertManager
from alerts.logger import SystemLogger
from alerts.notification import NotificationCenter, critical_alert_handler, high_alert_handler


def main():
    """Complete example integrating detection, alerts, and logging"""
    
    # Initialize components
    print("\n" + "="*70)
    print("NETWORK SECURITY MONITORING SYSTEM - Module 4: Alerts & Logging")
    print("="*70 + "\n")
    
    detector = IntrusionDetector()
    traffic_sim = NetworkTrafficSimulator()
    alert_manager = AlertManager()
    logger = SystemLogger()
    notification_center = NotificationCenter()
    
    # Subscribe to critical and high severity alerts
    notification_center.subscribe("CRITICAL", critical_alert_handler)
    notification_center.subscribe("HIGH", high_alert_handler)
    
    # Log system startup
    logger.log_system_info(
        "Security Monitoring System Started",
        {"authorized_devices": len(detector.authorized_ips), "system_version": "Module 4"}
    )
    
    print("[SYSTEM] Initialized components:")
    print(f"  ✓ Intrusion Detector (authorized IPs: {len(detector.authorized_ips)})")
    print(f"  ✓ Alert Manager (max capacity: {alert_manager.max_alerts})")
    print(f"  ✓ System Logger (directory: logs/)")
    print(f"  ✓ Notification Center (subscribers: {notification_center.get_subscriber_count()})")
    print()
    
    # Simulate traffic rounds
    num_rounds = 3
    
    for round_num in range(1, num_rounds + 1):
        print(f"\n{'─'*70}")
        print(f"[ROUND {round_num}] Analyzing network traffic...")
        print(f"{'─'*70}")
        
        start_time = time.time()
        
        # Generate traffic
        normal_traffic = traffic_sim.simulate_normal_traffic()
        
        # Randomly add malicious traffic (rounds 2 and 3)
        traffic_log = normal_traffic.copy()
        malicious_count = 0
        
        if round_num > 1:
            # Add DDoS attack
            ddos_packet = traffic_sim.simulate_ddos_attack()
            traffic_log.append(ddos_packet)
            malicious_count += 1
            
            # Add unauthorized access attempt
            unauth_packet = traffic_sim.simulate_unauthorized_access()
            traffic_log.append(unauth_packet)
            malicious_count += 1
        
        # Analyze traffic
        threats = detector.analyze_traffic(traffic_log)
        
        analysis_time = time.time() - start_time
        
        # Log traffic analysis
        logger.log_traffic_analysis(
            packets_analyzed=len(traffic_log),
            threats_found=len(threats),
            duration=analysis_time
        )
        
        # Process detected threats
        if threats:
            print(f"\n[ALERTS] Processing {len(threats)} detected threat(s):\n")
            
            for threat in threats:
                # Create alert
                alert = alert_manager.create_alert(threat)
                
                # Log threat
                logger.log_threat_detection(threat)
                
                # Send notification
                notification_center.notify(threat)
                
                # Log device activity
                logger.log_device_activity(
                    device_id=threat["device_id"],
                    device_type="Unknown" if threat["severity"] == "HIGH" else "IoT Device",
                    ip_address=threat["source_ip"],
                    activity=threat["threat_type"]
                )
                
                print(f"  ✓ Alert created: {alert.alert_id}")
                print(f"    Severity: {alert.severity} | Threat: {alert.threat_type}")
        
        # Show alert statistics
        stats = alert_manager.get_statistics()
        print(f"\n[STATISTICS] Current Alert Status:")
        print(f"  Total Alerts: {stats['total_alerts']}")
        print(f"  Active: {stats['active_alerts']} | Acknowledged: {stats['acknowledged_alerts']} | Resolved: {stats['resolved_alerts']}")
        print(f"  Critical: {stats['severity_breakdown']['CRITICAL']} | High: {stats['severity_breakdown']['HIGH']} | Medium: {stats['severity_breakdown']['MEDIUM']}")
        
        time.sleep(0.5)
    
    # Post-analysis actions
    print(f"\n\n{'='*70}")
    print("ANALYSIS COMPLETE - Summary and Actions")
    print("="*70)
    
    # Get active alerts for review
    active_alerts = alert_manager.get_active_alerts()
    
    if active_alerts:
        print(f"\n[ACTIVE ALERTS] {len(active_alerts)} critical alert(s) awaiting review:\n")
        
        for i, alert in enumerate(active_alerts[:5], 1):  # Show first 5
            print(f"  {i}. {alert.alert_id}")
            print(f"     Threat: {alert.threat_type}")
            print(f"     Source: {alert.source_ip} ({alert.device_id})")
            print(f"     Time: {alert.alert_time}")
            
            # Acknowledge some alerts
            if i % 2 == 0:
                alert_manager.acknowledge_alert(alert.alert_id, admin_id="ADMIN_1")
                logger.log_alert_action("acknowledged", alert.alert_id, {"admin": "ADMIN_1"})
                print(f"     ✓ Status: ACKNOWLEDGED")
            print()
    
    # Get most dangerous threats
    critical_threats = alert_manager.get_alerts_by_severity("CRITICAL")
    
    if critical_threats:
        print(f"[CRITICAL THREATS] Found {len(critical_threats)} critical threat(s):")
        for threat_alert in critical_threats:
            print(f"  • {threat_alert.threat_type} from {threat_alert.source_ip}")
    
    # Show notification stats
    notif_stats = notification_center.get_notification_stats()
    print(f"\n[NOTIFICATIONS] {notif_stats['total_notifications']} total notifications sent")
    print(f"  Breakdown: Critical: {notif_stats['severity_breakdown']['CRITICAL']}, High: {notif_stats['severity_breakdown']['HIGH']}")
    
    # Show recent events
    recent_events = logger.get_recent_events(5)
    if recent_events:
        print(f"\n[RECENT EVENTS] Latest {len(recent_events)} logged events:")
        for event in recent_events:
            print(f"  • [{event['severity']}] {event['type']}: {event['message']}")
    
    # Session summary
    session_summary = logger.get_session_summary()
    print(f"\n[SESSION SUMMARY]")
    print(f"  Total Events Logged: {session_summary['total_events']}")
    print(f"  Event Types: {session_summary['event_type_breakdown']}")
    print(f"  Session Started: {session_summary['session_start']}")
    
    print(f"\n{'='*70}")
    print("✓ Monitoring session completed successfully!")
    print(f"{'='*70}\n")


if __name__ == "__main__":
    main()
