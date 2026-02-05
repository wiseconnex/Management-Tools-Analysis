# Repository Analysis and Refactor Plan (Improved Version)

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Safely refactor the Management-Tools-Analysis repository from flat, monolithic structure to proper package architecture while maintaining production stability.

**Architecture:** Progressive refactoring with production safety gates, dependency mapping, and rollback capabilities.

**Tech Stack:** Python 3.11, Dash, SQLAlchemy, Gunicorn, Docker

---

## Executive Summary

The current repository suffers from:
- **Flat structure**: 90+ files in root directory
- **Monolithic code**: `analysis.py` (>10k lines), `dashboard_app/app.py` (>3k lines)
- **sys.path abuse**: 41 occurrences across 32 files (critical anti-pattern)
- **Docker lock-in**: Production deployment has HARDCODED paths in Dockerfile, entrypoint.sh, and gunicorn.conf.py

**Critical Risk**: Any direct file movement will IMMEDIATELY break production deployment.

**Approach**: Non-destructive, progressive refactoring with safety gates at each phase.

---

## 1. Current State Analysis

### 1.1. Folder Structure & Organization

The current repository structure is flat and cluttered, characteristic of a project that has grown from a set of scripts into a full application.

**Root Directory**: Contains 90+ files, including:
- **Core Scripts**: `analysis.py` (Main logic), `dashboard.py` (Legacy dashboard), `database.py`.
- **Maintenance Scripts**: A multitude of `fix_*.py` and `test_*.py` files.
- **Configuration**: `Dockerfile`, `docker-compose.yml`, `requirements.txt`.
- **`dashboard_app/`**: Contains "Production" dashboard (`app.py`), but it relies on root files via `sys.path` hacking.
- **`Instructions/` & `memory-bank/`**: Evidence of AI-assisted development context.

### 1.2. Architecture Verification (`ARCHITECTURE.md` vs. Reality)

The `ARCHITECTURE.md` file describes a standard Flask application with:
- `/app/` package structure (routes, models, services).
- `migrations/` folder.
- Clear separation of concerns.

**Reality:**
- **No `app/` package**: The core logic is in `dashboard_app/app.py` (a huge monolithic file) and `analysis.py` (another huge monolithic file).
- **Implicit Usage**: The "Architecture" document is a *target state*, not *current state*.

### 1.3. Code Quality & Maintainability

- **Monolithic Files**: `analysis.py` (>10k lines) and `dashboard_app/app.py` (>3k lines) contain mixed responsibilities (UI, Data Processing, Business Logic).
- **Path Dependencies**: `dashboard_app/app.py` modifies `sys.path` to import `database.py` and `tools.py` from the parent directory. This causes issues with:
  - IDE resolution (IntelliSense).
  - Docker containerization (requires copying files carefully).
  - Testing (imports break if run from wrong dir).
- **Ad-Hoc Fixes**: The presence of `fix_source_mapping.py`, `fix_dataframe_indexing.py`, etc., suggests that bugs were patched by adding new modules rather than fixing the core logic, leading to "spaghetti code".
- **sys.path Abuse**: **41 occurrences across 32 files** - every test file, debug script, and utility uses `sys.path.insert()` to fix imports.

### 1.4. Production Safety Analysis (Deploy)

**Deployment Method**: Docker Container via Dokploy.

**Entry Point**: `entrypoint.sh` -> `gunicorn -c gunicorn.conf.py wsgi:application`.

**Critical Dependencies** (HARDCODED paths):

**Dockerfile** (Lines 47-51):
```dockerfile
COPY --chown=dashuser:dashuser dashboard_app/ ./dashboard_app/
COPY --chown=dashuser:dashuser assets/ ./assets/
COPY --chown=dashuser:dashuser database.py ./
COPY --chown=dashuser:dashuser tools.py ./
COPY --chown=dashuser:dashuser config.py ./
COPY --chown=dashuser:dashuser dashboard_app/fix_source_mapping.py ./dashboard_app/
```

**entrypoint.sh** (Lines 75-84):
```bash
if [ -f "/app/dashboard_app/app.py" ]; then ...
if [ -f "/app/tools.py" ]; then ...
if [ -f "/app/database.py" ]; then ...
if [ -f "/app/dashboard_app/data.db" ]; then ...
if [ -f "/app/dashboard_app/notes_and_doi.db" ]; then ...
if [ -d "/app/assets" ]; then ...
```

**gunicorn.conf.py** (Lines 29-33):
```python
reload_extra_files = [
    'dashboard_app/app.py',
    'dashboard_app/tools.py',
    'database.py'
]
```

**wsgi.py**:
```python
from dashboard_app.app import server
```

**Implication**: Moving these files *will* break production build immediately.

### 1.5. Dependency Analysis (NEW)

**Critical Findings from codebase scan:**

**Files importing from `database.py` (9 total):**
1. `create_database.py` (root)
2. `dashboard_app/test_all_analyses.py`
3. `dashboard_app/test_bain_regression.py`
4. `dashboard_app/run_failing_query_test.py`
5. `dashboard_app/test_app_callback.py`
6. `dashboard_app/debug_graph_generation.py`
7. `dashboard_app/test_regression_fix.py`
8. `dashboard_app/app.py` (Production!)
9. `dashboard_app/debug_column_names.py`

