import psutil
import time
import subprocess
from alert import send_email_alert
SERVICE_NAME = "service.py"
cpu_alert_sent = False
ram_alert_sent = False
def is_service_running():
    for process in psutil.process_iter(['pid', 'name', 'cmdline']):
        if process.info['cmdline'] and SERVICE_NAME in str(process.info['cmdline']):
            return True
    return False
def restart_service():
    subprocess.Popen(["python", "service.py"])
    print("Service restarted")
while True:
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent
    cpu_alert_sent, ram_alert_sent
    if cpu > 80:
        if not cpu_alert_sent:
            send_email_alert(f"High CPU usage detected: {cpu}%")
            cpu_alert_sent = True
            print("CPU alert sent")
    else:
        cpu_alert_sent = False
    if ram > 80:
        if not ram_alert_sent:
            send_email_alert(f"High RAM usage detected: {ram}%")
            ram_alert_sent = True
            print("RAM alert sent")
    else:
        ram_alert_sent = False
    if not is_service_running():
        send_email_alert("Service stopped. Restarting service.")
        restart_service()

    time.sleep(5)
def log_event(message):
    with open("log.txt", "a") as file:
        file.write(message + "\n")
log_event("System Service restarted Automatically")
log_event("High RAM detected ")