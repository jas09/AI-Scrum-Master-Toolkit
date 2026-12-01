# This service will retrieve historical feedback and calculate recurring issues using Python
# We'll start with deterministic keyword-based detection. Later, we can make it more sophisticated using semantic similarity

from pathlib import Path
from services.llm_service import generate_response
from collections import Counter
from services.database_service import get_all_retrospectives


ISSUE_KEYWORDS = {
    "Code Review Delays": [
        "code review",
        "pull request",
        "pr review"
    ],

    "QA Environment Issues": [
        "qa environment",
        "test environment",
        "environment instability"
    ],

    "Dependency Issues": [
        "dependency",
        "external dependency",
        "blocked by"
    ],

    "Requirements Clarity": [
        "unclear requirements",
        "requirement ambiguity",
        "unclear acceptance criteria"
    ],

    "Sprint Carryover": [
        "carried over",
        "carryover",
        "spillover"
    ],

    "Testing Delays": [
        "testing delay",
        "testing took longer",
        "qa delay"]}


def detect_recurring_issues():
    records = get_all_retrospectives()
    issue_counts = Counter()
    issue_sprints = {}
    for record in records:

        sprint_name = record[1]
        improvements = record[3] or ""

        feedback = improvements.lower()

        for issue, keywords in ISSUE_KEYWORDS.items():
            if any(keyword in feedback for keyword in keywords):
                issue_counts[issue] += 1
                issue_sprints.setdefault(issue, []).append(sprint_name)

    recurring_issues = []

    for issue, count in issue_counts.items():
        if count >= 2:
            recurring_issues.append({"issue": issue,"occurrences": count,"sprints": issue_sprints[issue]})

    return recurring_issues




def analyze_historical_patterns():

    records = get_all_retrospectives()

    recurring_issues = detect_recurring_issues()

    if not recurring_issues:
        return "No recurring issues found for AI analysis."

    historical_data = ""

    for record in records:

        historical_data += f"""
Sprint: {record[1]}

What went well:
{record[2]}

Improvement areas:
{record[3]}

Suggestions:
{record[4]}

Previous AI Analysis:
{record[5]}

------------------------------
"""

    historical_data += "\nRECURRING ISSUES IDENTIFIED BY PYTHON:\n"

    for item in recurring_issues:

        historical_data += f"""
Issue: {item['issue']}
Occurrences: {item['occurrences']}
Sprints: {', '.join(item['sprints'])}
"""

    project_root = Path(__file__).resolve().parent.parent

    prompt_path = (
        project_root /
        "prompts" /
        "historical_analysis_prompt.txt"
    )

    prompt_template = prompt_path.read_text(encoding="utf-8")

    prompt = prompt_template.replace(
        "{historical_data}",
        historical_data
    )

    return generate_response(prompt)