**Files importing from `tools.py` (6 total):**
1. `data_processor.py` (root)
2. `analysis.py` (root - main analysis script!)
3. `dashboard_app/test_all_analyses.py`
4. `correlation.py` (root)
5. `analysis2.py` (root)
6. `dashboard_app/app.py` (Production!)

**Files using `sys.path` manipulation** (41 occurrences in 32 files):
- **ALL test files** in `dashboard_app/` use `sys.path.insert()`
- **ALL debug scripts** use `sys.path.append()`
- **ALL utility scripts** in `Utils/` use `sys.path.append()`
- `dashboard_app/app.py` uses it TWICE to import root modules

**Root Cause**: The project grew organically without proper package structure, leading to widespread import hacking.

---

## 2. Refactoring Proposal (Improved with Production Safety)

### 2.1. Core Principles

1. **Safety First**: Never break production without a rollback plan
2. **Progressive Migration**: Change one layer at a time with verification gates
3. **No sys.path Abuse**: Eliminate all `sys.path` manipulations through proper package structure
4. **Backward Compatibility**: Maintain existing APIs during migration
5. **Test-Driven**: Each phase must have passing tests before proceeding

### 2.2. Execution Plan (Enhanced)

#### Phase 0: Pre-Flight Safety Checks (NEW)

**Goal**: Establish baseline and prepare rollback strategy before any changes.

**Files:**
- Modify: `docs/refactor/safety_checklist.md` (create)
- Test: Create backup of Docker configuration

**Step 1: Document Current State**

Create comprehensive documentation of:
- All file dependencies (from analysis above)
- Current Docker build process
- All HARDCODED paths in production files
- Database file locations and sizes

```bash
# Save current state
cd /Users/dimar/Documents/python-code/MTSA/Management-Tools-Analysis
docker build -t management-tools-analysis:baseline .
docker run --rm management-tools-analysis:baseline python -c "import sys; print(sys.path)"
```

**Step 2: Create Rollback Branch**

```bash
git checkout -b refactor-safe-backup
git push origin refactor-safe-backup  # Tag this as safe point
```

**Step 3: Verify Current Build**

```bash
docker build -t management-tools-analysis:test .
docker run --rm -p 8051:8050 management-tools-analysis:test
curl -f http://localhost:8051/health
```

**Expected**: Current build passes, health check succeeds.

**Step 4: Tag Safe State**

```bash
git tag -a pre-refactor-baseline -m "Safe baseline before refactoring"
git push origin pre-refactor-baseline
```

---

#### Phase 1: Package Structure Foundation (No Production Impact)

**Goal**: Create new package structure without moving production files yet.

**Files:**
- Create: `app/__init__.py`, `app/core/__init__.py`, `app/web/__init__.py`, `app/data/__init__.py`, `app/utils/__init__.py`
- Modify: Update imports in non-production files only

**Step 1: Create Package Skeleton**

```bash
mkdir -p app/{core,web,data,utils}
touch app/__init__.py app/core/__init__.py app/web/__init__.py
touch app/data/__init__.py app/utils/__init__.py
```

**Step 2: Add `__init__.py` Content**

`app/__init__.py`:
```python
"""
Management Tools Analysis Application Package
"""

__version__ = "1.0.0"
```

**Step 3: Update pytest.ini**

```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short --cov=app --cov-report=html
```

**Step 4: Move Non-Production Tests**

```bash
mkdir -p tests/{unit,integration}
mv dashboard_app/test_*.py tests/integration/
mv test_*.py tests/unit/ 2>/dev/null || true
```

**Step 5: Move Utility Scripts**

```bash
mkdir -p scripts/maintenance
mv fix_*.py scripts/maintenance/ 2>/dev/null || true
mv debug_*.py scripts/maintenance/ 2>/dev/null || true
```

**Step 6: Create `run.py` Entry Point**

`run.py`:
```python
#!/usr/bin/env python3
"""
Main entry point for Management Tools Analysis application.
Supports both dashboard and analysis modes.
"""

import sys
import argparse

def main():
    parser = argparse.ArgumentParser(description="Management Tools Analysis")
    parser.add_argument('--mode', choices=['dashboard', 'analysis'], default='dashboard',
                       help='Run mode: dashboard or analysis')
    parser.add_argument('--port', type=int, default=8050,
                       help='Port to run dashboard on')

    args = parser.parse_args()

    if args.mode == 'dashboard':
        from app.web.dashboard import create_app
        app = create_app()
        app.run(host='0.0.0.0', port=args.port, debug=False)
    elif args.mode == 'analysis':
        from scripts.run_analysis import main as analysis_main
        analysis_main()

if __name__ == '__main__':
    main()
```

**Step 7: Verify Production Still Works**

```bash
docker build -t management-tools-analysis:test .
docker run --rm management-tools-analysis:test
curl -f http://localhost:8050/health
```

