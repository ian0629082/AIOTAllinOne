from flask import Flask, request, jsonify, send_file
import sqlite3
import os
from datetime import datetime
import json
import math

app = Flask(__name__)

# Check if running on Vercel (read-only filesystem)
if os.environ.get('VERCEL') == '1':
    DB_PATH = '/tmp/aiotdb.db'
else:
    DB_PATH = 'aiotdb.db'

MODEL_PATH = 'health_classifier.json'

class HealthClassifier:
    def __init__(self, model_path=MODEL_PATH):
        self.model_path = model_path
        self.model_data = None
        self.load_model()
        
    def load_model(self):
        if os.path.exists(self.model_path):
            try:
                with open(self.model_path, 'r', encoding='utf-8') as f:
                    self.model_data = json.load(f)
                print("KNN Health Classifier loaded successfully.")
            except Exception as e:
                print(f"Error loading classifier: {e}")
                self.model_data = None
                
    def predict(self, temp, hum):
        if not self.model_data:
            # Fallback to hardcoded rules if classifier isn't trained yet
            if temp >= 38.0:
                return 'Extreme Heat Warning (Fallback)'
            elif temp >= 32.0 and hum >= 65.0:
                return 'Heat Stroke Risk (Fallback)'
            elif temp < 15.0:
                return 'Cold Alert (Fallback)'
            elif hum < 30.0:
                return 'Dry Air Alert (Fallback)'
            elif 18.0 <= temp <= 27.0 and 40.0 <= hum <= 65.0:
                return 'Comfortable (Fallback)'
            else:
                return 'Moderate (Fallback)'
                
        meta = self.model_data['metadata']
        min_t = meta['min_temp']
        max_t = meta['max_temp']
        min_h = meta['min_hum']
        max_h = meta['max_hum']
        k = meta.get('k', 5)
        
        # Scale input (Min-Max scale based on training parameters)
        range_t = (max_t - min_t) if (max_t - min_t) > 0 else 1.0
        range_h = (max_h - min_h) if (max_h - min_h) > 0 else 1.0
        
        norm_t = (temp - min_t) / range_t
        norm_h = (hum - min_h) / range_h
        
        # Calculate distances
        distances = []
        for pt in self.model_data['data']:
            pt_t, pt_h, label = pt[0], pt[1], pt[2]
            dist = math.sqrt((norm_t - pt_t)**2 + (norm_h - pt_h)**2)
            distances.append((dist, label))
            
        # Sort by distance
        distances.sort(key=lambda x: x[0])
        
        # Find majority label in k-nearest
        neighbors = distances[:k]
        votes = {}
        for _, label in neighbors:
            votes[label] = votes.get(label, 0) + 1
            
        # Get highest voted label
        sorted_votes = sorted(votes.items(), key=lambda x: x[1], reverse=True)
        return sorted_votes[0][0]

classifier = HealthClassifier()

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            humidity DECIMAL(4,1) DEFAULT 0,
            temperature DECIMAL(4,1) DEFAULT 0,
            time TIMESTAMP DEFAULT (datetime('now', 'localtime'))
        )
    """)
    # Trigger to automatically update time on update using local time
    cursor.execute("""
        CREATE TRIGGER IF NOT EXISTS update_sensors_time 
        AFTER UPDATE ON sensors
        FOR EACH ROW
        BEGIN
            UPDATE sensors SET time = datetime('now', 'localtime') WHERE id = OLD.id;
        END;
    """)
    conn.commit()
    conn.close()

# Initialize DB on start and before requests (essential for Vercel /tmp setup)
@app.before_request
def before_request():
    init_db()

@app.route('/')
def home():
    """Serves the frontend dashboard."""
    if os.path.exists('index.html'):
        return send_file('index.html')
    else:
        return "index.html not found", 404

@app.route('/api/add_data', methods=['GET', 'POST'])
def add_data():
    """Endpoint to add sensor readings. Supports GET/POST, URL parameters, form data, and JSON payloads."""
    temp = None
    hum = None
    
    # 1. Check GET query params
    if 'temperature' in request.args:
        temp = request.args.get('temperature')
    elif 'temp' in request.args:
        temp = request.args.get('temp')
        
    if 'humidity' in request.args:
        hum = request.args.get('humidity')
    elif 'hum' in request.args:
        hum = request.args.get('hum')
        
    # 2. Check POST form-data or JSON
    if temp is None or hum is None:
        if request.is_json:
            data = request.get_json()
            temp = data.get('temperature') or data.get('temp')
            hum = data.get('humidity') or data.get('hum')
        elif request.form:
            temp = request.form.get('temperature') or request.form.get('temp')
            hum = request.form.get('humidity') or request.form.get('hum')

    if temp is None or hum is None:
        return jsonify({'status': 'error', 'message': 'Missing parameter: temperature or humidity.'}), 400

    try:
        temp = round(float(temp), 1)
        hum = round(float(hum), 1)
    except ValueError:
        return jsonify({'status': 'error', 'message': 'Invalid numeric value for temperature or humidity.'}), 400

    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO sensors (temperature, humidity) VALUES (?, ?)", (temp, hum))
        conn.commit()
        last_id = cursor.lastrowid
        conn.close()
        
        # Reload model if data file updated
        classifier.load_model()
        health_status = classifier.predict(temp, hum)
        return jsonify({
            'status': 'success',
            'message': 'Data logged successfully.',
            'data': {
                'id': last_id,
                'temperature': temp,
                'humidity': hum,
                'time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'health_status': health_status
            }
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': f'Database operation failed: {str(e)}'}), 500

@app.route('/api/get_data', methods=['GET'])
def get_data():
    """Returns the latest 50 records in ascending order."""
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Query latest 50, then sort ascending for graphing timeline compatibility
        cursor.execute("""
            SELECT * FROM (
                SELECT id, temperature, humidity, time FROM sensors ORDER BY id DESC LIMIT 50
            ) ORDER BY id ASC
        """)
        rows = cursor.fetchall()
        conn.close()
        
        # Reload model if data file updated
        classifier.load_model()
        data = []
        for row in rows:
            t = round(float(row['temperature']), 1)
            h = round(float(row['humidity']), 1)
            health_status = classifier.predict(t, h)
            data.append({
                'id': row['id'],
                'temperature': t,
                'humidity': h,
                'time': row['time'],
                'health_status': health_status
            })
            
        return jsonify(data)
    except Exception as e:
        return jsonify({'status': 'error', 'message': f'Database operation failed: {str(e)}'}), 500

if __name__ == '__main__':
    print("AIoT Server running on http://127.0.0.1:5000")
    app.run(host='127.0.0.1', port=5000, debug=True)
