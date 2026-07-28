# Sensors Specification

This specification defines the database schema and API contracts for the AIoT environmental sensor monitoring system.

## Database Storage
The system stores sensor measurements in a SQLite3 database named `aiotdb.db`.

### Table: `sensors`
- `id` (INTEGER, PRIMARY KEY, AUTOINCREMENT)
- `humidity` (REAL, DEFAULT 0, representing humidity percentage 0-100)
- `temperature` (REAL, DEFAULT 0, representing temperature in Celsius)
- `time` (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP, auto-filled on creation and updated automatically via trigger on change)

---

## Data Ingestion API
Endpoint `/api/add_data` allows external client/sensors to upload environmental readings.

### API Contract
- **Method**: GET or POST
- **Parameters**:
  - `temperature` (or `temp`): decimal degrees
  - `humidity` (or `hum`): decimal percentage
- **Response Format**: JSON
  - Success: `{"status": "success", "message": "Data added successfully.", "data": {"temperature": X, "humidity": Y, "health_status": "Comfortable"}}`
  - Error: `{"status": "error", "message": "<error_message>"}`

---

## Data Retrieval API
Endpoint `/api/get_data` fetches historical data.

### API Contract
- **Method**: GET
- **Response Format**: JSON Array of records
  - Sample: `[{"id": 1, "temperature": 25.5, "humidity": 60.0, "time": "2026-07-28 14:00:00", "health_status": "Comfortable"}]`
  - Returns up to latest 50 records sorted by ID ascending, complete with AI health forecast classifications.

---

## AI Health Classification Model
- **Mechanism**: A K-Nearest Neighbors (KNN) Classifier implemented in pure Python.
- **Normalizations**: Min-max scaling of input features using boundaries learned from training data in `health_data.csv`.
- **Outputs**:
  - `Comfortable`
  - `Moderate`
  - `Dry Air Alert`
  - `Cold Alert`
  - `Heat Stroke Risk`
  - `Extreme Heat Warning`

---

## Live Dashboard Controller
The page `index.html` serves as a user interface showing charts and logging logs. It is served statically by the Flask server route `/`.

### UI Capabilities
- Live line chart for temperature and humidity via Highcharts.js.
- View router (tabs) supporting:
  - **Dashboard**: Highcharts views and active **AI Health Forecast** indicators with dynamic warning colors (Green/Orange/Red).
  - **Manual Control**: Simulation panel to send mock data to `/api/add_data`.
  - **Data Logs**: Table of historical values including health forecast column.
- Real-time polling: Chart fetches data from `/api/get_data` every 5 seconds.
