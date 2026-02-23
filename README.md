# StegoScan

Hide UPI payment QR codes inside any photo using LSB steganography. The hidden data is invisible; a scanner extracts it and regenerates the scannable QR.

## What it does

- **Generate:** Upload your photo + PhonePe/GPay QR image. The app hides the UPI string in the image and returns a normal-looking PNG.
- **Scan:** Upload the encrypted photo. The app extracts the UPI data and shows a scannable QR. Scan with your phone to pay.

## Quick start

### Prerequisites

- Python 3.12+
- Node 18+
- **Redis** (for job queue and rate limiting). Must be running before using Generate/Scan.
- System library for QR decoding: **libzbar** (required by `pyzbar`)
  - **Windows:** Install from [pyzbar docs](https://pypi.org/project/pyzbar/) or use WSL.
  - **macOS:** `brew install zbar`
  - **Linux:** `sudo apt-get install libzbar0`

### Run Redis (required for Generate/Scan)

The app connects to Redis at `localhost:6379` by default. Start Redis first:

- **Docker (easiest on Windows):**  
  `docker run -d -p 6379:6379 --name redis redis:7-alpine`  
  (Stop with `docker stop redis`, start again with `docker start redis`.)
- **From this repo:**  
  `docker-compose up -d redis`  
  (Starts only the Redis service; API and frontend you run locally.)
- **Windows without Docker:** Install [Memurai](https://www.memurai.com/) (Redis-compatible) or use WSL and run Redis there.

If Redis is not running, the API will still start; `GET /api/v1/health` will show `"redis": "disconnected"`. Generate and Scan will fail until Redis is up.

### Backend

Use a **virtual environment** so pip does not touch system Python (avoids permission errors and the `WinError 2` / `qr.exe` / `websockets.exe` issue on Windows).

```bash
cd backend
python -m venv venv
# Windows: activate then use venv's pip (so packages install into venv, not C:\Python312):
venv\Scripts\activate
pip install -r requirements.txt
# If pip still uses system Python, use the venv pip explicitly:
# venv\Scripts\pip.exe install -r requirements.txt

copy .env.example .env
# Edit .env if Redis is not on localhost:6379

# Run the API (from backend folder; use the venv's Python so FastAPI is found):
# Git Bash:
venv/Scripts/python.exe -m uvicorn app.main:app --reload --port 8000
# Or activate first: source venv/Scripts/activate  then: uvicorn app.main:app --reload --port 8000
```

On Windows, if `pip install` still fails with "cannot find the file specified" for something in `C:\Python312\Scripts`, your shell is using system pip. Run this instead (from `backend`):

- **Cmd or PowerShell:** `venv\Scripts\python.exe -m pip install -r requirements.txt`
- **Git Bash:** use forward slashes: `venv/Scripts/python.exe -m pip install -r requirements.txt`

If you see "No matching distribution found for fastapi", the venv may be using an old Python or pip. From `backend` run:
`venv/Scripts/python.exe --version` (need 3.8+), then `venv/Scripts/python.exe -m pip install --upgrade pip`, then install again. If Python is old, recreate the venv with a newer one (e.g. on Windows: `py -3.12 -m venv venv`).

In a second terminal (Celery worker), activate the same venv then:

```bash
cd backend
venv\Scripts\activate   # Windows (or source venv/bin/activate on macOS/Linux)
celery -A app.workers.tasks worker --loglevel=info
```

**Windows:** The default worker pool can hit "Access is denied" errors. Use the solo pool so tasks actually run:
```bash
venv/Scripts/python.exe -m celery -A app.workers.tasks worker --loglevel=info --pool=solo
```

### Frontend

```bash
cd frontend
npm install
npm start
```

Open http://localhost:3000. Set `REACT_APP_API_URL=http://localhost:8000` if the API is elsewhere.

### Run everything with Docker

```bash
docker-compose up
```

- API: http://localhost:8000  
- Frontend: http://localhost:3000  

## Project structure

- **backend/** — FastAPI app: routes, services, repositories, utils (steganography, QR read/generate), Celery workers, Redis for jobs and rate limiting.
- **frontend/** — React app: Home, Generate, Scan pages; API client in `src/services/api.js`.

## API

- `POST /api/v1/generate` — Form: `user_photo`, `qr_image`. Returns `{ job_id, status }`. Poll `GET /api/v1/jobs/{job_id}` for result (image when complete).
- `POST /api/v1/scan` — Form: `encrypted_photo`. Returns `{ job_id, status }`. Poll `GET /api/v1/jobs/{job_id}` for result (QR image when complete).
- `GET /api/v1/health` — Health check and Redis status.

## Tests

```bash
cd backend
pytest tests/ -v
```

Requires Redis running (or use a fake in tests).
