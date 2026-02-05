# Phase 0: Pre-flight Safety Checks - Comprehensive Checklist

**Date Created:** 2026-02-05  
**Current Branch:** `refactor/cleanup-phase-1`  
**Current Commit:** `5af74e03 Update research context in README`  
**Purpose:** Document current state before refactoring for safe rollback

---

## 1. Current State Documentation

### 1.1 Git Status

**Branch:** `refactor/cleanup-phase-1`  
**Last Commit:** `5af74e03 Update research context in README`  
**Remote:** `origin https://github.com/Wise-Connex/Management-Tools-Analysis.git`

**Modified Files:**
- `requirements.txt` (M)

**Untracked Files:**
- `.pre-commit-config.yaml`
- `AGENTS.md`
- `INSTALL_SKILLS_GUIDE.md`
- `PRIORITIZED_SKILLS.md`
- `SKILLS_FOR_PROJECT.md`
- `docs/` (directory)
- `pytest.ini`

### 1.2 File Dependencies Analysis

#### Files Importing `database.py` (12 project files)
1. `./create_database.py`
2. `./data_processor.py`
3. `./debug_docker_translation_comprehensive.py`
4. `./dashboard_app/test_all_analyses.py`
5. `./dashboard_app/test_bain_regression.py`
6. `./dashboard_app/run_failing_query_test.py`
7. `./dashboard_app/test_app_callback.py`
8. `./dashboard_app/test_regression_fix.py`
9. `./dashboard_app/debug_graph_generation.py`
10. `./dashboard_app/app.py` ⚠️ **CRITICAL - Main application**
11. `./dashboard_app/debug_column_names.py`
12. `./debug_docker_translation.py`

#### Files Importing `tools.py` (6 project files)
1. `./data_processor.py`
2. `./analysis.py`
3. `./dashboard_app/test_all_analyses.py`
4. `./dashboard_app/app.py` ⚠️ **CRITICAL - Main application**
5. `./analysis2.py`
6. `./correlation.py`

#### sys.path Manipulation Analysis
- **Total occurrences in project files:** 251
- **Files with sys.path (excluding venv):** 32 files
- **Critical files:**
  - `dashboard_app/app.py`
  - `Utils/` scripts (5 files)
  - `dashboard_app/` test files (15 files)
  - `scripts/` (5 files)

### 1.3 Docker Configuration Analysis

#### Dockerfile (Lines 47-58) - COPY Commands
```dockerfile
# Line 47-53: Application code
COPY --chown=dashuser:dashuser dashboard_app/ ./dashboard_app/
COPY --chown=dashuser:dashuser assets/ ./assets/
COPY --chown=dashuser:dashuser database.py ./
COPY --chown=dashuser:dashuser tools.py ./
COPY --chown=dashuser:dashuser config.py ./
COPY --chown=dashuser:dashuser dashboard_app/fix_source_mapping.py ./dashboard_app/

# Line 55-59: Configuration and scripts
COPY --chown=dashuser:dashuser config/ ./config/
COPY --chown=dashuser:dashuser gunicorn.conf.py ./
COPY --chown=dashuser:dashuser healthcheck.sh ./
COPY --chown=dashuser:dashuser entrypoint.sh ./
COPY --chown=dashuser:dashuser wsgi.py ./
```

**Expected File Locations in Container:**
- `/app/dashboard_app/` (directory)
- `/app/assets/` (directory)
- `/app/database.py` ⚠️ **ROOT LEVEL**
- `/app/tools.py` ⚠️ **ROOT LEVEL**
- `/app/config.py` ⚠️ **ROOT LEVEL**
- `/app/config/` (directory)
- `/app/gunicorn.conf.py`
- `/app/healthcheck.sh`
- `/app/entrypoint.sh`
- `/app/wsgi.py`

#### entrypoint.sh - Path Checks (Lines 75-128)

