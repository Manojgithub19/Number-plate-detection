# Number Plate Detection System

A real-time number plate detection system with web interface, built using Python Flask, OpenCV, and Tesseract OCR.

## Features

- **Live Webcam Detection**: Real-time vehicle detection using webcam feed
- **Number Plate Recognition**: OCR-based license plate text extraction
- **Web Interface**: Professional UI with live video feed and detection history
- **Database Storage**: SQLite database for persistent detection records
- **Search Functionality**: Search through detection history
- **Red Line Detection**: Vehicles are detected only when crossing a designated red line

## System Requirements

- **Operating System**: Windows 10/11
- **Python**: 3.7 or higher
- **Webcam**: Built-in or external USB camera
- **Internet**: Required for initial package installation

## Installation Guide

### Step 1: Install Python
1. Download Python from [python.org](https://www.python.org/downloads/)
2. During installation, make sure to check "Add Python to PATH"
3. Verify installation by opening Command Prompt and typing:
   ```bash
   python --version
   ```

### Step 2: Install Tesseract OCR
1. Download Tesseract installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Choose the latest version (e.g., tesseract-ocr-w64-setup-5.3.1.20230401.exe)
3. Run the installer
4. **Important**: Install to default location: `C:\Program Files\Tesseract-OCR\`
5. Make sure to check "Add to PATH" during installation
6. Verify installation by opening Command Prompt and typing:
   ```bash
   tesseract --version
   ```

### Step 3: Install Required Python Packages
1. Open Command Prompt as Administrator
2. Navigate to your project folder:
   ```bash
   cd "path\to\your\project\folder"
   ```
3. Install required packages:
   ```bash
   pip install flask opencv-python pytesseract numpy
   ```

### Step 4: Verify Project Structure
Ensure your project folder contains:
```
project_folder/
├── app.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── README.md
```

## Running the Application

### Step 1: Start the Application
1. Open Command Prompt
2. Navigate to your project folder:
   ```bash
   cd "path\to\your\project\folder"
   ```
3. Run the application:
   ```bash
   python app.py
   ```

### Step 2: Access the Web Interface
1. Open your web browser
2. Go to: `http://localhost:5000`
3. You should see the Number Plate Detection System interface

## Using the Application

### Step 1: Start Detection
1. Click the "Start Detection" button
2. Allow camera access when prompted
3. The live webcam feed will appear with a red line

### Step 2: Test Detection
1. Hold a number plate or text in front of the camera
2. Move it across the red line
3. The system will detect and display the text in yellow
4. Detections are automatically saved to the database

### Step 3: View Detection History
1. Detections appear in the "Detection History" section
2. Each entry shows the plate number and timestamp
3. Use the search box to find specific plates

### Step 4: Search Functionality
1. Type a plate number in the search box
2. Click "Search" or press Enter
3. Results will filter to show matching detections

### Step 5: Clear History
1. Click "Clear History" to remove all detection records
2. Confirm the action when prompted

### Step 6: Stop Detection
1. Click "Stop Detection" to halt the webcam feed
2. The detection history remains saved

## Troubleshooting

### Issue: "Tesseract not found" error
**Solution**: 
1. Verify Tesseract is installed in `C:\Program Files\Tesseract-OCR\`
2. Check if it's added to PATH
3. Restart Command Prompt after installation

### Issue: Camera not working
**Solution**:
1. Ensure webcam is connected and working
2. Check if another application is using the camera
3. Allow camera access in browser settings

### Issue: No detections appearing
**Solution**:
1. Ensure good lighting conditions
2. Hold the number plate clearly in front of camera
3. Make sure the plate crosses the red line
4. Check console output for error messages

### Issue: Flask app not starting
**Solution**:
1. Verify all packages are installed correctly
2. Check if port 5000 is available
3. Try running with different port: `app.run(debug=True, port=5001)`

## Technical Details

### Detection Algorithm
- Uses OpenCV for image processing
- Contour detection for vehicle identification
- Tesseract OCR for text recognition
- Red line crossing detection for trigger

### Database
- SQLite database (`plates.db`) for storage
- Automatic creation on first run
- Stores plate numbers and timestamps

### Web Interface
- Flask web framework
- Real-time video streaming
- AJAX for dynamic updates
- Responsive design

## File Descriptions

- **`app.py`**: Main Flask application with detection logic
- **`templates/index.html`**: Web interface HTML
- **`static/style.css`**: CSS styling for the interface
- **`plates.db`**: SQLite database (created automatically)

## Performance Notes

- Detection accuracy depends on lighting and camera quality
- OCR works best with clear, well-lit text
- System processes frames at real-time speed
- Database can store thousands of detections

## Security Features

- Input validation for search queries
- SQL injection prevention
- Error handling for OCR failures
- Safe file operations

## Support

For technical support or questions:
1. Check the console output for error messages
2. Verify all installation steps were completed
3. Ensure system requirements are met
4. Test with different lighting conditions

---

**Note**: This application is designed for educational and demonstration purposes. For production use, additional security measures and error handling should be implemented. 