**Expected**: Build passes, health check succeeds (no production impact).

**Step 8: Commit**

```bash
git add app/ tests/ scripts/ run.py pytest.ini
git commit -m "refactor(phase1): create package structure foundation"
```

---

#### Phase 2: Eliminate sys.path Abuse (Low Risk)

**Goal**: Remove all `sys.path` manipulations by creating proper imports.

**Files:**
- Modify: All files using `sys.path` (32 files total)
- Test: Run all tests after each file group

**Step 1: Group Files by Type**

```bash
# Test files in dashboard_app/
TEST_FILES=$(find dashboard_app -name "test_*.py" -o -name "*_test.py")

# Debug files
DEBUG_FILES=$(find . -name "debug_*.py")

# Utility scripts
UTIL_FILES=$(find Utils scripts -name "*.py")
```

**Step 2: Fix Test Files (batch)**

For each test file, replace:

```python
# BEFORE (WRONG)
import sys
sys.path.insert(0, os.path.dirname(__file__))
from database import get_database_manager

# AFTER (CORRECT)
from app.data.database import get_database_manager
```

**Example: `dashboard_app/test_all_analyses.py`**

```python
# Line 8-16: Remove sys.path manipulation
# Line 17: from database import get_database_manager
# Change to: from app.data.database import get_database_manager
# Line 16: from tools import tool_file_dic
# Change to: from app.utils.tools import tool_file_dic
```

**Step 3: Fix Utility Scripts**

For each utility script in `Utils/` and `scripts/`, replace:

```python
# BEFORE (WRONG)
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))

# AFTER (CORRECT)
from pathlib import Path
import sys

# Add project root to sys.path at import time
PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

# Then use absolute imports
from app.data.database import get_database_manager
```

**Step 4: Fix `dashboard_app/app.py` (Production file - CAREFUL)**

Current problematic lines 27, 34:

```python
# Lines 27, 34: Remove these
# sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# sys.path.insert(0, os.path.dirname(__file__))

# Update imports (lines 35-36):
from app.data.database import get_database_manager
from app.utils.tools import tool_file_dic, get_tool_options, translate_tool_key, get_tool_name
```

**Step 5: Update Non-Production Root Files**

Files to fix:
- `analysis.py`: `from app.utils.tools import tool_file_dic`
- `data_processor.py`: `from app.utils.tools import tool_file_dic`
- `correlation.py`: `from app.utils.tools import tool_file_dic`
- `analysis2.py`: `from app.utils.tools import tool_file_dic`
- `create_database.py`: `from app.data.database import get_database_manager`

**Step 6: Create Symbolic Links for Testing (TEMPORARY)**

```bash
# Create temporary structure for imports to work
cd app
ln -s ../database.py data/database.py
ln -s ../tools.py utils/tools.py
ln -s ../config.py utils/config.py
```

**Step 7: Verify All Tests Pass**

```bash
python -m pytest tests/ -v
python -m pytest dashboard_app/test_*.py -v
```

**Expected**: All tests pass (some may fail if they rely on old structure, fix iteratively).

**Step 8: Commit**

```bash
git add -A
git commit -m "refactor(phase2): eliminate sys.path abuse"
```

---

#### Phase 3: Extract Core Logic (Medium Risk)

**Goal**: Move core business logic from `analysis.py` to `app/core/` without breaking existing scripts.

**Files:**
- Create: `app/core/data_processor.py`, `app/core/analytics.py`, `app/core/ai_wrapper.py`
- Modify: Update `analysis.py` to use new modules
- Test: Run `analysis.py` in both modes

**Step 1: Analyze `analysis.py` Structure**

```bash
# Identify main functions and classes in analysis.py
grep -n "^def \|^class " analysis.py | head -30
```

**Step 2: Create `app/core/data_processor.py`**

Extract data cleaning, processing functions from `analysis.py`:

```python
"""
Data processing core logic extracted from analysis.py
"""

def clean_dataframe(df, keyword: str) -> pd.DataFrame:
    """Clean and validate input dataframe."""
    # Extracted from analysis.py lines 100-250
    pass

def normalize_data(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize time series data to common index."""
    # Extracted from analysis.py lines 300-450
    pass

def process_source_data(source: str, data: dict) -> pd.DataFrame:
    """Process raw data from specific source."""
    # Extracted from analysis.py lines 500-700
    pass
```

**Step 3: Create `app/core/analytics.py`**

Extract statistical and analytical functions:

```python
"""
Statistical analysis core logic extracted from analysis.py
"""

import numpy as np
from scipy import stats
from statsmodels.tsa.arima.model import ARIMA

def calculate_correlation(data: pd.DataFrame) -> float:
    """Calculate Pearson correlation coefficient."""
    # Extracted from analysis.py
    pass

def perform_arima(series: pd.Series, order: tuple = (1,1,1)):
    """Perform ARIMA time series modeling."""
    # Extracted from analysis.py
    pass

def generate_heatmap(data: pd.DataFrame) -> dict:
    """Generate correlation heatmap data structure."""
    # Extracted from analysis.py
    pass
```

