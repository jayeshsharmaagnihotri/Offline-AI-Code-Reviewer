# utils/visualizer.py
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

def generate_dashboard(df: pd.DataFrame, output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)

    if df.empty:
        print("No issues detected to display on the dashboard.")
        return

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Chart 1: Severity Distribution
    severity_counts = df['severity'].value_counts()
    colors = {'High': '#ff4d4d', 'Medium': '#ffa64d', 'Low': '#4da6ff'}
    chart_colors = [colors.get(x, '#cccccc') for x in severity_counts.index]

    ax1.pie(severity_counts, labels=severity_counts.index, autopct='%1.1f%%', colors=chart_colors, startangle=140)
    ax1.set_title("Issue Severity Distribution")

    # Chart 2: Issues Per File
    file_counts = df['file_name'].value_counts()
    file_counts.plot(kind='barh', ax=ax2, color='#4da6ff')
    ax2.set_title("Issues Detected Per File")
    ax2.set_xlabel("Count")

    plt.tight_layout()
    chart_path = output_dir / "summary_dashboard.png"
    plt.savefig(chart_path)
    plt.close()
    print(f"Dashboard saved to {chart_path}")