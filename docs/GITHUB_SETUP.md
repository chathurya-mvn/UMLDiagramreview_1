# GitHub setup — DiagramMind AI Phase 1

This is the original Phase 1 source (v0.1.0), with a GitHub-ready package and convenience Windows startup. It is not the v1.1.0 full application. Phase 1 provides project CRUD, requirement text storage, health checks and a fixed PlantUML sample. It does not have authentication or dynamic diagram generation; run only on localhost and do not store confidential information.

## Repository owner

1. Extract the ZIP and open its inner DiagramMind-AI folder (the folder containing README.md, backend/, frontend/ and .gitignore).
2. Install Git and create an empty private repository named DiagramMind-AI-Phase-1 in GitHub. Do not initialize it with additional README or .gitignore files.
3. Run these commands from the project root, replacing YOUR_USERNAME:

```powershell
git init
git add .
git status
git ls-files tools/plantuml.jar
git commit -m "Initial DiagramMind AI Phase 1"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/DiagramMind-AI-Phase-1.git
git push -u origin main
```

If needed, first configure your Git user name and email. Inspect the staged files to ensure no secrets or local data are included. If your destination repo already has a history, clone it and integrate into a new branch rather than force-pushing. Invite teammates in GitHub repository Settings → Collaborators.

## Teammate

Install Git and Python 3.11/3.12 with the Windows Python launcher. For the sample PlantUML diagnostic, also install Java 17/21 and Graphviz. The JAR is already bundled.

```powershell
git clone https://github.com/YOUR_USERNAME/DiagramMind-AI-Phase-1.git
cd DiagramMind-AI-Phase-1
.\start-local.bat
```

Keep the terminal open and navigate to http://127.0.0.1:8000. The default frontend is served directly; Node and npm are optional for editing/building the React development frontend. The local SQLite database is not tracked; each teammate gets their own database. No API key is required.

To pull changes, use git pull. To contribute, create a feature branch, commit and push it, and open a pull request. Do not push local data or credentials.

The GitHub repository hosts source code only, not a running website.