**Step 4: Create `app/core/ai_wrapper.py`**

Extract AI/API integration logic:

```python
"""
AI wrapper for OpenAI/Gemini integration extracted from analysis.py
"""

import os
from openai import OpenAI

class AIWrapper:
    """Unified AI client for multiple providers."""

    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        self.client = OpenAI(api_key=self.api_key)

    def analyze_text(self, text: str) -> dict:
        """Analyze text using AI."""
        # Extracted from analysis.py AI integration
        pass
```

**Step 5: Update `analysis.py` to Use New Modules**

```python
"""
Main analysis script - now a thin wrapper around core modules.
"""

from app.core.data_processor import clean_dataframe, normalize_data, process_source_data
from app.core.analytics import calculate_correlation, perform_arima, generate_heatmap
from app.core.ai_wrapper import AIWrapper

def main():
    """Main analysis entry point."""
    # Use refactored modules instead of inline code
    pass
```

**Step 6: Test Backward Compatibility**

```bash
# Test that original analysis.py still works
python analysis.py --help
python analysis.py --keyword "strategy" --sources GT,CR
```

**Expected**: `analysis.py` runs correctly with new modules.

**Step 7: Run Unit Tests**

```bash
python -m pytest tests/unit/test_core.py -v
```

**Step 8: Commit**

```bash
git add app/core/ analysis.py
git commit -m "refactor(phase3): extract core business logic"
```

---

#### Phase 4: Migrate Database Layer (High Risk)

**Goal**: Move `database.py` to `app/data/` and update all imports.

**Files:**
- Move: `database.py` → `app/data/database.py`
- Modify: All files importing `database.py` (9 files)
- Update: `wsgi.py`, `gunicorn.conf.py` (Production!)
- Test: Verify production Docker build still works

**Step 1: Copy `database.py` to New Location**

```bash
cp database.py app/data/database.py
```

**Step 2: Update `app/data/database.py` Imports**

Change relative imports to package imports:

```python
# Update imports at top of file
from app.utils.tools import tool_file_dic  # If it uses tools
# Remove any sys.path manipulation
```

**Step 3: Update All Importers (9 files)**

For each file:
- `create_database.py`: `from app.data.database import get_database_manager`
- `dashboard_app/test_all_analyses.py`: `from app.data.database import get_database_manager`
- `dashboard_app/test_bain_regression.py`: `from app.data.database import get_database_manager`
- `dashboard_app/run_failing_query_test.py`: `from app.data.database import DatabaseManager`
- `dashboard_app/test_app_callback.py`: `from app.data.database import get_database_manager`
- `dashboard_app/debug_graph_generation.py`: `from app.data.database import get_database_manager`
- `dashboard_app/test_regression_fix.py`: `from app.data.database import get_database_manager`
- `dashboard_app/app.py` (Production): `from app.data.database import get_database_manager`
- `dashboard_app/debug_column_names.py`: `from app.data.database import get_database_manager`

**Step 4: Update `wsgi.py` (Production File - CRITICAL)**

```python
# BEFORE:
from dashboard_app.app import server

# AFTER:
from app.web.dashboard import create_app
application = create_app()
server = application
```

**Step 5: Update `gunicorn.conf.py` (Production File - CRITICAL)**

```python
# Lines 29-33 - Change from:
reload_extra_files = [
    'dashboard_app/app.py',
    'dashboard_app/tools.py',
    'database.py'
]

# To:
reload_extra_files = [
    'app/web/dashboard.py',
    'app/utils/tools.py',
    'app/data/database.py'
]
```

**Step 6: Update `dashboard_app/app.py` Imports (Already done in Phase 2)**

**Step 7: KEEP Old `database.py` for Backward Compatibility**

```bash
# Create compatibility wrapper
# OLD database.py:
"""
Compatibility wrapper for old imports.
This file will be deprecated once all imports are updated.
"""

# Forward to new location
from app.data.database import *

__all__ = ['get_database_manager', 'DatabaseManager']
```

**Step 8: Update `entrypoint.sh` (Production File - CRITICAL)**

```bash
# Lines 23-28: Update database check
# FROM:
if [ -f "/app/database.py" ]; then
    log_success "Found database.py"
else
    log_warning "database.py not found"
fi

# TO:
if [ -f "/app/app/data/database.py" ]; then
    log_success "Found database.py at new location"
else
    log_warning "database.py not found at new location, trying legacy..."
    if [ -f "/app/database.py" ]; then
        log_success "Found legacy database.py"
    fi
fi
```

**Step 9: TEST LOCAL BUILD BEFORE PUSHING**

```bash
# Test with both new and old structure
python -c "from app.data.database import get_database_manager; print('New import works')"
python -c "from database import get_database_manager; print('Legacy import works')"
python -m pytest tests/integration/ -v
```

**Expected**: Both imports work, tests pass.

**Step 10: Build Docker Image Locally**

