import requests
import json
import ast
from pathlib import Path
from config import OLLAMA_URL, MODEL_NAME, TIMEOUT

class CodeAnalyzer:
    def __init__(self, model_name: str = MODEL_NAME):
        self.model_name = model_name

    def _check_python_syntax(self, file_path: Path, code_content: str) -> list[dict]:
        """Uses Python's built-in AST parser to detect real syntax errors locally."""
        try:
            ast.parse(code_content)
            return []  # No syntax error found
        except SyntaxError as e:
            return [{
                "file_name": str(file_path.name),
                "title": "Python Syntax Error",
                "description": f"Syntax error at line {e.lineno}, column {e.offset}: {e.msg}",
                "severity": "High",
                "recommendation": "Fix the syntax error to ensure the Python script can be executed."
            }]

    def _get_json_schema(self) -> dict:
        """Enforces LLM output format matching your system requirements."""
        return {
            "type": "object",
            "properties": {
                "issues": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "title": {"type": "string"},
                            "description": {"type": "string"},
                            "severity": {"type": "string", "enum": ["High", "Medium", "Low"]},
                            "recommendation": {"type": "string"}
                        },
                        "required": ["title", "description", "severity", "recommendation"]
                    }
                }
            },
            "required": ["issues"]
        }

    def _build_prompt(self, code_content: str) -> str:
        return f"""You are a Python Static Code Analyzer.
Analyze the following Python source code for logic bugs, runtime errors, and performance bottlenecks.

Rules:
1. ONLY report actual, existing bugs or inefficiencies in the provided Python code.
2. If the code is valid, bug-free, or very simple (e.g., standard print statements or basic assignments), DO NOT invent issues.
3. If no genuine issues exist, return an empty list: {{"issues": []}}.

Python Source Code:
{code_content}
"""

    def analyze(self, file_path: Path, code_content: str) -> list[dict]:
        # STEP 1: Pre-validation using Python's built-in AST module
        syntax_errors = self._check_python_syntax(file_path, code_content)
        if syntax_errors:
            # If the code cannot even be parsed, return the syntax error immediately without calling Ollama
            return syntax_errors

        # STEP 2: Query Ollama if syntax is valid
        prompt = self._build_prompt(code_content)
        payload = {
            "model": self.model_name,
            "prompt": prompt,
            "stream": False,
            "format": self._get_json_schema(),
            "options": {"temperature": 0.0}
        }

        try:
            response = requests.post(OLLAMA_URL, json=payload, timeout=TIMEOUT)
            response.raise_for_status()
            result_text = response.json().get("response", "{}")
            parsed = json.loads(result_text)

            raw_issues = parsed.get("issues", [])
            filtered_issues = []

            # STEP 3: Post-filter false positives (e.g., "no issues found" confirmations)
            for issue in raw_issues:
                desc = issue.get("description", "").lower()
                rec = issue.get("recommendation", "").lower()

                if "no issues found" in rec or "does not contain" in desc or "no issues found" in desc:
                    continue

                issue["file_name"] = str(file_path.name)
                filtered_issues.append(issue)

            return filtered_issues

        except requests.exceptions.ConnectionError:
            raise ConnectionError("Ollama service is not running. Please start it with 'ollama serve'.")
        except json.JSONDecodeError:
            return []