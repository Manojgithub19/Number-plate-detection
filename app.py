from flask import Flask, render_template, Response, jsonify, request
import cv2
import numpy as np
import pytesseract
from datetime import datetime
import threading
import time
import sqlite3
import os


pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

app = Flask(__name__)

camera = None
is_detecting = False
detections = []
detection_lock = threading.Lock()
line_y = 250  


def init_db():
    conn = sqlite3.connect('plates.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS detections
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  plate_number TEXT NOT NULL,
                  timestamp DATETIME NOT NULL)''')
    conn.commit()
    conn.close()

def add_detection_to_db(plate_number, timestamp):
    conn = sqlite3.connect('plates.db')
    c = conn.cursor()
    c.execute('INSERT INTO detections (plate_number, timestamp) VALUES (?, ?)',
              (plate_number, timestamp))
    conn.commit()
    conn.close()

def get_detections_from_db(search_query=None):
    conn = sqlite3.connect('plates.db')
    c = conn.cursor()
    if search_query:
        c.execute('SELECT plate_number, timestamp FROM detections WHERE plate_number LIKE ? ORDER BY timestamp DESC',
                 ('%' + search_query + '%',))
    else:
        c.execute('SELECT plate_number, timestamp FROM detections ORDER BY timestamp DESC')
    results = c.fetchall()
    conn.close()
    return [{"plate": row[0], "timestamp": row[1]} for row in results]

def detect_plates(frame):
    height, width, _ = frame.shape
    
    cv2.line(frame, (0, line_y), (width, line_y), (0, 0, 255), 2)
    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    _, thresh = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    
    detected_plates = []
    
    for contour in contours:
        x, y, w, h = cv2.boundingRect(contour)
        if w > 50 and h > 50: 
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            
           
            if y + h > line_y:
                plate_roi = frame[y:y+h, x:x+w]
                
                try:
                    
                    plate_text = pytesseract.image_to_string(plate_roi, config='--psm 8')
                    text = ''.join(e for e in plate_text if e.isalnum())
                    
                    if len(text) >= 4: 
                        cv2.putText(frame, text, (x, y - 10), 
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 0), 2)
                        detected_plates.append(text)
                        
                except Exception as e:
                    print(f"Error in OCR: {str(e)}")
                    continue
    
    return frame, detected_plates

def generate_frames():
    global camera, is_detecting
    
    while True:
        if not is_detecting:
            time.sleep(0.1)
            continue
            
        success, frame = camera.read()
        if not success:
            break
            
        
        processed_frame, plates = detect_plates(frame)
        
        
        if plates:
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with detection_lock:
                for plate in plates:
                    
                    if not any(d['plate'] == plate and 
                             (datetime.now() - datetime.strptime(d['timestamp'], "%Y-%m-%d %H:%M:%S")).seconds < 5 
                             for d in detections):
                        
                        detections.append({
                            "plate": plate,
                            "timestamp": current_time
                        })
                        
                        add_detection_to_db(plate, current_time)
                       
                        if len(detections) > 1000:
                            detections.pop(0)
        
      
        ret, buffer = cv2.imencode('.jpg', processed_frame)
        frame = buffer.tobytes()
        
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                   mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/start_detection')
def start_detection():
    global camera, is_detecting
    
    if camera is None:
        camera = cv2.VideoCapture(0)
        if not camera.isOpened():
            return jsonify({"status": "error", "message": "Could not open camera"})
    
    is_detecting = True
    return jsonify({"status": "success"})

@app.route('/stop_detection')
def stop_detection():
    global camera, is_detecting
    
    is_detecting = False
    
    if camera is not None:
        camera.release()
        camera = None
    
    return jsonify({"status": "success"})

@app.route('/get_detections')
def get_detections():
    search_query = request.args.get('search', None)
    detections = get_detections_from_db(search_query)
    return jsonify(detections)

@app.route('/clear_detections')
def clear_detections():
    conn = sqlite3.connect('plates.db')
    c = conn.cursor()
    c.execute('DELETE FROM detections')
    conn.commit()
    conn.close()
    
    with detection_lock:
        detections.clear()
    return jsonify({"status": "success"})



if __name__ == '__main__':
    init_db()
    app.run(debug=True) 