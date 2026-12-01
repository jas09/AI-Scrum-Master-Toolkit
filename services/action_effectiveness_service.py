from pathlib import Path
from services.database_service import get_all_actions
from services.llm_service import generate_response

PROJECT_ROOT = Path(__file__).resolve().parent.parent

PROMPT_FILE = (PROJECT_ROOT / "prompts" / "action_effectiveness_prompt.txt")


def analyze_action_effectiveness():
    actions = get_all_actions()

    if not actions:
        return "No improvement actions available."

    action_data = ""

    for action in actions:
        action_data += f"""
Action ID: {action[0]}

Origin Sprint: {action[1]}

Action Description: {action[2]}

Suggested Owner: {action[3]}

Target Sprint: {action[4]}

Success Metric: {action[5]}

Status: {action[6]}

Actual Outcome:
{action[7] or "Not provided"}

--------------------------------
"""

    prompt_template = PROMPT_FILE.read_text(encoding="utf-8")
    prompt = prompt_template.replace("{action_data}",action_data)
    return generate_response(prompt)