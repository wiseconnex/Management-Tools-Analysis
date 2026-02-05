# Phase 3: analysis.py Structure Analysis

**Date:** February 5, 2026  
**File:** `analysis.py`  
**Total Lines:** 10,829  
**File Size:** 471KB

---

## Executive Summary

`analysis.py` is a monolithic script containing:
- **AI Integration:** Multiple AI providers (Gemini, Groq, OpenRouter)
- **Data Processing:** DataFrame manipulation, normalization, interpolation
- **Statistical Analysis:** ARIMA, Fourier, PCA, correlation, regression
- **Visualization:** Matplotlib/Plotly charts, heatmaps, reports
- **PDF Generation:** Report creation with LaTeX conversion
- **CLI Interface:** Menu-driven command-line tool

---

## Function Categories

### 1. AI/LLM Integration (Lines 132-1465)

**Class:**
- `LaTeXToHTMLConverter` (lines 132-437) - Converts LaTeX to HTML for PDF reports

**Functions:**
- `ai_prompt()` (line 591) - Gemini API wrapper
- `ai_prompt2()` (line 802) - Groq API wrapper
- `ai_prompt3()` (line 1148) - OpenRouter API wrapper
- `ai_prompt_smart()` (line 978) - Smart wrapper that routes to selected provider
- `save_token_usage_to_csv_groq()` (line 1089)
- `save_token_usage_to_csv_openrouter()` (line 1340)
- `save_token_usage_to_csv()` (line 1399)
- `_encode_image_to_base64()` (line 472) - Image encoding for AI prompts
- `configure_ai_model()` (line 9142) - AI model selection menu

**Extract to:** `app/core/ai_wrapper.py`

---

### 2. Data Processing & Normalization (Lines 1465-2720)

**Functions:**
- `linear_interpolation()` (line 1465) - Fill missing data with linear interpolation
- `cubic_interpolation()` (line 1536) - Cubic spline interpolation
- `bspline_interpolation()` (line 1743) - B-spline interpolation
- `smooth_data()` (line 1643, 2720) - Smooth time series data (DUPLICATE)
- `smooth_transition()` (line 1491) - Smooth value transitions
- `process_data()` (line 2611) - Process raw data
- `process_file_data()` (line 2625) - Process file-based data
- `remove_ispartial()` (line 2603) - Remove partial data flags
- `normalize_dataset()` (line 9753) - Normalize single dataset
- `normalize_dataset_full()` (line 9780) - Full normalization
- `process_dataset()` (line 9618) - Process single dataset
- `process_dataset_full()` (line 9692) - Full dataset processing
- `process_and_normalize_datasets()` (line 9820) - Batch processing
- `process_and_normalize_datasets_full()` (line 9849) - Full batch processing
- `get_file_data()` (line 1912) - Load data from file
- `get_file_data2()` (line 9933) - Load data with source selection
- `create_combined_dataset()` (line 9975) - Combine multiple datasets
- `create_combined_dataset2()` (line 10000) - Combine with normalization

**Extract to:** `app/core/data_processor.py`

---

### 3. Statistical Analysis (Lines 2015-5768)

**Functions:**
- `fourier_analisys()` (line 2015) - Fourier analysis (typo: analisys)
- `fourier_analysis2()` (line 2066) - Enhanced Fourier analysis
- `seasonal_analysis()` (line 2304) - Seasonal decomposition
- `seasonal_distribution()` (line 1811) - Seasonal distribution analysis
- `find_best_arima_params()` (line 2389) - Auto ARIMA parameter selection
- `arima_model()` (line 2423) - ARIMA modeling
- `calculate_yearly_average()` (line 3541) - Yearly averages
- `calculate_period_averages()` (line 3561) - Multi-period averages
- `calculate_combined_trend_metrics()` (line 3592) - Trend metrics
- `calculate_trend()` (line 4901) - Trend calculation
- `analyze_trends()` (line 4997) - Trend analysis
- `plot_source_correlation_heatmap()` (line 4922) - Correlation heatmap
- `analyze_source_correlations_regressions()` (line 5241) - Correlation + regression
- `perform_pca_analysis()` (line 5491) - PCA analysis
- `format_polynomial_equation()` (line 5193) - Format polynomial equations
- `format_analysis_to_csv()` (line 3657) - Format analysis results

**Extract to:** `app/core/analytics.py`

---

### 4. Visualization & Plotting (Lines 2771-4880)

**Functions:**
- `setup_source_subplot()` (line 2771) - Setup subplot for sources
- `setup_source_bar_subplot()` (line 2882) - Bar chart subplot
- `setup_subplot()` (line 3318) - Generic subplot setup
- `setup_bar_subplot()` (line 3515) - Bar chart setup
- `plot_and_analyze_combined_trends()` (line 3698) - Combined trend plots
- `plot_combined_averages_bars()` (line 3855) - Combined bar charts
- `check_trends2()` (line 4046) - Trend checking with plots
- `relative_comparison()` (line 3091) - Relative comparison plots
- `relative_comparison2()` (line 2915) - Enhanced relative comparison

**Keep in:** `analysis.py` (visualization is tightly coupled to CLI)

---

### 5. Report Generation (Lines 6654-9142)

**Functions:**
- `csv2table()` (line 6654) - Convert CSV to HTML table
- `report_pdf()` (line 6680) - Generate PDF report
- `report_pdf2()` (line 7911) - Enhanced PDF report
- `generate_pdf_toc()` (line 9282) - Generate PDF table of contents
- `add_image_to_report()` (line 1996) - Add image to report
- `generate_markdown_toc()` (line 1975) - Generate markdown TOC
- `update_readme()` (line 10281) - Update README with report info