```bash
# Update Dockerfile to include new structure
# Add after line 48:
COPY --chown=dashuser:dashuser app/ ./app/

# Build and test
docker build -t management-tools-analysis:test .
docker run --rm management-tools-analysis:test ./healthcheck.sh
```

**Expected**: Build succeeds, health check passes.

**Step 11: DO NOT DEPLOY TO PRODUCTION YET**

Create deployment checklist:

```markdown
## Phase 4 Deployment Checklist

- [ ] All local tests pass
- [ ] Docker build succeeds
- [ ] Health check passes in new image
- [ ] Legacy imports still work (backward compat)
- [ ] Documentation updated
- [ ] Team notified of upcoming deployment window
- [ ] Rollback procedure documented
- [ ] Monitoring configured
- [ ] Database backup created
```

**Step 12: Commit (Do NOT push to main)**

```bash
git add app/data/ wsgi.py gunicorn.conf.py entrypoint.sh database.py
git commit -m "refactor(phase4): migrate database layer with backward compatibility"
```

---

#### Phase 5: Migrate Utilities Layer (High Risk)

**Goal**: Move `tools.py` to `app/utils/` and update all imports.

**Files:**
- Move: `tools.py` → `app/utils/tools.py`
- Modify: All files importing `tools.py` (6 files)
- Update: `gunicorn.conf.py` (Production!)
- Test: Verify all imports work

**Step 1: Copy `tools.py` to New Location**

```bash
cp tools.py app/utils/tools.py
```

**Step 2: Update `app/utils/tools.py` Imports**

Remove any `sys.path` manipulations, update relative imports.

**Step 3: Update All Importers (6 files)**

For each file:
- `data_processor.py`: `from app.utils.tools import tool_file_dic`
- `analysis.py`: `from app.utils.tools import tool_file_dic`
- `dashboard_app/test_all_analyses.py`: `from app.utils.tools import tool_file_dic`
- `correlation.py`: `from app.utils.tools import tool_file_dic`
- `analysis2.py`: `from app.utils.tools import tool_file_dic`
- `dashboard_app/app.py` (Production): Update all tool-related imports

**Step 4: Update `gunicorn.conf.py` (Production File - CRITICAL)**

```python
# Line 32: Already updated in Phase 4
reload_extra_files = [
    'app/web/dashboard.py',
    'app/utils/tools.py',  # Updated
    'app/data/database.py'
]
```

**Step 5: Update `entrypoint.sh` (Production File - CRITICAL)**

```bash
# Lines 16-21: Update tools check
# FROM:
if [ -f "/app/tools.py" ]; then
    log_success "Found tools.py"
else
    log_warning "tools.py not found"
fi

# TO:
if [ -f "/app/app/utils/tools.py" ]; then
    log_success "Found tools.py at new location"
else
    log_warning "tools.py not found at new location, trying legacy..."
    if [ -f "/app/tools.py" ]; then
        log_success "Found legacy tools.py"
    fi
fi
```

**Step 6: Keep Old `tools.py` for Backward Compatibility**

```python
# OLD tools.py:
"""
Compatibility wrapper for old imports.
This file will be deprecated once all imports are updated.
"""

# Forward to new location
from app.utils.tools import *

__all__ = ['tool_file_dic', 'get_tool_options', 'translate_tool_key', 'get_tool_name']
```

**Step 7: Test All Imports**

```bash
# Test both new and old imports
python -c "from app.utils.tools import tool_file_dic; print('New import works')"
python -c "from tools import tool_file_dic; print('Legacy import works')"
python -m pytest tests/ -v
```

**Expected**: Both imports work, all tests pass.

**Step 8: Build Docker Image Locally**

```bash
docker build -t management-tools-analysis:test .
docker run --rm management-tools-analysis:test ./healthcheck.sh
```

**Expected**: Build succeeds, health check passes.

**Step 9: Commit (Do NOT push to main)**

```bash
git add app/utils/ gunicorn.conf.py entrypoint.sh tools.py
git commit -m "refactor(phase5): migrate utils layer with backward compatibility"
```

---

#### Phase 6: Refactor Dashboard (High Risk)

**Goal**: Split monolithic `dashboard_app/app.py` into modular components.

**Files:**
- Create: `app/web/dashboard.py`, `app/web/callbacks.py`, `app/web/layout.py`
- Move: `dashboard_app/app.py` → `app/web/dashboard.py` (refactored)
- Modify: Update `wsgi.py` to point to new structure
- Test: Verify dashboard loads and works correctly

**Step 1: Analyze `dashboard_app/app.py` Structure**

```bash
# Identify main components in dashboard_app/app.py
grep -n "^def \|^class " dashboard_app/app.py | head -20

# Look for Dash app creation
grep -n "app = dash.Dash" dashboard_app/app.py
```

**Step 2: Extract Layout Components to `app/web/layout.py`**

```python
"""
UI layout components extracted from dashboard_app/app.py
"""

import dash_bootstrap_components as dbc

def create_header():
    """Create application header."""
    # Extracted from dashboard_app/app.py
    pass

def create_sidebar():
    """Create navigation sidebar."""
    # Extracted from dashboard_app/app.py
    pass

def create_footer():
    """Create application footer."""
    # Extracted from dashboard_app/app.py
    pass
```

