# DiagramMind AI — Phase 1 / v0.1.0
Local development foundation, not the finished AI product. No authentication yet: do not expose to the internet or store confidential requirements.

## Windows PowerShell quick start (no Node or Docker required)
Install Python 3.11 or 3.12 with the Windows Python launcher (`py`). Open PowerShell in the cloned or extracted DiagramMind-AI folder:

```powershell
.\start-local.bat
```

The script creates a virtual environment, installs dependencies (internet required on the first setup), configures the bundled renderer and runs the backend. Open http://127.0.0.1:8000. API documentation: http://127.0.0.1:8000/docs. SQLite is created automatically in the repository root. Keep the terminal open; stop with Ctrl+C. Do not expose this unauthenticated Phase 1 development server outside localhost.

## PlantUML diagnostic

The MIT-licensed PlantUML JAR version 1.2025.4 and license are included under tools/. Install Java (JDK 17 or 21) and Graphviz (dot on PATH) to run the fixed sample. The Windows launcher configures PLANTUML_JAR automatically. Click Test PlantUML. It renders a fixed library use case, not diagrams from the entered requirements. Project CRUD works without Java or Graphviz; the diagnostic returns a controlled error if the renderer is missing.

Linux/macOS alternative:
```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
export PLANTUML_JAR="$PWD/tools/plantuml.jar"
cd backend
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## React development interface
With backend still running, open another terminal from the root:
```powershell
cd frontend
npm install
npm run dev
```
Open the URL printed by Vite (normally http://localhost:5173). `npm run build` checks TypeScript and builds the frontend. React dependencies could not be downloaded in the authoring environment; this build needs local verification.

## Docker + PostgreSQL (alternative)
From root: `docker compose up --build`. Open http://127.0.0.1:8000. This runs the dependency-light UI with PostgreSQL and the distribution PlantUML package. Docker and database integration have not been tested in the authoring environment. Verify the JAR path using `/api/health`. The Compose password is for local development only.

## Run tests
From root, `cd backend`, then `..\.venv\Scripts\python.exe -m pytest -q`. Tests use a separate temporary SQLite database.

## Scope and next gate
Phase 1: project CRUD, requirement text storage, health endpoint, fixed sample PlantUML adapter, React source and offline UI. GitHub-ready package verification: all 11 backend tests passed and the bundled PlantUML JAR produced the fixed sample SVG in Linux with Java and Graphviz installed. Pending verification: React compilation, Windows launcher execution, Docker/PostgreSQL, browser end-to-end testing. Phase 2 will add PDF/DOCX/TXT extraction and validation. Phase 3 adds actual LLM analysis. No fake AI generation is included.

## GitHub setup

See [GitHub upload and team setup](docs/GITHUB_SETUP.md). Git tracks the bundled PlantUML JAR, license and ready-to-serve frontend/offline UI. Local databases, virtual environments, API credentials and generated build files are ignored. This is a repository-ready packaging update; the application source remains Phase 1.
