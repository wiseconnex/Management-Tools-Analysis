# AGENTS.md - Agent Development Guidelines

This file provides essential guidelines for agentic coding systems working in the Management Tools Analysis repository.

## Build/Lint/Test Commands

### Environment Setup
```bash
# Activate virtual environment (choose based on location)
source .venv/bin/activate
# OR for dashboard_app
source dashboard_app/.venv/bin/activate
```

### Dependency Management
```bash
# Install dependencies from requirements.txt
pip install -r requirements.txt
pip install -r dashboard_app/requirements.txt

# For dashboard_app (uses uv)
cd dashboard_app
uv sync
```

### Running Tests
```bash
# Run all tests in current directory
python -m pytest

# Run tests in dashboard_app
python -m pytest dashboard_app/

# Run a single test file
python -m pytest dashboard_app/test_data_retrieval.py -v

# Run a specific test function
python -m pytest dashboard_app/test_data_retrieval.py::TestDataRetrieval::test_successful_data_retrieval -v

# Run unittest tests directly
python dashboard_app/test_data_retrieval.py
```

### Linting & Type Checking
```bash
# Run flake8 for code style checks
flake8 . --max-line-length=120 --ignore=E501,W503

# Run with coverage
pytest --cov=. --cov-report=html
```

### Running the Application
```bash
# Main dashboard
python dashboard.py

# Docker deployment
docker-compose up --build
docker run -p 8050:8050 management-tools-analysis
```

## Code Style Guidelines

### File Naming & Structure
- **Modules/Files:** `lowercase_with_underscores.py` (PEP 8)
- **Directories:** `lowercase_with_underscores`
- **Examples:** `data_processor.py`, `database.py`, `create_combined_dataset2`

### Import Organization
- **Absolute imports ONLY** for project files
- **Specific imports** over wildcard imports
```python
# GOOD
from models.order import Order, OrderStatus
from analysis.temporal import create_temporal_2d_figure

# BAD
import analysis.temporal
from models.order import *
```

### Type Hints (Mandatory)
- **All functions** must have explicit return type hints
- **Parameters** must be type hinted
```python
def process_data(df: pd.DataFrame, keyword: str) -> pd.DataFrame:
    pass
```

### Commenting & Documentation
- **Docstrings REQUIRED** for all modules, classes, and functions
- **Inline comments** for complex logic, non-obvious code, API interactions
- **NEVER DELETE COMMENTS** - update if outdated
```python
def calculate_correlation(data: pd.DataFrame) -> float:
    """
    Calculate Pearson correlation coefficient for time series data.
    
    Args:
        data: DataFrame with time series values
        
    Returns:
        Correlation coefficient between -1 and 1
    """
    # Use scipy.stats for accurate correlation with confidence intervals
    result = stats.pearsonr(data['x'], data['y'])
    return result[0]
```

### Error Handling
- **Catch specific exceptions only**
- **Let exceptions propagate** unless recovery is possible
- **Minimal try/except blocks** - avoid catching broad exceptions
```python
# GOOD
try:
    conn = sqlite3.connect(db_path)
except sqlite3.OperationalError as e:
    logging.error(f"Database connection failed: {e}")
    raise

# BAD
try:
    conn = sqlite3.connect(db_path)
except Exception:
    pass  # Silent failure
```

### Python Best Practices
- **Use `def` for pure functions** (not lambda for complex logic)
- **Use context managers** for resources (`with` statements)
- **Use `typing.Protocol`** for structural typing interfaces
- **Use `TypedDict`** for data structures
- **Use `typing.Literal`** for string constants with limited values
```python
from typing import Protocol, TypedDict, Literal

class Database(Protocol):
    def get_data(self, keyword: str) -> pd.DataFrame: ...

class Config(TypedDict):
    database_path: Path
    port: Literal[8050, 8051]
```

### Testing Standards
- **Use `unittest` framework** for all tests
- **Mock external dependencies** with `unittest.mock.patch`
- **Tests must be executable** scripts with `if __name__ == '__main__': unittest.main()`
- **Use descriptive test names** starting with `test_`
```python
import unittest
from unittest.mock import patch, MagicMock

class TestDataRetrieval(unittest.TestCase):
    def setUp(self):
        """Reset mock before each test."""
        self.mock_db = MagicMock()
        
    @patch('app.db_manager')
    def test_successful_retrieval(self, mock_db):
        """Test data retrieval with valid inputs."""
        mock_db.get_data_for_keyword.return_value = ({}, [])
        # Test implementation here
        
if __name__ == '__main__':
    unittest.main()
```

### Data Processing Conventions
- **Pandas** for all data manipulation
- **Use datetime indices** for time series data
- **Handle missing data** explicitly with `dropna()` or `fillna()`
- **Normalize data** to common index before combining datasets
```python
# Normalize time series to common date range
date_range = pd.date_range(start='2000-01-01', end='2024-12-31', freq='M')
df = df.reindex(date_range)
```

### Statistical Analysis Standards
- **Document assumptions** in statistical models
- **Report confidence intervals** where applicable
- **Include effect sizes** with significance tests
- **Use appropriate models** (ARIMA for time series, etc.)
```python
# ARIMA modeling with documentation
model = ARIMA(series, order=(1,1,1))
results = model.fit()
# Note: Order (1,1,1) assumes autoregressive and moving average components
```

### Dashboard Development (Dash)
- **Separate layout** from callback logic
- **Use dash_bootstrap_components** for consistent UI
- **Implement proper error handling** in callbacks
- **Cache expensive operations** where appropriate
```python
@app.callback(
    Output('main-content', 'children'),
    Input('keyword-dropdown', 'value'),
    State('source-checklist', 'value')
)
def update_main_content(keyword, sources):
    if not keyword or not sources:
        return html.Div("Please select a keyword and sources")
    try:
        data = db_manager.get_data(keyword, sources)
        return create_visualizations(data)
    except Exception as e:
        return html.Div(f"Error loading data: {e}")
```

### Security Guidelines
- **Input validation** on all user inputs
- **SQL injection prevention** using parameterized queries
- **No secrets in code** - use environment variables
- **CORS configuration** if needed

### Performance Considerations
- **Use vectorized operations** (Pandas/NumPy)
- **Cache database queries** where possible
- **Optimize memory usage** for large datasets
- **Profile bottlenecks** with appropriate tools

## Project-Specific Rules

### Data Sources
- **GT**: Google Trends
- **CR**: Crossref.org
- **GB**: Google Books Ngrams
- **BU**: Bain Usability
- **BS**: Bain Satisfaction

### Virtual Environment Paths
- Root project: `.venv/bin/python`, `.venv/bin/pip`
- Dashboard app: `dashboard_app/.venv/bin/python`, `dashboard_app/.venv/bin/pip`
- **Always use virtual environment Python** for command-line operations

### Commit Message Prefixes
- `fix:` - Bug fixes
- `feat:` - New features
- `perf:` - Performance improvements
- `docs:` - Documentation changes
- `style:` - Formatting/linting
- `refactor:` - Code refactoring
- `test:` - Adding tests
- `chore:` - Maintenance tasks

### Critical Reminders
- **Update requirements.txt** when adding/removing packages
- **Run tests and linting** before committing
- **Document complex logic** thoroughly
- **Never delete comments** without updating
- **Keep code concise** - fewer lines is better
- **Work until complete** - don't stop mid-task
