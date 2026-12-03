# End Semester Mini Project Proposal

## Project Title

**Offline AI Code Reviewer & Vulnerability Audit Dashboard using Python and Ollama**

---

# 1. Project Overview

### Project Type

Desktop-based Python Application

### Domain

Artificial Intelligence + Software Engineering + Cybersecurity

### Problem Statement

Modern developers frequently rely on cloud-based AI services (such as ChatGPT, GitHub Copilot, or Gemini) to review code and identify bugs. However, these services require uploading source code to external servers, which creates concerns regarding:

* Source code privacy
* Intellectual property protection
* Internet dependency
* API costs
* Limited availability in restricted environments

Many organizations prohibit sending proprietary code outside their internal network.

This project proposes a completely **offline AI-powered code review system** that performs automated code quality analysis and basic vulnerability auditing using a locally running Large Language Model (LLM) through **Ollama**, ensuring that source code never leaves the user's machine.

---

# 2. Aim

To design and develop an offline AI-based application capable of:

* Reviewing Python source code
* Detecting coding mistakes
* Identifying common security vulnerabilities
* Assigning severity levels
* Generating a visual dashboard summarizing project health

---

# 3. Objectives

The proposed system should:

* Scan a local project directory
* Detect all Python files
* Analyze each file using a local LLM
* Identify:

  * Bugs
  * Security issues
  * Bad coding practices
  * Performance concerns
* Classify issues as:

  * High
  * Medium
  * Low
* Store analysis results in structured format
* Display charts summarizing project quality
* Operate without an internet connection

---

# 4. Existing System

Current code review methods include:

* Manual code review
* Cloud AI services
* Static analysis tools

### Limitations

* Manual reviews are time-consuming.
* Cloud AI raises privacy concerns.
* Many static analyzers rely on predefined rules and may miss contextual issues.

---

# 5. Proposed System

The proposed application integrates:

* Python
* Ollama
* Local LLM (Qwen2.5-Coder)
* Pandas
* Matplotlib

The system analyzes code locally and generates structured reports without exposing project files externally.

---

# 6. Expected Workflow

```
User selects project folder

↓

Python scans directory

↓

Reads every .py file

↓

Sends code to Ollama

↓

Local AI reviews code

↓

Returns structured findings

↓

Python extracts results

↓

Store in DataFrame

↓

Generate Dashboard

↓

Display Summary Report
```

---

# 7. Major Modules

## Module 1

### Project Scanner

Responsibilities

* Select folder
* Scan recursively
* Find Python files
* Ignore unnecessary folders

Output

List of Python files

---

## Module 2

### File Reader

Responsibilities

* Read source code
* Handle encoding
* Ignore binary files

Output

Python code as text

---

## Module 3

### AI Review Engine

Responsibilities

Send prompt to local Ollama model.

The model evaluates:

* Code quality
* Logic errors
* Possible bugs
* Security vulnerabilities
* Performance issues
* Best practices

Output

Structured AI response

---

## Module 4

### Result Parser

Responsibilities

Convert AI response into structured information.

Example fields

* File name
* Issue title
* Description
* Severity
* Recommendation

Store inside a Pandas DataFrame.

---

## Module 5

### Dashboard

Responsibilities

Display:

* Total files analyzed
* Total issues
* High severity count
* Medium severity count
* Low severity count

Generate charts using Matplotlib.

---

# 8. OOP Design

## Base Class

### CodeAnalyzer

Responsibilities

* Read file
* Send prompt
* Receive AI response

Methods

* read_file()
* analyze()
* parse_output()

---

## Derived Class

### SecurityAuditor

Additional Responsibilities

* Detect security vulnerabilities
* Identify unsafe coding practices

Examples

* Hardcoded passwords
* Unsafe file handling
* Dangerous eval() usage
* Command injection risks

---

## Derived Class

### StyleChecker

Additional Responsibilities

Evaluate:

* Naming conventions
* Code readability
* Documentation
* Formatting
* Best practices

---

## (Optional) Derived Class

### PerformanceAnalyzer

Checks

* Inefficient loops
* Repeated computations
* Large memory usage
* Slow algorithms

---

# 9. Exception Handling

The project demonstrates Python exception handling by managing:

