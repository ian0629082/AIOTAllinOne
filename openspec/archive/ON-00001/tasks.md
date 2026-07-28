# Implementation Tasks: Phase 1 - PHP + SQLite3 + Highcharts.js Dashboard

**Change ID:** `ON-00001`

---

## Phase 1: Database Setup

- [x] 1.1 Create `init_db.php` script to build `aiotdb.db` and the `sensors` table.
- [x] 1.2 Verify database creation by executing `init_db.php` or using a Python/SQLite inspector.

**Quality Gate:**
- [x] Database file `aiotdb.db` is successfully generated.
- [x] Table `sensors` exists with columns: `id`, `humidity`, `temperature`, `time`.

---

## Phase 2: Backend PHP API

- [x] 2.1 Implement `addData.php` to receive parameters `temperature` and `humidity` and insert them into the DB.
- [x] 2.2 Implement `getData.php` to fetch latest 50 records sorted chronologically and return JSON.
- [x] 2.3 Verify `addData.php` and `getData.php` using curl or browser requests.

**Quality Gate:**
- [x] APIs return correct HTTP headers (e.g., `Content-Type: application/json`).
- [x] Success/error states are properly structured in JSON.

---

## Phase 3: Frontend Interface

- [x] 3.1 Implement `index.html` with responsive glassmorphism styles, dark theme, and Outfit font.
- [x] 3.2 Add client-side view routing (Dashboard vs. Manual Control vs. Data Logs).
- [x] 3.3 Integrate Highcharts.js to display temperature and humidity trends.
- [x] 3.4 Add manual simulation controls to POST data to `addData.php` and auto-refresh the chart.

**Quality Gate:**
- [x] Highcharts renders without javascript errors.
- [x] Fetch calls to `getData.php` and `addData.php` complete successfully.

---

## Completion Checklist

- [x] All code implemented and verified.
- [x] Local PHP server runs the application correctly.
- [x] Ready for `/openspec-archive ON-00001`.
