# IoT-NIDS

A network intrusion detection system for smart devices. It simulates a small IoT network, injects attacks, detects them and shows the alerts on a live dashboard.

## What it detects

| Threat | Severity | How |
| --- | --- | --- |
| DDoS / flood | Critical | Packet count above a threshold |
| Brute force | Critical | Attack type carried in the simulated traffic |
| Unauthorized device | High | Source IP not on the allow list |
| Port scan | Medium | Attack type carried in the simulated traffic |
| Abnormal sensor data | Medium | Temperature above the normal range |

All traffic is simulated. The project does not capture packets from a real network.

## Run it

```bash
pip install flask plotly
python dashboard/app.py
```

Then open http://127.0.0.1:5000.

## Test it

```bash
python -m unittest discover -p "test_*.py"
```

The suite has 52 unit tests covering alerts, logging, notifications and dashboard data.

## How it fits together

| Folder | Role |
| --- | --- |
| `devices/` | Simulated camera, thermostat and motion sensor |
| `network/` | Normal and attack traffic generator |
| `detector/` | Detection rules |
| `alerts/` | Alert lifecycle, event logs and notifications |
| `dashboard/` | Flask server and Plotly charts |
