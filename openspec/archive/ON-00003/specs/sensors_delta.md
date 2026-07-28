# Delta: Sensors Specification - Health Status Model

**Change ID:** `ON-00003`
**Affects:** API payload schemas and health rating rules.

---

## ADDED

### Requirement: Model Training
A training pipeline takes `health_data.csv` (with headers: `temperature`, `humidity`, `health_status`) to export a serialized model `health_classifier.joblib`.

### Requirement: Health Status Forecasting
The system automatically classifies environmental state into health alerts.

#### API Contract - `/api/get_data`
- **Response Format**: JSON Array of records
  - Format updated to include `health_status` forecast field:
    `[{"id": 1, "temperature": 25.5, "humidity": 60.0, "time": "2026-07-28 14:00:00", "health_status": "Excellent"}]`

---

## MODIFIED

### Requirement: Live Dashboard Controller
Frontend UI displays:
- Real-time "Health Status" gauge or badge representing the latest status class forecast.
- Alert categories styled dynamically.
