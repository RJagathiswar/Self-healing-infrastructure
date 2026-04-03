import streamlit as st
import psutil
import time
import os

st.set_page_config(page_title="Self-Healing Dashboard", layout="wide")

st.title("Self-Healing Infrastructure Dashboard")

def is_service_running():
    for process in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            if process.info['cmdline'] and 'service.py' in str(process.info['cmdline']):
                return True
        except:
            pass
    return False

cpu = psutil.cpu_percent()
ram = psutil.virtual_memory().percent
disk = psutil.disk_usage('/').percent

if cpu > 85 or ram > 90:
    status = "CRITICAL"
elif cpu > 70 or ram > 80:
    status = "WARNING"
else:
    status = "NORMAL"

st.subheader(f"System Status: {status}")

col1, col2, col3 = st.columns(3)
col1.metric("CPU Usage", f"{cpu}%")
col2.metric("RAM Usage", f"{ram}%")
col3.metric("Disk Usage", f"{disk}%")

st.subheader("Service Status")

if is_service_running():
    st.success("Service Running")
else:
    st.error("Service Stopped")

st.subheader("Alerts")

if cpu > 85:
    st.error("High CPU Usage Detected")
elif ram > 90:
    st.error("High RAM Usage Detected")
else:
    st.success("System Running Normally")

st.subheader("System Logs")

if os.path.exists("log.txt"):
    with open("log.txt", "r") as file:
        st.text(file.read())
else:
    st.write("No logs yet")

time.sleep(3)
st.rerun()