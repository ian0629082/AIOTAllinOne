# Delta: Sensors Specification - Flask Backend

**Change ID:** `ON-00002`
**Affects:** Backend routes for sensor data API.

---

## MODIFIED

### Requirement: Data Ingestion API
Endpoint changed from PHP backend to Flask route.

#### API Contract
- **Endpoint**: `/api/add_data`
- **Method**: GET or POST
- **Parameters**:
  - `temperature` (or `temp`): decimal degrees
  - `humidity` (or `hum`): decimal percentage
- **Response Format**: JSON
  - Success: `{"status": "success", "message": "Data added successfully.", "data": {"temperature": X, "humidity": Y}}`

---

### Requirement: Data Retrieval API
Endpoint changed from PHP backend to Flask route.

#### API Contract
- **Endpoint**: `/api/get_data`
- **Method**: GET
- **Response Format**: JSON Array of records
  - Format remains identical: `[{"id": 1, "temperature": 25.5, "humidity": 60.0, "time": "2026-07-28 14:00:00"}]`

---

### Requirement: Live Dashboard Controller
The page `index.html` is now served statically by Flask route `/` and targets Flask endpoints.
- Fetch paths modified to use `/api/add_data` and `/api/get_data`.
