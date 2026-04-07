"""
Interactive Plotly Dashboard
Real-time visualization of IoT-NIDS threat data
"""

import json
from datetime import datetime
from flask import Flask, render_template, jsonify, request
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

from dashboard.data_processor import DashboardDataProcessor


class PlotlyDashboard:
    """Interactive Plotly-based dashboard"""
    
    def __init__(self, alert_manager, logger):
        self.app = Flask(__name__)
        self.data_processor = DashboardDataProcessor(alert_manager, logger)
        self._setup_routes()
        
        # Color scheme
        self.colors = {
            "CRITICAL": "#FF6B6B",
            "HIGH": "#FFA500",
            "MEDIUM": "#FFD93D",
            "LOW": "#6BCB77",
            "bg": "#1a1a1a",
            "surface": "#2d2d2d",
            "text": "#ffffff"
        }
    
    def _setup_routes(self):
        """Setup Flask routes"""
        
        @self.app.route('/')
        def index():
            return render_template('dashboard.html')
        
        @self.app.route('/api/overview')
        def get_overview():
            return jsonify(self.data_processor.get_status_overview())
        
        @self.app.route('/api/summary')
        def get_summary():
            return jsonify(self.data_processor.get_alert_summary())
        
        @self.app.route('/api/alerts')
        def get_alerts():
            limit = request.args.get('limit', default=50, type=int)
            return jsonify(self.data_processor.get_alert_details(limit))
        
        @self.app.route('/api/charts/severity')
        def chart_severity():
            """Pie chart of severity distribution"""
            severity_data = self.data_processor.get_severity_distribution()
            
            fig = go.Figure(data=[go.Pie(
                labels=list(severity_data.keys()),
                values=list(severity_data.values()),
                marker=dict(colors=[
                    self.colors.get(label, "#666666") 
                    for label in severity_data.keys()
                ]),
                hole=0,
                textposition='inside',
                textinfo='label+value'
            )])
            
            fig.update_layout(
                title="Alert Severity Distribution",
                template="plotly_dark",
                paper_bgcolor=self.colors["bg"],
                plot_bgcolor=self.colors["surface"],
                font=dict(color=self.colors["text"])
            )
            
            return plotly_json(fig)
        
        @self.app.route('/api/charts/threats')
        def chart_threats():
            """Bar chart of threat types"""
            threat_data = self.data_processor.get_threat_breakdown()
            
            if not threat_data:
                threat_data = {"No Threats": 0}
            
            fig = go.Figure(data=[go.Bar(
                x=list(threat_data.keys()),
                y=list(threat_data.values()),
                marker=dict(color="#3498db")
            )])
            
            fig.update_layout(
                title="Threat Types Distribution",
                xaxis_title="Threat Type",
                yaxis_title="Count",
                template="plotly_dark",
                paper_bgcolor=self.colors["bg"],
                plot_bgcolor=self.colors["surface"],
                font=dict(color=self.colors["text"]),
                xaxis_tickangle=-45
            )
            
            return plotly_json(fig)
        
        @self.app.route('/api/charts/sources')
        def chart_sources():
            """Bar chart of source IPs"""
            source_data = self.data_processor.get_source_ip_distribution()
            
            if not source_data:
                source_data = {"No Sources": 0}
            
            # Limit to top 10
            top_sources = dict(sorted(source_data.items(), key=lambda x: x[1], reverse=True)[:10])
            
            fig = go.Figure(data=[go.Bar(
                x=list(top_sources.keys()),
                y=list(top_sources.values()),
                marker=dict(color="#e74c3c")
            )])
            
            fig.update_layout(
                title="Top 10 Source IPs by Alert Count",
                xaxis_title="Source IP",
                yaxis_title="Alert Count",
                template="plotly_dark",
                paper_bgcolor=self.colors["bg"],
                plot_bgcolor=self.colors["surface"],
                font=dict(color=self.colors["text"]),
                xaxis_tickangle=-45
            )
            
            return plotly_json(fig)
        
        @self.app.route('/api/charts/devices')
        def chart_devices():
            """Bar chart of device distribution"""
            device_data = self.data_processor.get_device_distribution()
            
            if not device_data:
                device_data = {"No Devices": 0}
            
            fig = go.Figure(data=[go.Bar(
                x=list(device_data.keys()),
                y=list(device_data.values()),
                marker=dict(color="#9b59b6")
            )])
            
            fig.update_layout(
                title="Alerts by Device",
                xaxis_title="Device ID",
                yaxis_title="Alert Count",
                template="plotly_dark",
                paper_bgcolor=self.colors["bg"],
                plot_bgcolor=self.colors["surface"],
                font=dict(color=self.colors["text"]),
                xaxis_tickangle=-45
            )
            
            return plotly_json(fig)
        
        @self.app.route('/api/charts/timeline')
        def chart_timeline():
            """Timeline of threats over time"""
            timeline_data = self.data_processor.get_threat_timeline()
            
            if not timeline_data:
                return jsonify({})
            
            # Group by time
            time_count = {}
            for item in timeline_data:
                time_key = item["time"].split(" ")[0]  # Get date
                time_count[time_key] = time_count.get(time_key, 0) + 1
            
            fig = go.Figure(data=[go.Scatter(
                x=list(time_count.keys()),
                y=list(time_count.values()),
                mode='lines+markers',
                name='Threats',
                line=dict(color='#3498db', width=3),
                marker=dict(size=8)
            )])
            
            fig.update_layout(
                title="Threat Detection Timeline",
                xaxis_title="Time",
                yaxis_title="Threat Count",
                template="plotly_dark",
                paper_bgcolor=self.colors["bg"],
                plot_bgcolor=self.colors["surface"],
                font=dict(color=self.colors["text"]),
                hovermode='x unified'
            )
            
            return plotly_json(fig)
        
        @self.app.route('/api/charts/status')
        def chart_status():
            """Status breakdown chart"""
            status_data = self.data_processor.get_alert_status_breakdown()
            
            colors_status = {
                "ACTIVE": "#FF6B6B",
                "ACKNOWLEDGED": "#FFA500",
                "RESOLVED": "#6BCB77"
            }
            
            fig = go.Figure(data=[go.Pie(
                labels=list(status_data.keys()),
                values=list(status_data.values()),
                marker=dict(colors=[colors_status.get(s, "#666") for s in status_data.keys()]),
                textposition='inside',
                textinfo='label+value'
            )])
            
            fig.update_layout(
                title="Alert Status Breakdown",
                template="plotly_dark",
                paper_bgcolor=self.colors["bg"],
                plot_bgcolor=self.colors["surface"],
                font=dict(color=self.colors["text"])
            )
            
            return plotly_json(fig)
        
        @self.app.route('/api/export')
        def export_report():
            """Export complete report"""
            return jsonify(self.data_processor.export_report())
    
    def run(self, host='127.0.0.1', port=5000, debug=False):
        """Start the dashboard"""
        self.app.run(host=host, port=port, debug=debug)
    
    def get_app(self):
        """Get Flask app instance"""
        return self.app


def plotly_json(fig):
    """Convert Plotly figure to JSON"""
    return json.dumps(fig, cls=PlotlyJSONEncoder)


class PlotlyJSONEncoder(json.JSONEncoder):
    """Custom JSON encoder for Plotly figures"""
    def default(self, obj):
        if isinstance(obj, (go.Figure, go.Bar, go.Pie, go.Scatter)):
            return obj.to_dict()
        return super().default(obj)
