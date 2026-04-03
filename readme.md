# Self-Healing Infrastructure System

## Overview
This project is an AI-powered Self-Healing Infrastructure System that monitors system resources, detects failures, sends email alerts, and automatically performs recovery actions such as restarting services and cleaning temporary files.

## Features
- System Monitoring (CPU, RAM, Disk)
- Failure Detection
- Email Alerts using SMTP
- Automatic Service Restart
- Cleanup Actions
- Dashboard Monitoring
- System Logs

## Technologies Used
- Python
- psutil
- Streamlit
- SMTP (Email Alerts)
- SQLite / Log Files

## How to Run
1. Install requirements:
pip install -r requirements.txt

2. Run service:
python service.py

3. Run monitoring system:
python monitor.py

4. Run dashboard:
streamlit run dashboard.py

## Demo
The system detects failures, sends alert emails, performs self-healing actions, and logs events automatically.