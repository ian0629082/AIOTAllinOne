# Project Context

## Overview

AIoT environment monitoring and health assessment project. The project is split into three phases:
- **Phase 1 (ON-00001)**: PHP backend storing temperature & humidity in SQLite3, frontend in index.html with Highcharts.js displaying data and simulated sensor controller.
- **Phase 2 (ON-00002)**: Python Flask backend replacement with SQLite3, retaining the index.html frontend.
- **Phase 3 (ON-00003)**: Integrate AI/ML in the Flask backend to learn health status mapping based on a training CSV file and display predictions in the frontend.

## Tech Stack

| Layer | Phase 1 | Phase 2 & 3 |
|-------|---------|-------------|
| Framework | HTML5, Vanilla JS | Python Flask |
| Database | SQLite3 (aiotdb.db) | SQLite3 (aiotdb.db) |
| API | PHP REST API | Python Flask REST API |
| AI/ML | N/A | Scikit-learn (Classifier) |
| UI/UX | Highcharts.js, Vanilla CSS | Highcharts.js, Vanilla CSS |

## Architecture

```text
├── openspec/             # OpenSpec SDD framework configurations and specifications
├── aiotdb.db             # SQLite3 database (generated at runtime)
├── init_db.php           # DB Initialization script (Phase 1)
├── addData.php           # Insert record API (Phase 1)
├── getData.php           # Retrieve record API (Phase 1)
├── index.html            # Main frontend dashboard (Phase 1, 2, 3)
├── app.py                # Flask server (Phase 2 & 3)
└── model.py              # ML script for health learning (Phase 3)
```

## Coding Conventions

### Naming
- Files: `kebab-case` or standard extension patterns (`*.php`, `*.py`)
- Databases: `aiotdb.db`, table name `sensors`
- Feature IDs: `ON-xxxxx` (e.g., `ON-00001`, `ON-00002`, `ON-00003`)

### Quality Gates
- PHP: Syntax check via parser (if available)
- Python: Code passes basic execution checks
- HTML/JS: No console errors, valid Highcharts rendering
