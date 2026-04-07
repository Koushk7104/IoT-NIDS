"""
Main application with integrated alerts and logging
"""

import time
from detector.intrusion_detector import IntrusionDetector
from network.traffic_simulator import NetworkTrafficSimulator
from alerts.alert_manager import AlertManager
from alerts.logger import SystemLogger
from alerts.notification import NotificationCenter, critical_alert_handler, high_alert_handler


def display_banner():
    """Display application banner"""
    print("\n" + "="*80)
    print(" "*20 + "🛡️  NETWORK SECURITY MONITORING SYSTEM 🛡️")
    print(" "*25 + "Module 4: Alerts & Logging")
    print("="*80 + "\n")


def initialize_components():
    """Initialize all system components"""
    detector = IntrusionDetector()
    traffic_sim = NetworkTrafficSimulator()
    alert_manager = AlertManager()
    logger = SystemLogger()
    notification_center = NotificationCenter()
    
    # Configure notifications
    notification_center.subscribe("CRITICAL", critical_alert_handler)
    notification_center.subscribe("HIGH", high_alert_handler)
    
    # Log startup
    logger.log_system_info(
        "Security Monitoring System initialized",
        {
            "detector_ip_count": len(detector.authorized_ips),
            "alert_capacity": alert_manager.max_alerts
        }
    )
    
    return detector, traffic_sim, alert_manager, logger, notification_center


def process_traffic_round(round_num, detector, traffic_sim, alert_manager, logger, notification_center):
    """Process one round of traffic analysis"""
    
    print(f"\n{'─'*80}")
    print(f"[ROUND {round_num}] {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - Analyzing Network Traffic")
    print(f"{'─'*80}\n")
    
    start_time = time.time()
    
    # Generate traffic
    normal_traffic = traffic_sim.simulate_normal_traffic()
    traffic_log = normal_traffic.copy()
    
    # Add threats in later rounds
    if round_num > 1:
        if round_num % 2 == 0:
            traffic_log.append(traffic_sim.simulate_ddos_attack())
        traffic_log.append(traffic_sim.simulate_unauthorized_access())
    
    # Analyze
    threats = detector.analyze_traffic(traffic_log)
    analysis_time = time.time() - start_time
    
    # Log analysis
    logger.log_traffic_analysis(
        packets_analyzed=len(traffic_log),
        threats_found=len(threats),
        duration=analysis_time
    )
    
    # Process threats
    if threats:
        print(f"[⚠️  THREATS DETECTED] {len(threats)} threat(s) found\n")
        
        for threat in threats:
            alert = alert_manager.create_alert(threat)
            logger.log_threat_detection(threat)
            notification_center.notify(threat)
            
            print(f"  ✓ {alert.alert_id}")
            print(f"    → {threat['threat_type']} from {threat['source_ip']}")
            print()
    else:
        print("[✓] No threats detected - network traffic normal\n")
    
    # Show current stats
    stats = alert_manager.get_statistics()
    print(f"[ALERT STATS] Total: {stats['total_alerts']} | " +
          f"Active: {stats['active_alerts']} | " +
          f"Critical: {stats['severity_breakdown']['CRITICAL']}\n")
    
    return threats


def show_alert_management_interface(alert_manager, logger):
    """Interactive alert management"""
    
    active_alerts = alert_manager.get_active_alerts()
    
    if not active_alerts:
        print("[INFO] No active alerts to manage\n")
        return
    
    print(f"\n{'─'*80}")
    print(f"[ALERT MANAGEMENT] {len(active_alerts)} active alert(s)")
    print(f"{'─'*80}\n")
    
    for i, alert in enumerate(active_alerts[:3], 1):
        print(f"{i}. {alert.alert_id}")
        print(f"   Threat: {alert.threat_type}")
        print(f"   Severity: {alert.severity}")
        print(f"   Source: {alert.source_ip}")
        print(f"   Device: {alert.device_id}")
        print(f"   Time: {alert.timestamp}\n")
    
    # Acknowledge some alerts
    for alert in active_alerts[:2]:
        alert_manager.acknowledge_alert(alert.alert_id, "ADMIN")
        logger.log_alert_action("acknowledged", alert.alert_id, {"admin": "ADMIN"})


def show_final_report(alert_manager, logger, notification_center):
    """Display final monitoring report"""
    
    print(f"\n{'='*80}")
    print(" "*25 + "📊 MONITORING SESSION REPORT")
    print("="*80 + "\n")
    
    # Alert statistics
    stats = alert_manager.get_statistics()
    print("[ALERT STATISTICS]")
    print(f"  Total Alerts: {stats['total_alerts']}")
    print(f"  • Active: {stats['active_alerts']}")
    print(f"  • Acknowledged: {stats['acknowledged_alerts']}")
    print(f"  • Resolved: {stats['resolved_alerts']}")
    print(f"  • Critical: {stats['severity_breakdown']['CRITICAL']}")
    print(f"  • High: {stats['severity_breakdown']['HIGH']}")
    print()
    
    # Notifications sent
    notif_stats = notification_center.get_notification_stats()
    print("[NOTIFICATION STATISTICS]")
    print(f"  Total Notifications: {notif_stats['total_notifications']}")
    print(f"  Threat Types Detected: {len(notif_stats['threat_type_breakdown'])}")
    print()
    
    # Session summary
    session = logger.get_session_summary()
    print("[SESSION SUMMARY]")
    print(f"  Session Started: {session['session_start']}")
    print(f"  Total Events Logged: {session['total_events']}")
    print(f"  Event Severity Breakdown: {session['severity_breakdown']}")
    print()
    
    # Log locations
    print("[LOG FILES CREATED]")
    print(f"  Location: logs/")
    print(f"  • events_*.log")
    print(f"  • threats_*.log")
    print(f"  • alerts_*.log")
    print(f"  • analysis_*.log")
    print(f"  • system_*.log")
    print()
    
    print("="*80)
    print("✓ Monitoring session completed successfully!")
    print("="*80 + "\n")


def main():
    """Main application loop"""
    from datetime import datetime
    
    display_banner()
    
    # Initialize
    detector, traffic_sim, alert_manager, logger, notification_center = initialize_components()
    
    print("[✓] All components initialized\n")
    
    # Run monitoring rounds
    num_rounds = 3
    
    for round_num in range(1, num_rounds + 1):
        process_traffic_round(
            round_num, detector, traffic_sim, alert_manager, logger, notification_center
        )
        
        if round_num < num_rounds:
            time.sleep(1)
    
    # Alert management
    show_alert_management_interface(alert_manager, logger)
    
    # Final report
    show_final_report(alert_manager, logger, notification_center)


if __name__ == "__main__":
    from datetime import datetime
    main()