| Exception          | Purpose                    |
| ------------------ | -------------------------- |
| FileNotFoundError  | Missing files              |
| PermissionError    | Access denied              |
| UnicodeDecodeError | Invalid encoding           |
| ConnectionError    | Ollama service unavailable |
| Timeout            | AI response delay          |
| JSONDecodeError    | Invalid AI response        |
| KeyboardInterrupt  | User cancellation          |

---

# 10. File Handling

The project uses:

* os
* pathlib
* open()
* with statement

Operations include:

* Directory traversal
* Reading Python files
* Saving reports
* Exporting CSV results

---

# 11. Data Processing

Using Pandas:

Store

* File name
* Severity
* Issue type
* Recommendation
* Timestamp

Possible analysis:

* Most problematic file
* Most common issue
* Severity counts
* Issues per file

---

# 12. Visualization

Possible charts:

### Bar Chart

Issues per file

---

### Pie Chart

Issue severity distribution

---

### Horizontal Bar

Most common issue types

---

### Summary Dashboard

Display:

* Files scanned
* Files with issues
* Total vulnerabilities
* Overall project health score (optional)

---

# 13. Technologies Used

| Technology         | Purpose                   |
| ------------------ | ------------------------- |
| Python             | Main programming language |
| Ollama             | Local AI inference        |
| Qwen2.5-Coder 1.5B | AI code review model      |
| Pandas             | Data processing           |
| Matplotlib         | Visualization             |
| OS / Pathlib       | File handling             |
| Requests           | Ollama API communication  |
| JSON               | Structured responses      |

---

# 14. Project Folder Structure

```
Offline_AI_Code_Reviewer/

│
├── main.py
├── config.py
│
├── analyzers/
│   ├── code_analyzer.py
│   ├── security_auditor.py
│   ├── style_checker.py
│
├── utils/
│   ├── file_reader.py
│   ├── parser.py
│   ├── visualizer.py
│
├── reports/
│
├── sample_projects/
│
└── README.md
```

---

# 15. Syllabus Mapping

| Unit               | Implementation                                     |
| ------------------ | -------------------------------------------------- |
| OOP                | Base class `CodeAnalyzer` with inherited analyzers |
| Inheritance        | `SecurityAuditor`, `StyleChecker` subclasses       |
| Exception Handling | File, network, parsing, and runtime error handling |
| File Handling      | Reading Python files from directories              |
| Data Processing    | Pandas DataFrame for structured results            |
| Visualization      | Matplotlib charts and dashboard                    |

---

# 16. Expected Outputs

* Folder scanning report
* AI-generated review for each file
* Severity classification
* CSV report
* Dashboard with charts
* Summary statistics

---

# 17. Future Enhancements

* Support Java, C++, JavaScript, and C#.
* PDF/HTML report generation.
* GUI using Tkinter or PyQt.
* Trend analysis across multiple scans.
* Plugin architecture for custom analyzers.
* Integration with Git repositories and pre-commit hooks.
* Rule-based static analysis combined with AI review for improved accuracy.
* Compare two project versions to highlight newly introduced issues.

---

# 18. Advantages

* Fully offline operation.
* Privacy-preserving; source code remains on the local machine.
* No API subscription costs.
* Demonstrates practical AI integration with Python.
* Strong alignment with the course syllabus.
* Easily extensible for future academic or personal projects.

---

# 19. Scope and Limitations

### Scope

* Analyze Python source files.
* Perform AI-assisted code review and basic vulnerability auditing.
* Visualize findings through a dashboard.
* Operate on local systems without internet access.

### Limitations

* Quality of analysis depends on the chosen local LLM (e.g., Qwen2.5-Coder 1.5B).
* AI findings may include false positives or miss complex vulnerabilities.
* Initial version targets Python only.
* Intended as an educational tool, not a replacement for professional security audits.

---

# 20. Why This Project is Suitable as a Mini Project

* Covers all required syllabus topics (OOP, Inheritance, Exception Handling, File Handling, Data Processing, Visualization).
* Solves a practical software engineering problem.
* Uses modern AI technology while remaining technically manageable.
* Demonstrates object-oriented design, data analysis, and visualization in a single application.
* Has clear opportunities for future enhancement into a major project or research prototype.
