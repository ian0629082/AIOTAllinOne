# Proposal: Phase 1 - PHP + SQLite3 + Highcharts.js Dashboard

**Change ID:** `ON-00001`
**Created:** 2026-07-28
**Status:** Archived

---

## Problem Statement

We want to build an AIoT environment monitoring and health assessment system. The first step is to establish a basic data storage pipeline and a real-time visualization dashboard to display temperature and humidity logs.

## Proposed Solution

1. **Database**: Use a local SQLite3 database (`aiotdb.db`) with a `sensors` table containing temperature, humidity, and timestamps.
2. **Backend (PHP)**:
   - Provide a database initialization script `init_db.php`.
   - Provide `addData.php` to insert sensor data via query parameters.
   - Provide `getData.php` to fetch records in JSON format.
3. **Frontend (index.html)**:
   - Use Highcharts.js to render real-time temperature and humidity line charts.
   - Implement a mock sensor button in the dashboard to generate random readings and call `addData.php` via AJAX, enabling testing without physical hardware.
   - Implement client-side routing (views) to switch between the Live Dashboard, Manual Logger, and Historical Data logs.

## Scope

### In Scope
- Setup of SQLite3 database `aiotdb.db` and table `sensors`.
- Implementation of `init_db.php`, `addData.php`, and `getData.php`.
- Dashboard HTML page featuring responsive layout, dark theme, client-side view routing, and Highcharts.js chart integration.
- Client-side auto-polling to refresh the dashboard chart every 5 seconds.
- Simulated sensor interface in `index.html`.

### Out of Scope
- Python Flask backend (deferred to `ON-00002`).
- Machine Learning health prediction (deferred to `ON-00003`).
- User authentication and persistent sessions.

## Impact Analysis

| Component | Change Required | Details |
|-----------|-----------------|---------|
| Database  | Yes (New)       | Create `aiotdb.db` with `sensors` table. |
| Backend   | Yes (New)       | Write PHP API scripts `init_db.php`, `addData.php`, `getData.php`. |
| Frontend  | Yes (New)       | Write `index.html` with client-side controller and Highcharts. |

## Success Criteria

- [x] `init_db.php` creates the SQLite3 database and table without errors.
- [x] Calling `addData.php?temperature=25.5&humidity=60` successfully stores data in `aiotdb.db`.
- [x] Calling `getData.php` returns a valid JSON array of records.
- [x] `index.html` loads successfully, renders the charts, and updates dynamically when the simulation button is clicked.

## Risks & Mitigations

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| PHP not globally installed | High | Medium | Verify PHP script syntax locally, and provide instructions to run it via local server (e.g. `php -S localhost:8000`). |

---

## Archive Information

**Archived:** 2026-07-28 14:48
**Duration:** 0 days
**Outcome:** Successfully implemented Phase 1 files.

### Files Modified
- `init_db.php`
- `addData.php`
- `getData.php`
- `index.html`

### Specs Updated
- `openspec/specs/sensors.md`
