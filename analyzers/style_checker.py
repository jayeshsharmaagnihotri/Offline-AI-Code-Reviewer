# analyzers/style_checker.py
from analyzers.code_analyzer import CodeAnalyzer

class StyleChecker(CodeAnalyzer):
    """Derived Class: Focuses on readability, docstrings, and PEP8 standards."""
    def _build_prompt(self, code_content: str) -> str:
        return f"""
You are a PEP 8 and Python Style Auditor.
Evaluate the following Python code against standard PEP 8 guidelines:
- Function and variable naming conventions (snake_case)
- Class naming conventions (PascalCase)
- Missing module, class, or function docstrings (only for multi-line or non-trivial functions)
- Unused imports or variables

Rules:
1. Do NOT flag standard single-line scripts like `print("hello world")` for missing docstrings unless it defines functions/classes.
2. If the code adheres to PEP 8, return an empty list: {{"issues": []}}.

Python Source Code:
{code_content}
"""