**Step 3: Extract Callbacks to `app/web/callbacks.py`**

```python
"""
Dash callback functions extracted from dashboard_app/app.py
"""

def register_callbacks(app):
    """Register all dash callbacks."""
    # Extract all @app.callback decorators from app.py
    pass

def update_keyword_dropdown(n_clicks, selected_keyword):
    """Update keyword selection."""
    # Extracted from dashboard_app/app.py
    pass

def update_source_checklist(n_clicks, selected_sources):
    """Update source selection."""
    # Extracted from dashboard_app/app.py
    pass
```

**Step 4: Create `app/web/dashboard.py` (Refactored Main App)**

```python
"""
Refactored Dash application entry point.
"""

import dash
from dash import html, dcc
import dash_bootstrap_components as dbc

from app.web.layout import create_header, create_sidebar, create_footer
from app.web.callbacks import register_callbacks
from app.data.database import get_database_manager
from app.utils.tools import get_tool_options

def create_app():
    """Create and configure Dash application."""
    app = dash.Dash(
        __name__,
        external_stylesheets=[
            dbc.themes.BOOTSTRAP,
            "https://codepen.io/chriddyp/pen/bWLwgP.css"
        ],
        suppress_callback_exceptions=True
    )

    # Set up layout
    app.layout = create_layout()

    # Register callbacks
    register_callbacks(app)

    return app

def create_layout():
    """Create main application layout."""
    return html.Div([
        create_header(),
        dbc.Row([
            dbc.Col(create_sidebar(), width=3),
            dbc.Col(create_main_content(), width=9)
        ]),
        create_footer()
    ])
```

**Step 5: Update `wsgi.py` (Production File - CRITICAL)**

```python
# BEFORE:
from dashboard_app.app import server

# AFTER:
from app.web.dashboard import create_app
application = create_app()
server = application
```

**Step 6: Update `entrypoint.sh` (Production File - CRITICAL)**

```bash
# Lines 9-14: Update app.py check
# FROM:
if [ -f "/app/dashboard_app/app.py" ]; then
    log_success "Found dashboard_app/app.py"
else
    log_error "app.py not found!"
    exit 1
fi

# TO:
if [ -f "/app/web/dashboard.py" ]; then
    log_success "Found dashboard.py at new location"
else
    log_warning "dashboard.py not found at new location, trying legacy..."
    if [ -f "/app/dashboard_app/app.py" ]; then
        log_success "Found legacy dashboard_app/app.py"
    else
        log_error "No dashboard.py found!"
        exit 1
    fi
fi
```

**Step 7: Update `Dockerfile` (Production File - CRITICAL)**

```dockerfile
# Lines 47-58: Update COPY commands
# FROM:
COPY --chown=dashuser:dashuser dashboard_app/ ./dashboard_app/
COPY --chown=dashuser:dashuser assets/ ./assets/
COPY --chown=dashuser:dashuser database.py ./
COPY --chown=dashuser:dashuser tools.py ./
COPY --chown=dashuser:dashuser config.py ./
COPY --chown=dashuser:dashuser dashboard_app/fix_source_mapping.py ./dashboard_app/

# TO:
COPY --chown=dashuser:dashuser app/ ./app/
COPY --chown=dashuser:dashuser assets/ ./assets/
COPY --chown=dashuser:dashuser config/ ./config/
```

**Step 8: Keep Legacy `dashboard_app/app.py` for Backward Compatibility**

Create compatibility wrapper:

```python
# OLD dashboard_app/app.py:
"""
Compatibility wrapper for old imports.
This file will be deprecated once all imports are updated.
"""

from app.web.dashboard import create_app, server

# For backward compatibility
app = create_app()
```

**Step 9: Test Dashboard Locally**

```bash
# Test with both new and old imports
python -c "from app.web.dashboard import create_app; app = create_app(); print('New import works')"
python -c "from dashboard_app.app import app; print('Legacy import works')"

# Test full dashboard
python -c "from app.web.dashboard import create_app; app = create_app(); app.run(host='localhost', port=8051)"
```

**Step 10: Test Docker Build**

```bash
docker build -t management-tools-analysis:test .
docker run --rm -p 8051:8050 management-tools-analysis:test
```

**Expected**: Build succeeds, dashboard loads at localhost:8051.

**Step 11: Run Integration Tests**

```bash
python -m pytest tests/integration/ -v
```

**Step 12: Commit (Do NOT push to main)**

```bash
git add app/web/ wsgi.py entrypoint.sh Dockerfile dashboard_app/app.py
git commit -m "refactor(phase6): refactor dashboard with backward compatibility"
```

---

#### Phase 7: Production Deployment (Highest Risk)

**Goal**: Deploy refactored structure to production with monitoring and rollback plan.

**Prerequisites**:
- All previous phases completed and tested
- Rollback plan documented
- Monitoring configured
- Team notified

