# Current Repository Architecture

```mermaid
flowchart LR
    subgraph RootDir["Root Directory"]
        AnalysisFile["analysis.py"]
        DashboardRoot["dashboard.py"]
        DatabaseFile["database.py"]
        ToolsFile["tools.py"]
        PromptsFile["prompts.py"]
        DataProcessor["data_processor.py"]
        CorrelationFile["correlation.py"]
        ConfigFile["config.py"]
    end

    subgraph FixScripts["Fix Scripts"]
        Fix2["fix_dataframe_indexing.py"]
        Fix3["fix_translation_issue.py"]
        Fix4["fix_source_names.py"]
    end

    subgraph DashboardAppDir["dashboard_app"]
        AppFile["app.py"]
        TranslationsFile["translations.py"]
        FixSourceMap["fix_source_mapping.py"]
    end

    subgraph DataDir["Data Folders"]
        DataFolder["data/"]
        RawData["rawData/"]
        OutputFolder["output/"]
        Processed["processed_data/"]
        DBase["dbase/"]
    end

    DashboardRoot --> CorrelationFile
    DashboardRoot --> DataFolder
    DashboardRoot --> ToolsFile
  
    AnalysisFile --> PromptsFile
    AnalysisFile --> ToolsFile
    AnalysisFile --> DataFolder
  
    AppFile --> DatabaseFile
    AppFile --> ToolsFile
    AppFile --> FixScripts
    AppFile --> TranslationsFile
    AppFile --> FixSourceMap
    AppFile --> DataFolder

    style AnalysisFile fill:#f9f
    style AppFile fill:#f9f
    style FixScripts fill:#eee

```

## Key Observations

1. **Dual Entry Points**: Both `dashboard.py` (root) and `dashboard_app/app.py` appear to be entry points for Dash applications. `dashboard_app/app.py` seems more evolved/recent but relies on root modules via `sys.path` editing.
2. **Monolithic Analysis**: `analysis.py` is extremely large and cohesive, handling AI, plotting, and reporting.
3. **Root Crowding**: The root directory is cluttered with `fix_*` and `test_*` scripts, mixing production code with ad-hoc maintenance scripts.
4. **Data Fragmentation**: Data exists in `data/`, `rawData/`, `dbase/`, `processed_data/`, and `Informes/`.
