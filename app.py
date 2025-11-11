from flask import Flask, render_template, Response, jsonify
from camera_processor import CameraProcessor
import threading
from datetime import datetime
import pytz
import os
import json
import csv

app = Flask(__name__)

# Log file configuration
LOG_FILE = "vehicle_logs.csv"
EMPLOYEE_FILE = "employee_vehicles.txt"

# Initialize camera processors
entry_camera = CameraProcessor(camera_id=0, camera_type="entry")
exit_camera = CameraProcessor(camera_id=1, camera_type="exit")

# Ensure snapshot directories exist
os.makedirs('snapshots/entry', exist_ok=True)
os.makedirs('snapshots/exit', exist_ok=True)
os.makedirs('logs', exist_ok=True)

# Create log file with headers if it doesn't exist
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['timestamp', 'vehicle_number', 'camera_type', 'is_employee', 'snapshot_path'])

# Create employee file with sample data if it doesn't exist
if not os.path.exists(EMPLOYEE_FILE):
    with open(EMPLOYEE_FILE, 'w') as f:
        f.write("MH01AB1234\nDL02CD5678\nKA03EF9012\n")

def get_ist_time():
    return datetime.now(pytz.timezone('Asia/Kolkata'))

def is_employee_vehicle(plate_number):
    """Check if a vehicle is registered as an employee vehicle"""
    try:
        with open(EMPLOYEE_FILE, 'r') as f:
            employee_plates = [line.strip() for line in f.readlines()]
        return plate_number in employee_plates
    except FileNotFoundError:
        return False

def log_vehicle_detection(plate_number, camera_type, snapshot_path):
    """Log vehicle detection to CSV file"""
    ist_time = get_ist_time()
    timestamp = ist_time.strftime("%Y-%m-%d %H:%M:%S")
    is_employee = is_employee_vehicle(plate_number)
    
    # Write to CSV log file
    with open(LOG_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, plate_number, camera_type, "Yes" if is_employee else "No", snapshot_path])
    
    print(f"Logged: {plate_number} detected at {camera_type} gate at {timestamp}")

def process_vehicle_detection(plate_number, camera_type):
    ist_time = get_ist_time()
    timestamp = ist_time.strftime("%Y-%m-%d %H:%M:%S")
    
    # Check if employee vehicle
    is_employee = is_employee_vehicle(plate_number)
    
    # Save snapshot
    snapshot_filename = f"snapshots/{camera_type}/{plate_number}_{timestamp.replace(':', '-')}.jpg"
    
    # Log to file instead of database
    log_vehicle_detection(plate_number, camera_type, snapshot_filename)
    
    return {
        "vehicle_number": plate_number,
        "camera": camera_type,
        "time": timestamp,
        "is_employee": "Yes" if is_employee else "No",
        "snapshot": snapshot_filename
    }

@app.route('/')
def index():
    current_year = datetime.now().year
    return render_template('index.html', current_year=current_year)

@app.route('/video_feed/<camera_type>')
def video_feed(camera_type):
    camera = entry_camera if camera_type == 'entry' else exit_camera
    return Response(camera.generate_frames(process_vehicle_detection),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/get_records')
def get_records():
    records = []
    try:
        # Read from CSV log file
        with open(LOG_FILE, 'r') as f:
            reader = csv.DictReader(f)
            records = list(reader)
        
        # Get last 20 records
        records = records[-20:] if len(records) > 20 else records
        
        # Format for frontend
        result = []
        for record in records:
            result.append({
                "vehicle_number": record["vehicle_number"],
                "camera": record["camera_type"],
                "entry_time": record["timestamp"] if record["camera_type"] == "entry" else "N/A",
                "exit_time": record["timestamp"] if record["camera_type"] == "exit" else "N/A",
                "employee": record["is_employee"]
            })
    except FileNotFoundError:
        result = []
    
    return jsonify(result)

if __name__ == '__main__':
    # Start camera threads
    entry_thread = threading.Thread(target=entry_camera.start_capture, daemon=True)
    exit_thread = threading.Thread(target=exit_camera.start_capture, daemon=True)
    entry_thread.start()
    exit_thread.start()
    
    app.run(host='0.0.0.0', port=5000, threaded=True)