**Critical File Checks:**
```bash
# Line 75-81: data.db check
if [ -f "/app/dashboard_app/data.db" ]; then
    DB_SIZE=$(du -h /app/dashboard_app/data.db | cut -f1)
    log_success "Found data.db (Size: $DB_SIZE)"
fi

# Line 84-89: notes_and_doi.db check
if [ -f "/app/dashboard_app/notes_and_doi.db" ]; then
    NOTES_SIZE=$(du -h /app/dashboard_app/notes_and_doi.db | cut -f1)
    log_success "Found notes_and_doi.db (Size: $NOTES_SIZE)"
fi

# Line 109-114: app.py check
if [ -f "/app/dashboard_app/app.py" ]; then
    log_success "Found dashboard_app/app.py"
else
    log_error "app.py not found!"
    exit 1
fi

# Line 117-121: tools.py check
if [ -f "/app/tools.py" ]; then
    log_success "Found tools.py"
else
    log_warning "tools.py not found"
fi

# Line 124-128: database.py check
if [ -f "/app/database.py" ]; then
    log_success "Found database.py"
else
    log_warning "database.py not found"
fi

# Line 131-136: assets directory check
if [ -d "/app/assets" ]; then
    ASSET_COUNT=$(find /app/assets -type f | wc -l)
    log_success "Found assets directory ($ASSET_COUNT files)"
fi
```

#### gunicorn.conf.py - Reload Configuration (Lines 229-233)

**Development Mode File Watching:**
```python
if os.getenv('FLASK_ENV') == 'development':
    reload = True
    reload_extra_files = [
        'dashboard_app/app.py',
        'dashboard_app/tools.py',  # ⚠️ WRONG PATH - should be 'tools.py'
        'database.py'
    ]
```

**BUG IDENTIFIED:** Line 231 references `'dashboard_app/tools.py'` but tools.py is at root level.

#### wsgi.py - Import Structure (Line 8)

```python
from dashboard_app.app import server
```

**Import Path:** Expects `dashboard_app/app.py` to exist and be importable as a package.

### 1.4 Database Files Status

**Current Database Files:**
- `dashboard_app/data.db` - **7.6M** (Dec 28 15:26)
- `dashboard_app/notes_and_doi.db` - **432K** (Dec 28 15:26)

**Location:** Both databases are in `dashboard_app/` subdirectory.

---

## 2. Rollback Branch Creation

### 2.1 Branch Creation Status
- [ ] Branch `refactor-safe-backup` created
- [ ] Branch pushed to remote `origin`
- [ ] Branch verified in remote repository

### 2.2 Commands to Execute
```bash
git checkout -b refactor-safe-backup
git push origin refactor-safe-backup
git checkout refactor/cleanup-phase-1
```

---

## 3. Docker Baseline Verification

### 3.1 Baseline Build
- [ ] Docker image built: `management-tools-analysis:baseline`
- [ ] Build completed without errors
- [ ] Image size recorded

### 3.2 Baseline Test Run
- [ ] Container started successfully
- [ ] Health check passed
- [ ] sys.path captured from container
- [ ] Application accessible on port 8051

### 3.3 Commands to Execute
```bash
# Build baseline image
docker build -t management-tools-analysis:baseline .

# Capture sys.path from container
docker run --rm management-tools-analysis:baseline python -c "import sys; print('\n'.join(sys.path))"

# Test run (in background)
docker run --rm -d --name mtsa-baseline-test -p 8051:8050 management-tools-analysis:baseline

# Health check
sleep 10
curl -f http://localhost:8051/health || echo "Health check failed"

# Stop test container
docker stop mtsa-baseline-test
```

### 3.4 Expected sys.path in Container
```
/app
/usr/local/lib/python311.zip
/usr/local/lib/python3.11
/usr/local/lib/python3.11/lib-dynload
/usr/local/lib/python3.11/site-packages
```

---

## 4. Git Tag Creation

### 4.1 Tag Creation Status
- [ ] Tag `pre-refactor-baseline` created
- [ ] Tag pushed to remote
- [ ] Tag verified in remote repository

### 4.2 Commands to Execute
```bash
git tag -a pre-refactor-baseline -m "Safe baseline before Phase 1 refactoring - sys.path cleanup"
git push origin pre-refactor-baseline
git tag -l pre-refactor-baseline
```

---

## 5. Test Execution

### 5.1 Test Status
**Note:** No `tests/` directory exists in project root.

**Test files in dashboard_app/:**
- `test_all_analyses.py`
- `test_bain_regression.py`
- `test_app_callback.py`
- `test_regression_fix.py`
- `test_regression_fix_v2.py`
- `test_browser_language_detection.py`
- `test_column_mapping_fix.py`
- `test_data_retrieval.py`
- `test_dataframe_indexing_fix.py`
- `test_doctoral_candidate_translation.py`
- `test_translation_fix.py`
- `test_translation_fixes.py`