**Keep in:** `analysis.py` (report generation is CLI-specific)

---

### 6. Utility Functions (Lines 438-1975)

**Functions:**
- `banner_msg()` (line 438) - Print banner message
- `eng_notation()` (line 443) - Engineering notation
- `eng_format()` (line 452) - Engineering format
- `get_unique_filename()` (line 460) - Generate unique filename
- `create_unique_filename()` (line 4880) - Create unique filename
- `countdown_timer()` (line 1067) - Countdown timer
- `delay_with_progress()` (line 6281) - Delay with progress bar
- `PPRINT()` (line 1971) - Pretty print
- `replace_spaces_with_newlines()` (line 2705) - String manipulation
- `search_keyword_term_dict()` (line 2586) - Search keyword dictionary

**Keep in:** `analysis.py` (CLI utilities)

---

### 7. Menu & CLI Interface (Lines 1681-10829)

**Functions:**
- `main_menu()` (line 1681) - Main menu
- `top_level_menu()` (line 9244) - Top-level menu
- `get_user_selections()` (line 1705) - Get user selections
- `init_variables()` (line 5768) - Initialize variables
- `results()` (line 5816) - Display results
- `ai_analysis()` (line 6303) - AI analysis menu
- `display_combined_datasets()` (line 10055) - Display datasets
- `get_all_keywords()` (line 9549) - Get all keywords
- `select_multiple_data_sources()` (line 9557) - Select data sources
- `get_filenames_for_keyword()` (line 9605) - Get filenames
- `generate_all_reports()` (line 10381) - Generate all reports
- `generate_all_reports2()` (line 10650) - Enhanced report generation
- `main()` (line 10110) - Main entry point

**Keep in:** `analysis.py` (CLI interface)

---

## Extraction Strategy

### Phase 3a: Extract AI Wrapper (LOW RISK)
**Target:** `app/core/ai_wrapper.py`
**Lines:** 132-1465 (~1,333 lines)
**Functions:** 9 functions + 1 class
**Dependencies:** `google.generativeai`, `openai`, `base64`, `PIL.Image`

### Phase 3b: Extract Data Processor (MEDIUM RISK)
**Target:** `app/core/data_processor.py`
**Lines:** 1465-2720, 9618-10055 (~2,500 lines)
**Functions:** 18 functions
**Dependencies:** `pandas`, `numpy`, `scipy.interpolate`, `app.core.tools`

### Phase 3c: Extract Analytics (MEDIUM RISK)
**Target:** `app/core/analytics.py`
**Lines:** 2015-5768 (~3,753 lines)
**Functions:** 16 functions
**Dependencies:** `pandas`, `numpy`, `scipy`, `statsmodels`, `sklearn`, `plotly`

---

## Import Dependencies

### Current Imports (analysis.py)
```python
from app.core.tools import tool_file_dic  # Line 310 (Phase 2)
```

### New Imports (after Phase 3)
```python
from app.core.tools import tool_file_dic
from app.core.ai_wrapper import (
    LaTeXToHTMLConverter,
    ai_prompt,
    ai_prompt2,
    ai_prompt3,
    ai_prompt_smart,
    save_token_usage_to_csv,
    save_token_usage_to_csv_groq,
    save_token_usage_to_csv_openrouter,
    configure_ai_model
)
from app.core.data_processor import (
    linear_interpolation,
    cubic_interpolation,
    bspline_interpolation,
    smooth_data,
    process_data,
    process_file_data,
    normalize_dataset,
    process_dataset,
    create_combined_dataset,
    create_combined_dataset2,
    get_file_data2
)
from app.core.analytics import (
    fourier_analysis2,
    seasonal_analysis,
    arima_model,
    find_best_arima_params,
    calculate_trend,
    analyze_trends,
    plot_source_correlation_heatmap,
    analyze_source_correlations_regressions,
    perform_pca_analysis
)
```

---

## Risk Assessment

### LOW RISK
- AI wrapper extraction (self-contained, minimal dependencies)
- Utility functions (simple, no state)

### MEDIUM RISK
- Data processor extraction (used by many functions)
- Analytics extraction (complex dependencies)

### HIGH RISK
- Visualization functions (tightly coupled to CLI)
- Report generation (uses many extracted functions)

---

## Testing Strategy

### Unit Tests
- Test each extracted module independently
- Mock dependencies (pandas DataFrames, AI APIs)

### Integration Tests
- Test `analysis.py` still works with `--help`
- Test `analysis.py` can execute basic operations
- Test imported functions work correctly

### Regression Tests
- Compare outputs before/after extraction
- Verify no functionality lost

---

## Success Criteria

- ✅ `app/core/ai_wrapper.py` created with 9 functions + 1 class
- ✅ `app/core/data_processor.py` created with 18 functions
- ✅ `app/core/analytics.py` created with 16 functions
- ✅ `analysis.py` updated to import from new modules
- ✅ `python analysis.py --help` works
- ✅ No import errors when running `analysis.py`
- ✅ Tests pass (or baseline documented)
- ✅ Git commit created

---

## Notes

1. **Duplicate Functions:** `smooth_data()` appears twice (lines 1643, 2720) - consolidate
2. **Typo:** `fourier_analisys()` should be `fourier_analysis()` - fix during extraction
3. **Global State:** AI model configuration uses global `SELECTED_AI_MODEL` - keep in wrapper
4. **CLI Coupling:** Many functions print to console - keep printing in `analysis.py`, extract logic only

---

**Status:** Analysis complete - Ready for extraction
