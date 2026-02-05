#!/usr/bin/env python3
"""
Management Tools Analysis - Application Entry Point

This script provides a unified entry point for running the application in different modes.

Usage:
    python run.py dashboard [--port PORT] [--debug]
    python run.py analysis [--keyword KEYWORD]
    python run.py --help

Examples:
    python run.py dashboard --port 8050
    python run.py dashboard --debug
    python run.py analysis --keyword "Six Sigma"
"""

import argparse
import sys
from pathlib import Path

project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))


def run_dashboard(port: int = 8050, debug: bool = False) -> None:
    from dashboard_app.app import app

    print(f"Starting Management Tools Analysis Dashboard on port {port}...")
    print(f"Debug mode: {'enabled' if debug else 'disabled'}")
    print(f"Access the dashboard at: http://localhost:{port}")

    app.run_server(debug=debug, host="0.0.0.0", port=port)


def run_analysis(keyword: str | None = None) -> None:
    from analysis import main as analysis_main

    print("Running Management Tools Analysis...")
    if keyword:
        print(f"Analyzing keyword: {keyword}")

    analysis_main()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Management Tools Analysis - Unified Application Entry Point",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )

    subparsers = parser.add_subparsers(dest="mode", help="Application mode")

    dashboard_parser = subparsers.add_parser(
        "dashboard", help="Run the interactive Dash dashboard"
    )
    dashboard_parser.add_argument(
        "--port",
        type=int,
        default=8050,
        help="Port to run the dashboard on (default: 8050)",
    )
    dashboard_parser.add_argument(
        "--debug", action="store_true", help="Enable debug mode"
    )

    analysis_parser = subparsers.add_parser("analysis", help="Run statistical analysis")
    analysis_parser.add_argument("--keyword", type=str, help="Keyword to analyze")

    args = parser.parse_args()

    if not args.mode:
        parser.print_help()
        sys.exit(1)

    if args.mode == "dashboard":
        run_dashboard(port=args.port, debug=args.debug)
    elif args.mode == "analysis":
        run_analysis(keyword=args.keyword)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