**Files:**
- Modify: Update all production config files
- Create: Deployment checklist and rollback script
- Test: Full end-to-end production test

**Step 1: Create Deployment Branch**

```bash
git checkout -b deploy/refactored-structure
```

**Step 2: Update `docker-compose.yml` (Production File)**

```yaml
# Update volume mounts to match new structure
volumes:
  # Database files (move to app/data/)
  - ./app/data/data.db:/app/app/data/data.db
  - ./app/data/notes_and_doi.db:/app/app/data/notes_and_doi.db

  # Assets
  - ./assets:/app/assets:ro

  # Logs
  - ./logs:/app/logs
```

**Step 3: Create Rollback Script**

`scripts/rollback.sh`:
```bash
#!/bin/bash
# Rollback script in case of deployment failure

echo "Starting rollback..."

# Revert to last known good state
git reset --hard pre-refactor-baseline

# Rebuild and deploy
docker-compose down
docker-compose build
docker-compose up -d

echo "Rollback complete. Status:"
docker-compose ps
```

**Step 4: Create Pre-Deployment Checklist**

`docs/deploy/checklist.md`:
```markdown
## Pre-Deployment Checklist

### Environment
- [ ] All environment variables documented
- [ ] Database backed up
- [ ] Monitoring dashboard prepared
- [ ] Alert thresholds set

### Code
- [ ] All phases tested locally
- [ ] Docker build succeeds
- [ ] All tests pass
- [ ] Backward compatibility verified

### Team
- [ ] Stakeholders notified
- [ ] Deployment window scheduled
- [ ] On-call engineer assigned

### Rollback
- [ ] Rollback script tested
- [ ] Rollback procedure documented
- [ ] Previous Docker image tagged
```

**Step 5: Tag Deployment Candidate**

```bash
git tag -a deploy-candidate-v1 -m "Deployment candidate for refactored structure"
git push origin deploy-candidate-v1
```

**Step 6: Deploy to Staging (If Available)**

```bash
# Test in staging environment first
docker build -t management-tools-analysis:staging .
docker-compose -f docker-compose.staging.yml up -d
```

**Step 7: Monitor Staging**

```bash
# Check logs for errors
docker-compose logs -f --tail=100

# Run health checks
for i in {1..10}; do
    curl -f http://staging-url/health && echo "Check $i: OK" || echo "Check $i: FAIL"
    sleep 10
done
```

**Step 8: Deploy to Production**

```bash
# During approved maintenance window
docker-compose down
docker build -t management-tools-analysis:latest .
docker-compose up -d
```

**Step 9: Immediate Health Checks**

```bash
# Run health checks immediately after deployment
./scripts/healthcheck.sh

# Check logs
docker-compose logs --tail=200

# Verify dashboard loads
curl -f http://production-url/
curl -f http://production-url/health
```

**Step 10: Monitor for 30 Minutes**

Watch for:
- Error rates in logs
- Response time degradation
- Database connection errors
- Memory leaks
- User-reported issues

**Step 11: Success - Tag Production**

```bash
# If all checks pass after 30 minutes
git tag -a production-v1 -m "Refactored structure deployed successfully"
git push origin production-v1
```

**Step 12: Failure - Rollback**

If any critical issues arise:

```bash
# Immediately rollback
./scripts/rollback.sh

# Notify team
# Send alert to monitoring system
```

**Step 13: Cleanup Legacy Files (After 7 Days)**

```bash
# Only after confirmed stability
rm database.py
rm tools.py
rm -rf dashboard_app/

# Update documentation
git commit -m "cleanup: remove legacy files after successful deployment"
```

---

## 3. Target Directory Structure

```text
/
├── app/                        # Main Application Package
│   ├── __init__.py            # Package initialization
│   ├── core/                  # Core Business Logic
│   │   ├── __init__.py
│   │   ├── ai_wrapper.py      # OpenAI/Gemini wrapper
│   │   ├── data_processor.py  # Data cleaning/processing
│   │   └── analytics.py       # Math/Stats/Graphing logic
│   ├── web/                   # Web Interface
│   │   ├── __init__.py
│   │   ├── dashboard.py       # Dash App factory
│   │   ├── callbacks.py       # Dash Callbacks
│   │   └── layout.py          # UI Layouts
│   ├── data/                  # Data Access Layer
│   │   ├── __init__.py
│   │   └── database.py        # SQLAlchemy/DB connection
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
├── assets/                     # Static assets
├── requirements.txt
├── pytest.ini
├── run.py                      # Main Entry Point
└── wsgi.py                     # WSGI entry point for Gunicorn
```

---

## 4. Architecture Flowchart

```mermaid
graph LR
    User --> Nginx
    Nginx --> Gunicorn["Gunicorn WSGI"]
    Gunicorn --> RunPy["wsgi.py"]
    RunPy --> AppPackage["app/"]

    subgraph AppPkg[App Package]
        Web["web/"]
        Core["core/"]
        Data["data/"]
        Utils["utils/"]
    end

    Web --> Core
    Web --> Data
    Web --> Utils
    Core --> Utils
    Core --> Data
    Utils --> Data

    Data[(SQLite DB)]
    Web[(User Interface)]
    Core[(Analysis Engine)]
    Utils[(Helper Functions)]
```

