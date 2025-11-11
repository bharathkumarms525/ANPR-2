# Smart Vehicle Management System (ANPR)

An Automatic Number Plate Recognition (ANPR) system built with Python, Flask, OpenCV, and YOLOv8 for detecting and recognizing vehicle license plates at entry and exit points.

## Features

- Real-time license plate detection using YOLOv8
- Dual OCR engines (PaddleOCR and ONNX) for robust plate recognition
- Entry/Exit gate monitoring with webcam feeds
- File-based logging for storing vehicle records (no database required)
- Employee vehicle identification
- Web-based dashboard for live monitoring
- Automatic snapshot saving of detected plates

## Prerequisites

Before you begin, ensure you have met the following requirements:

- Python 3.8 or higher
- Webcam or camera devices for entry and exit monitoring
- Windows, macOS, or Linux operating system

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd anpr-system
```

### 2. Set up a Virtual Environment (Recommended)

```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Required Dependencies

Install all required Python packages:

```bash
pip install -r requirements.txt
```

If you don't have a requirements.txt file, you can install the packages individually:

```bash
pip install flask opencv-python ultralytics pytz numpy onnxruntime
```

For enhanced OCR capabilities, you can also install PaddleOCR:

```bash
pip install paddlepaddle paddleocr
```

Note: PaddleOCR installation may take some time and requires significant disk space.

### 4. Download YOLOv8 Model

The system requires a pre-trained YOLOv8 model for license plate detection:
1. The model file `yolov8_license_plate2.pt` should be placed in the project root directory
2. If missing, you can train your own model or obtain one from the project source

### 5. OCR Models

The system uses ONNX models for OCR located in the [models-ocr](models-ocr/) directory:
- `PP-OCRv5_mobile_det_infer.onnx`: Text detection model
- `en_PP-OCRv4_mobile_rec_infer.onnx`: Text recognition model
- `en_dict.txt`: Character dictionary for recognition

These files must be present in the [models-ocr](models-ocr/) directory for the system to work properly.

## Setup System

Run the setup script to initialize log files and employee vehicle records:

```bash
python setup_db.py
```

This will create:
- `vehicle_logs.csv` for storing vehicle detection records
- `employee_vehicles.txt` for registered employee vehicles
- Sample employee vehicles for testing

## Running the Application

1. Make sure your webcams are connected (entry camera as ID 0, exit camera as ID 1)
2. Run the Flask application:

```bash
python app.py
```

3. Access the web interface at `http://localhost:5000`

## Usage

1. The system will automatically start capturing video from both cameras
2. When a vehicle approaches either gate, the system will:
   - Detect the license plate using YOLOv8
   - Recognize the plate number using OCR
   - Save a snapshot of the plate
   - Log the event to `vehicle_logs.csv`
3. The web dashboard displays:
   - Live video feeds from both entry and exit gates
   - Recent vehicle records with timestamps
   - Employee vehicle identification
4. All times are displayed in Indian Standard Time (IST)

## Project Structure

```
.
├── app.py                 # Main Flask application
├── camera_processor.py    # Camera handling and plate recognition
├── setup_db.py           # System initialization (creates log files)
├── vehicle_logs.csv      # Vehicle detection logs (created after first run)
├── employee_vehicles.txt  # Employee vehicle records (created after first run)
├── yolov8_license_plate2.pt # YOLOv8 model for plate detection
├── models-ocr/           # OCR models and dictionary
│   ├── PP-OCRv5_mobile_det_infer.onnx
│   ├── en_PP-OCRv4_mobile_rec_infer.onnx
│   └── en_dict.txt
├── snapshots/            # Auto-created directory for plate images
│   ├── entry/
│   └── exit/
├── templates/            # HTML templates
│   └── index.html
├── static/               # CSS and JavaScript files
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
└── README.md             # This file
```

## Configuration

The application can be configured by modifying the following settings in [app.py](app.py):

- Camera IDs: Modify camera IDs in `CameraProcessor` initialization
- Detection confidence threshold: Adjust the `conf` parameter in YOLO prediction
- Detection cooldown: Modify `detection_cooldown` in [camera_processor.py](camera_processor.py)

## Managing Employee Vehicles

To add or remove employee vehicles:
1. Edit the `employee_vehicles.txt` file
2. Add one vehicle plate number per line
3. No restart is required - changes take effect immediately

## Viewing Logs

Vehicle detection logs are stored in `vehicle_logs.csv` with the following columns:
- `timestamp`: Date and time of detection
- `vehicle_number`: Recognized license plate number
- `camera_type`: Either "entry" or "exit"
- `is_employee`: "Yes" if the vehicle is registered as employee vehicle
- `snapshot_path`: Path to the saved plate image

## Troubleshooting

### Common Issues

1. **ModuleNotFoundError**: Ensure all dependencies are installed with `pip install -r requirements.txt`
2. **Camera not detected**: Check camera connections and permissions
3. **Poor OCR accuracy**: Ensure good lighting conditions and clear license plates

### Performance Tips

- Ensure adequate lighting for better plate recognition
- Position cameras perpendicular to license plates for optimal results
- Regularly clean camera lenses
- Close unnecessary applications to reduce CPU usage

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Acknowledgments

- [YOLOv8](https://github.com/ultralytics/ultralytics) for object detection
- [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) for optical character recognition
- [OpenCV](https://opencv.org/) for computer vision operations
- [Flask](https://flask.palletsprojects.com/) for web framework