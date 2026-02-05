# Repository Analysis and Refactor Plan

## 1. Current State Analysis

### 1.1. Folder Structure & Organization

The current repository structure is flat and cluttered, characteristic of a project that has grown from a set of scripts into a full application.

* **Root Directory**: Contains 90+ files, including:
  * **Core Scripts**: `analysis.py` (Main logic), `dashboard.py` (Legacy dashboard), `database.py`.
  * **Maintenance Scripts**: A multitude of `fix_*.py` and `test_*.py` files.
  * **Configuration**: `Dockerfile`, `docker-compose.yml`, `requirements.txt`.
* **`dashboard_app/`**: Contains the "Production" dashboard (`app.py`), but it relies on root files via `sys.path` hacking.
* **`Instructions/` & `memory-bank/`**: Evidence of AI-assisted development context.

### 1.2. Architecture Verification (`ARCHITECTURE.md` vs. Reality)

The `ARCHITECTURE.md` file describes a standard Flask application with:

* /`app/` package structure (routes, models, services).
* `migrations/` folder.
* Clear separation of concerns.

**Reality:**

* **No `app/` package**: The core logic is in `dashboard_app/app.py` (a huge monolithic file) and `analysis.py` (another huge monolithic file).
* **Implicit Usage**: The "Architecture" document is a *target state*, not the *current state*.

### 1.3. Code Quality & Maintainability

* **Monolithic Files**: `analysis.py` (>10k lines) and `dashboard_app/app.py` (>3k lines) contain mixed responsibilities (UI, Data Processing, Business Logic).
* **Path Dependencies**: `dashboard_app/app.py` modifies `sys.path` to import `database.py` and `tools.py` from the parent directory. This causes issues with:
  * IDE resolution (IntelliSense).
  * Docker containerization (requires copying files carefully).
  * Testing (imports break if run from wrong dir).
* **Ad-Hoc Fixes**: The presence of `fix_source_mapping.py`, `fix_dataframe_indexing.py`, etc., suggests that bugs were patched by adding new modules rather than fixing the core logic, leading to "spaghetti code".

---

### 1.4. Production Safety Analysis (Dokploy)

* **Deployment Method**: Docker Container via Dokploy.
* **Entry Point**: `entrypoint.sh` -> `gunicorn -c gunicorn.conf.py wsgi:application`.
* **Critical Dependencies**:
  * `Dockerfile` expects `database.py`, `tools.py`, `config.py` in the root.
  * `entrypoint.sh` checks for `dashboard_app/app.py` and `dashboard_app/data.db`.
  * **Implication**: Moving these files *will* break the production build immediately.

---

## 2. Refactoring Proposal (Revised for Production Safety)

We will adopt a **Non-Destructive, Progressive Refactor**.

### 2.1. Execution Plan

#### Phase 1: Safe Consolidation (No Production Impact)

**Goal**: Clean up the workspace without touching files used by the running container.

1. **Identify Non-Production Files**:
   * `fix_*.py` (Except `fix_source_mapping.py` if used).
   * `test_*.py` (All).
   * `debug_*.py`.
   * `analyze_*.py` (Unless used in `analysis.py`).
2. **Move to Subfolders**:
   * `scripts/maintenance/`: For one-off fix scripts.
   * `tests/`: For test scripts.
   * `archive/`: For clearly obsolete files.
3. **Verify**: Ensure `docker build` still passes (locally) after this cleanup.

#### Phase 2: Docker-Aware Restructuring (Big Bang)

**Goal**: Move production files (`tools.py`, `database.py`) to packages.

1. **Prepare Directory Structure**: Create `app/`, `app/core/`, etc.
2. **Move Files & Update Imports**: Move files and fix internal imports.
3. **Update `Dockerfile`**: Modify `COPY` commands to reflect the new structure.
4. **Update `wsgi.py`**: Point to the new app factory location.
5. **Local Test**: Run `docker build` and `docker run` locally to verify before pushing.

### 2.2. Target Directory Structure

```text
/
├── app/                        # Main Application Package
│   ├── __init__.py            # Flask App Factory
│   ├── core/                  # Core Business Logic (Refactored from analysis.py)
│   │   ├── __init__.py
│   │   ├── ai_wrapper.py      # OpenAI/Gemini wrapper
│   │   ├── data_processor.py  # Data cleaning/processing
│   │   └── analytics.py       # Math/Stats/Graphing logic
│   ├── web/                   # Web Interface (Refactored from dashboard_app)
│   │   ├── __init__.py
│   │   ├── dashboard.py       # Dash App instance
│   │   ├── callbacks.py       # Dash Callbacks
│   │   └── layout.py          # UI Layouts
│   ├── data/                  # Data Access Layer
│   │   ├── __init__.py
│   │   ├── database.py        # SQLAlchemy/DB connection
│   │   └── repositories.py    # Data access patterns
│   └── utils/                 # Shared Utilities
│       ├── __init__.py
│       ├── formatting.py
│       └── tools.py
├── scripts/                    # Standalone scripts (ETL, Maintenance)
│   ├── run_analysis.py        # Wrapper to run core logic
│   └── db_maintenance.py
├── tests/                      # Consolidated Tests
│   ├── unit/
│   └── integration/
├── config/                     # Configuration files
├── docker/                     # Docker specific files
│   ├── Dockerfile
│   └── entrypoint.sh
├── requirements.txt
└── run.py                      # Main Entry Point
```

### 2.3. Flowchart of Proposed Architecture

```mermaid
graph LR
    User --> Nginx
    Nginx --> RunPy[run.py]
    RunPy --> AppPackage["app/"]
  
    subgraph AppPkg[App Package]
        Web["web/"]
        Core["core/"]
        Data["data/"]
        Utils["utils/"]
    end
  
    Web --> Core
    Web --> Data
    Core --> Utils
    Core --> Data
```
