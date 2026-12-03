# main.py
import pandas as pd
from pathlib import Path
from config import DEFAULT_PROJECT_DIR, REPORTS_DIR
from utils.file_reader import scan_python_files, read_file_content
from utils.parser import build_dataframe
from utils.visualizer import generate_dashboard
from analyzers.code_analyzer import CodeAnalyzer
from analyzers.security_auditor import SecurityAuditor
from analyzers.style_checker import StyleChecker

def main():
    print("--- Offline AI Code Reviewer & Security Auditor ---")
    user_input = input(f"Enter target project folder path (Default: {DEFAULT_PROJECT_DIR}): ").strip()
    target_dir = user_input if user_input else DEFAULT_PROJECT_DIR

    try:
        files = scan_python_files(target_dir)
        print(f"Found {len(files)} Python file(s) for analysis.\n")
    except Exception as e:
        print(f"Error reading directory: {e}")
        return

    # Instantiate Analyzers
    analyzers = [
        CodeAnalyzer(),
        SecurityAuditor(),
        StyleChecker()
    ]

    all_issues = []

    for file_path in files:
        print(f"Analyzing: {file_path.name}...")
        content = read_file_content(file_path)

        for analyzer in analyzers:
            try:
                issues = analyzer.analyze(file_path, content)
                all_issues.extend(issues)
            except ConnectionError as ce:
                print(f"Critical Error: {ce}")
                return
            except Exception as ex:
                print(f"Skipping {file_path.name} for analyzer {analyzer.__class__.__name__}: {ex}")

    # Aggregation & Reporting
    df = build_dataframe(all_issues)
    reports_path = Path(REPORTS_DIR)
    reports_path.mkdir(parents=True, exist_ok=True)

    csv_path = reports_path / "audit_report.csv"
    df.to_csv(csv_path, index=False)
    print(f"\nReport generated: {csv_path}")

    # Visual Analytics
    generate_dashboard(df, reports_path)

if __name__ == "__main__":
    main()