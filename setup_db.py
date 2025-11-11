import os

# Log file configuration
LOG_FILE = "vehicle_logs.csv"
EMPLOYEE_FILE = "employee_vehicles.txt"

# Create logs directory if it doesn't exist
os.makedirs('logs', exist_ok=True)

# Create log file with headers if it doesn't exist
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, 'w', newline='') as f:
        f.write("timestamp,vehicle_number,camera_type,is_employee,snapshot_path\n")
    print("Log file created successfully")

# Create employee file with sample data if it doesn't exist
if not os.path.exists(EMPLOYEE_FILE):
    with open(EMPLOYEE_FILE, 'w') as f:
        f.write("MH01AB1234\nDL02CD5678\nKA03EF9012\n")
    print("Employee vehicles file created with sample data")

print("System setup complete!")
print(f"Logs will be stored in: {LOG_FILE}")
print(f"Employee vehicles are stored in: {EMPLOYEE_FILE}")