# Delta: Sensors Specification

**Change ID:** `ON-00001`
**Affects:** Database schema and REST endpoints for sensor logging.

---

## ADDED

### Requirement: Database Storage
The system stores sensor measurements in a SQLite3 database named `aiotdb.db`.

#### Table: `sensors`
- `id` (INTEGER, PRIMARY KEY, AUTOINCREMENT)
- `humidity` (REAL, DEFAULT 0, representing humidity percentage 0-100)
- `temperature` (REAL, DEFAULT 0, representing temperature in Celsius)
- `time` (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP, auto-filled on creation)

---

### Requirement: Data Ingestion API
Endpoint `addData.php` allows external client/sensors to upload environmental readings.

#### API Contract
- **Method**: GET or POST
- **Parameters**:
  - `temperature` (or `temp`): decimal degrees
  - `humidity` (or `hum`): decimal percentage
- **Response Format**: JSON
  - Success: `{"status": "success", "message": "Data added successfully.", "data": {"temperature": X, "humidity": Y}}`
  - Error: `{"status": "error", "message": "<error_message>"}`

---

### Requirement: Data Retrieval API
Endpoint `getData.php` fetches historical data.

#### API Contract
- **Method**: GET
- **Response Format**: JSON Array of records
  - Sample: `[{"id": 1, "temperature": 25.5, "humidity": 60.0, "time": "2026-07-28 14:00:00"}]`
  - Returns up to latest 50 records sorted by ID ascending.

---

### Requirement: Live Dashboard Controller
The page `index.html` serves as a user interface showing charts and logging logs.

#### UI Capabilities
- Live line chart for temperature and humidity via Highcharts.js.
- View router (tabs) supporting:
  - **Dashboard**: Highcharts views.
  - **Manual Control**: Simulation panel to send mock data to `addData.php`.
  - **Data Logs**: Table of historical values.
- Real-time polling: Chart fetches data from `getData.php` every 5 seconds.
