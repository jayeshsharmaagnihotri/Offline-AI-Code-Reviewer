# analyzers/security_auditor.py
from analyzers.code_analyzer import CodeAnalyzer

class SecurityAuditor(CodeAnalyzer):
    """Derived Class: Focuses specifically on security vulnerabilities and unsafe functions."""
    def _build_prompt(self, code_content: str) -> str:
        return f"""
You are a Python Security Auditor specializing in OWASP and Python-specific vulnerabilities.
Audit the following Python source code for:
- Unsafe execution functions: eval(), exec(), compile()
- Insecure deserialization: pickle.loads(), yaml.unsafe_load()
- Command injection: subprocess or os.system with shell=True
- Hardcoded sensitive data: passwords, secret keys, API tokens
- Insecure file/network operations

Rules:
1. DO NOT report security checks that passed (e.g., do NOT report "No SQL injection found").
2. Only return an issue if an actual security risk exists in the code.
3. If the code has no security risks, return an empty list: {{"issues": []}}.

Python Source Code:
{code_content}
"""