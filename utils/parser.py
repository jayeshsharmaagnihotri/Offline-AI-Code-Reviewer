# utils/parser.py
import pandas as pd

def build_dataframe(all_issues: list[dict]) -> pd.DataFrame:
    if not all_issues:
        return pd.DataFrame(columns=["file_name", "title", "description", "severity", "recommendation"])
    df = pd.DataFrame(all_issues)
    return df