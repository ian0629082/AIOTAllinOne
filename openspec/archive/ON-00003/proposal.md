# Proposal: Phase 3 - AI/ML Health Status Classifier

**Change ID:** `ON-00003`
**Created:** 2026-07-28
**Status:** Archived

---

## Problem Statement

We want to add intelligent health analysis to our AIoT dashboard. Using temperature and humidity, we aim to forecast "health status" (e.g. comfort levels or environmental health risk scores) based on historical mapping provided in a user CSV dataset.

## Proposed Solution

1. **Model Training (`train_model.py`)**:
   - Parse training dataset from user-provided CSV (`health_data.csv`) consisting of columns like `temperature`, `humidity`, and `health_status`.
   - Train a simple Machine Learning model (e.g. Scikit-learn Random Forest, Decision Tree, or KNN classifier).
   - Export/serialize the trained model (e.g., to `health_classifier.joblib`).
2. **Backend API Integration (`app.py`)**:
   - Load the trained model on Flask startup.
   - Update `/api/get_data` to automatically run prediction on the retrieved sensors' readings.
   - Or introduce a new endpoint `/api/predict_health` to evaluate arbitrary temperature/humidity inputs.
3. **Frontend Presentation (`index.html`)**:
   - Displays the current forecasted health status (e.g., "Good Health Status", "Heat Risk", "Dry Comfort Alert") with clear color badges (green/yellow/red).
   - Real-time gauge or badge reflecting the model prediction output alongside the temperature/humidity metrics.

## Scope

### In Scope
- Training pipeline script `train_model.py`.
- Model serialization and loading inside Flask `app.py`.
- Updating database scheme or API JSON structure to return prediction results.
- Frontend badges, colors, and dashboard updates showing health classification.

### Out of Scope
- Complex neural networks or hosting external AI models (simple local scikit-learn is sufficient).

## Success Criteria

- [x] Model trains successfully using the CSV file and exports `health_classifier.json` (using pure-Python KNN to bypass scikit-learn DLL import issues).
- [x] Flask app loads model on startup.
- [x] Sensor readings API endpoints return predicting outcomes for health status.
- [x] Frontend displays the correct health status and appropriate color warnings.

---

## Archive Information

**Archived:** 2026-07-28 15:00
**Outcome:** Successfully integrated K-Nearest Neighbors Health status forecasting.

### Files Modified
- `train_model.py`
- `app.py`
- `index.html`

### Specs Updated
- `openspec/specs/sensors.md`