---

## 5. Risk Assessment

### High Risk Areas

1. **Docker Configuration**
   - **Risk**: HARDCODED paths in Dockerfile, entrypoint.sh, gunicorn.conf.py
   - **Mitigation**: Keep legacy files as compatibility wrappers during migration
   - **Rollback**: Immediate git reset to pre-refactor-baseline

2. **sys.path Dependencies**
   - **Risk**: 32 files use `sys.path` manipulation
   - **Mitigation**: Fix in Phase 2 before moving production files
   - **Testing**: Run all tests after each file group

3. **Database Location**
   - **Risk**: entrypoint.sh checks for specific database paths
   - **Mitigation**: Update entrypoint.sh to check both old and new paths
   - **Testing**: Verify Docker build with both structures

### Medium Risk Areas

1. **Import Chain Breakage**
   - **Risk**: Moving `database.py` or `tools.py` breaks imports in 15+ files
   - **Mitigation**: Use compatibility wrappers (forward imports) during migration
   - **Testing**: Comprehensive import testing after each phase

2. **Dashboard Functionality**
   - **Risk**: Refactoring monolithic `dashboard_app/app.py` breaks UI
   - **Mitigation**: Extract incrementally, test each component
   - **Testing**: End-to-end UI testing after Phase 6

### Low Risk Areas

1. **Test File Locations**
   - **Risk**: Moving test files breaks pytest discovery
   - **Mitigation**: Update pytest.ini early in Phase 1
   - **Testing**: Run pytest after test moves

2. **Utility Scripts**
   - **Risk**: Moving utility scripts breaks local workflows
   - **Mitigation**: Keep scripts/ directory, update shebang paths
   - **Testing**: Run utility scripts after Phase 1

---

## 6. Testing Strategy

### Phase-Level Testing

Each phase must complete ALL of the following before proceeding:

1. **Unit Tests**: `python -m pytest tests/unit/ -v`
2. **Integration Tests**: `python -m pytest tests/integration/ -v`
3. **Import Tests**: Verify all import statements work
4. **Docker Build**: `docker build -t test .`
5. **Health Check**: `docker run --rm test ./healthcheck.sh`
6. **Manual Testing**: Run affected features manually

### Acceptance Criteria

- ✅ All tests pass (0 failures)
- ✅ Docker build succeeds
- ✅ Health check passes
- ✅ No import errors in logs
- ✅ Manual feature testing passes
- ✅ Documentation updated
- ✅ Rollback plan ready

---

## 7. Rollback Plan

### Immediate Rollback (< 5 minutes)

```bash
# Stop current deployment
docker-compose down

# Revert to last known good state
git reset --hard pre-refactor-baseline

# Rebuild and deploy
docker-compose build
docker-compose up -d

# Verify
./scripts/healthcheck.sh
```

### Data Rollback (If Database Issues)

```bash
# Restore database backup
cp backups/data.db.backup app/data/data.db
cp backups/notes_and_doi.db.backup app/data/notes_and_doi.db

# Restart services
docker-compose restart
```

### Monitoring During Rollback

Watch for:
- Container health
- Error logs
- Database connections
- Response times

---

## 8. Timeline Estimate

| Phase | Estimated Time | Risk Level |
|--------|----------------|------------|
| Phase 0: Pre-Flight Safety Checks | 0.5 day | Low |
| Phase 1: Package Structure Foundation | 0.5 day | Low |
| Phase 2: Eliminate sys.path Abuse | 1 day | Low |
| Phase 3: Extract Core Logic | 2 days | Medium |
| Phase 4: Migrate Database Layer | 1 day | High |
| Phase 5: Migrate Utilities Layer | 0.5 day | High |
| Phase 6: Refactor Dashboard | 3 days | High |
| Phase 7: Production Deployment | 1 day | Highest |
| **Total** | **9.5 days** | - |

**Buffer**: Add 3 days for unexpected issues → **12.5 days total**

---

## 9. Success Metrics

Deployment is successful when:

1. ✅ All tests pass (100% pass rate)
2. ✅ Docker build succeeds on first try
3. ✅ Dashboard loads without errors
4. ✅ All data sources work correctly
5. ✅ Health checks pass for 30 minutes
6. ✅ Response time < 2 seconds
7. ✅ Error rate < 1%
8. ✅ No critical logs for 24 hours
9. ✅ User-reported issues = 0
10. ✅ Documentation is complete and accurate

---

## 10. Post-Deployment Tasks

1. **Remove Legacy Compatibility Wrappers** (after 7 days of stability)
2. **Update Documentation** (README.md, ARCHITECTURE.md)
3. **Archive Refactor Artifacts** (move old files to `archive/`)
4. **Update Deployment Scripts** (remove legacy path checks)
5. **Team Training** (new structure, imports)
6. **Cleanup Git Tags** (remove intermediate tags)
7. **Update CI/CD Pipelines** (if they exist)