### 5.2 Test Execution Commands
```bash
# Run all tests in dashboard_app
python -m pytest dashboard_app/ -v

# Run specific critical test
python -m pytest dashboard_app/test_data_retrieval.py -v
```

---

## 6. Critical Files Inventory

### 6.1 Production Files (DO NOT MODIFY in Phase 0)

| File | Location | Purpose | Risk Level |
|------|----------|---------|------------|
| `database.py` | Root | Database management | **CRITICAL** |
| `tools.py` | Root | Tool definitions | **CRITICAL** |
| `dashboard_app/app.py` | Subdir | Main application | **CRITICAL** |
| `Dockerfile` | Root | Container build | **HIGH** |
| `entrypoint.sh` | Root | Container startup | **HIGH** |
| `gunicorn.conf.py` | Root | Production server | **HIGH** |
| `wsgi.py` | Root | WSGI entry point | **HIGH** |
| `config.py` | Root | Configuration | **MEDIUM** |
| `dashboard_app/data.db` | Subdir | Main database | **CRITICAL** |
| `dashboard_app/notes_and_doi.db` | Subdir | Notes database | **MEDIUM** |

### 6.2 Files with sys.path Manipulation (32 files)

**High Priority (will be modified in Phase 1):**
- `dashboard_app/app.py`
- All test files in `dashboard_app/`
- All scripts in `Utils/`
- All scripts in `scripts/`

---

## 7. Known Issues & Risks

### 7.1 Identified Bugs
1. **gunicorn.conf.py Line 231:** References `'dashboard_app/tools.py'` but tools.py is at root level
   - **Impact:** Development mode reload may not work correctly
   - **Fix Required:** Change to `'tools.py'`

### 7.2 Refactoring Risks
1. **Import Path Changes:** Moving files will break all imports
2. **Docker COPY Commands:** Must be updated to match new structure
3. **entrypoint.sh Checks:** Must be updated to match new paths
4. **sys.path Manipulation:** 251 occurrences across 32 files
5. **WSGI Import:** Depends on `dashboard_app.app` being importable

### 7.3 Rollback Triggers
**Immediately rollback if:**
- Docker build fails
- Application fails to start
- Health check fails
- Database connections fail
- Import errors occur
- Tests fail after changes

---

## 8. Rollback Procedure

### 8.1 Quick Rollback (Branch)
```bash
# Switch to backup branch
git checkout refactor-safe-backup

# Force reset current branch
git checkout refactor/cleanup-phase-1
git reset --hard refactor-safe-backup
```

### 8.2 Full Rollback (Tag)
```bash
# Reset to tagged state
git checkout refactor/cleanup-phase-1
git reset --hard pre-refactor-baseline
git push origin refactor/cleanup-phase-1 --force-with-lease
```

### 8.3 Docker Rollback
```bash
# Use baseline image
docker tag management-tools-analysis:baseline management-tools-analysis:latest
docker-compose up -d
```

---

## 9. Phase 0 Completion Checklist

### 9.1 Documentation
- [x] Safety checklist created at `docs/refactor/safety_checklist.md`
- [x] All file dependencies documented
- [x] All sys.path occurrences counted
- [x] Docker configuration analyzed
- [x] Database files inventoried
- [x] Known issues documented

### 9.2 Backup Creation
- [ ] Rollback branch `refactor-safe-backup` created
- [ ] Rollback branch pushed to remote
- [ ] Git tag `pre-refactor-baseline` created
- [ ] Git tag pushed to remote

### 9.3 Baseline Verification
- [ ] Docker baseline image built
- [ ] Docker baseline image tested
- [ ] Health check passed
- [ ] sys.path captured from container

### 9.4 Final Verification
- [ ] All documentation steps completed
- [ ] All backup steps completed
- [ ] All verification steps completed
- [ ] Ready to proceed to Phase 1

---

## 10. Next Steps (Phase 1)

**After Phase 0 completion:**
1. Review this checklist with stakeholders
2. Confirm rollback procedures are understood
3. Proceed to Phase 1: sys.path cleanup
4. Monitor each change carefully
5. Run tests after each modification
6. Commit atomically (one concern per commit)

---

## 11. Emergency Contacts

**Project Owner:** Diomar Añez  
**Repository:** https://github.com/Wise-Connex/Management-Tools-Analysis  
**Documentation:** See `docs/refactor/analysis_and_refactor_plan_improved.md`

---

**Document Status:** ✅ CREATED  
**Last Updated:** 2026-02-05  
**Next Review:** After Phase 0 completion
