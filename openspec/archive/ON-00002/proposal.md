# Proposal: Phase 2 - Flask + SQLite3 Backend Migration

**Change ID:** `ON-00002`
**Created:** 2026-07-28
**Status:** Archived

---

## Problem Statement

To prepare for Phase 3's Machine Learning analysis, we need to migrate the backend server from PHP to Python (Flask), which provides native integration with data science and machine learning libraries like scikit-learn.

## Proposed Solution

1. **Flask Application (`app.py`)**: Create a Python Flask web server.
2. **REST Endpoints**:
   - Re-implement `addData.php` logic as a Flask route `/api/add_data` (accepting POST/GET).
   - Re-implement `getData.php` logic as a Flask route `/api/get_data` (returning JSON array of latest 50 records from `aiotdb.db`).
   - Serve the frontend `index.html` file via Flask static route `/` or standard template rendering.
3. **Frontend Compatibility**: Update `index.html` fetch calls to target Flask endpoints `/api/add_data` and `/api/get_data` instead of PHP files.

## Scope

### In Scope
- Creating Flask server `app.py` utilizing Python's built-in `sqlite3` library.
- Transitioning backend endpoints to python routes `/api/add_data` and `/api/get_data`.
- Updating JavaScript in `index.html` to query Flask backend API endpoints.

### Out of Scope
- AI/ML Model training (deferred to `ON-00003`).

## Success Criteria

- [x] Flask app starts successfully and listens on `localhost:5000`.
- [x] Calling `/api/add_data?temperature=25.5&humidity=60` updates SQLite3 database.
- [x] Calling `/api/get_data` returns identical JSON schema to Phase 1.
- [x] The dashboard `index.html` loads and updates in real-time when served by the Flask app.

---

## Archive Information

**Archived:** 2026-07-28 14:50
**Duration:** 0 days
**Outcome:** Successfully migrated PHP backend to Flask server.

### Files Modified
- `app.py`
- `index.html`

### Specs Updated
- `openspec/specs/sensors.md`
