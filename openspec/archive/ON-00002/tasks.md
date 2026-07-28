# Implementation Tasks: Phase 2 - Flask + SQLite3 Backend Migration

**Change ID:** `ON-00002`

---

## Phase 1: Flask Backend Server

- [x] 1.1 Create Flask entry point `app.py`.
- [x] 1.2 Implement route `/api/add_data` to parse temperature and humidity and write to SQLite `aiotdb.db`.
- [x] 1.3 Implement route `/api/get_data` to fetch latest 50 records from `aiotdb.db` and output JSON array.
- [x] 1.4 Implement route `/` to serve the static frontend `index.html`.

**Quality Gate:**
- [x] PyLint/flake8 checks pass.
- [x] Flask app executes without crash and connects to `aiotdb.db`.

---

## Phase 2: Frontend API Target Migration

- [x] 2.1 Update fetch urls in `index.html` from `addData.php` to `/api/add_data`.
- [x] 2.2 Update fetch urls in `index.html` from `getData.php` to `/api/get_data`.
- [x] 2.3 Verify page rendering and chart updates.

**Quality Gate:**
- [x] The dashboard updates successfully dynamically over Flask API.
- [x] Highcharts chart updates seamlessly with mock data generated.

---

## Completion Checklist

- [x] All code implemented and verified.
- [x] Ready for `/openspec-archive ON-00002`.
