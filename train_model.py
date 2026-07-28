import os
import csv
import random
import json
import math

CSV_FILE = 'health_data.csv'
MODEL_FILE = 'health_classifier.json'

def generate_mock_csv():
    """Generates a synthetic health_data.csv file if it doesn't exist."""
    print(f"'{CSV_FILE}' not found. Generating a mock dataset with 300 records...")
    
    headers = ['temperature', 'humidity', 'health_status']
    rows = []
    
    # Generate 300 data points with logical classifications
    for _ in range(300):
        # Temp: 10 to 45°C
        temp = round(random.uniform(10.0, 45.0), 1)
        # Hum: 15 to 95%
        hum = round(random.uniform(15.0, 95.0), 1)
        
        # Classification rules for synthetic training
        if temp >= 38.0:
            status = 'Extreme Heat Warning'
        elif temp >= 32.0 and hum >= 65.0:
            status = 'Heat Stroke Risk'
        elif temp < 15.0:
            status = 'Cold Alert'
        elif hum < 30.0:
            status = 'Dry Air Alert'
        elif 18.0 <= temp <= 27.0 and 40.0 <= hum <= 65.0:
            status = 'Comfortable'
        else:
            status = 'Moderate'
            
        rows.append([temp, hum, status])
        
    with open(CSV_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)
    print(f"Created synthetic training dataset: {CSV_FILE}")

def train_model():
    """Trains a K-Nearest Neighbors Classifier in pure Python and exports normalization parameters + data points."""
    if not os.path.exists(CSV_FILE):
        generate_mock_csv()
        
    # Read training data
    points = []
    temps = []
    hums = []
    
    with open(CSV_FILE, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        next(reader) # skip headers
        for row in reader:
            if len(row) >= 3:
                temp = float(row[0])
                hum = float(row[1])
                status = row[2]
                points.append({
                    'temperature': temp,
                    'humidity': hum,
                    'health_status': status
                })
                temps.append(temp)
                hums.append(hum)
                
    if not points:
        print("Error: No training data found in CSV.")
        return

    # Normalization parameters (Min-Max Scaling)
    min_temp, max_temp = min(temps), max(temps)
    min_hum, max_hum = min(hums), max(hums)
    
    # Avoid division by zero
    range_temp = (max_temp - min_temp) if (max_temp - min_temp) > 0 else 1.0
    range_hum = (max_hum - min_hum) if (max_hum - min_hum) > 0 else 1.0
    
    # Save normalized dataset representation
    normalized_points = []
    for pt in points:
        norm_t = (pt['temperature'] - min_temp) / range_temp
        norm_h = (pt['humidity'] - min_hum) / range_hum
        normalized_points.append([norm_t, norm_h, pt['health_status']])
        
    model_data = {
        'metadata': {
            'algorithm': 'K-Nearest Neighbors (Pure Python)',
            'k': 5,
            'min_temp': min_temp,
            'max_temp': max_temp,
            'min_hum': min_hum,
            'max_hum': max_hum
        },
        'data': normalized_points
    }
    
    # Save model as JSON
    with open(MODEL_FILE, 'w', encoding='utf-8') as f:
        json.dump(model_data, f, indent=2)
        
    print(f"Model saved successfully to '{MODEL_FILE}'.")
    print(f"Total training points: {len(points)}")
    print(f"Temperature bounds: {min_temp}°C to {max_temp}°C")
    print(f"Humidity bounds: {min_hum}% to {max_hum}%")

if __name__ == '__main__':
    train_model()
