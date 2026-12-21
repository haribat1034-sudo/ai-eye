# Drishti AI - Explainable Retinal Screening

Frontend (single-page app with animated logo intro) + small Flask backend.

```
frontend/index.html   the whole prototype UI
frontend/logo.html    standalone logo
backend/app.py        Flask server: serves the frontend + /api/records (SQLite)
backend/requirements.txt
```

## Run

```bash
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://localhost:5000 (needs internet for Tailwind and Google Fonts CDNs).

## About the backend

The prototype's screening analysis runs in the browser and saves its data in
`localStorage`; it does not call the API yet. `/api/health` and `/api/records`
(GET, POST, GET by id, DELETE) are ready to connect, for example:

```js
fetch('/api/records', {method:'POST', headers:{'Content-Type':'application/json'},
  body: JSON.stringify({patientId:'P-001', grade:2})});
```

## GitHub Pages (frontend only)

Pages serves static files only, so the backend will not run there. For a
front-end-only demo, copy `frontend/index.html` to the repo root.

Academic prototype for demonstration only - not a medical device.
