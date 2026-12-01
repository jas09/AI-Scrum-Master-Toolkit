from pathlib import Path
from services.llm_service import generate_response


# Locate the project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Locate the retrospective prompt
PROMPT_FILE = PROJECT_ROOT / "prompts" / "retrospective_prompt.txt"


def analyze_retrospective(retrospective_data: str) -> str:

    # Read the prompt from the file
    prompt_template = PROMPT_FILE.read_text(encoding="utf-8")

    # Inject retrospective feedback into the prompt
    prompt = prompt_template.replace("{retrospective_data}",retrospective_data)

    # Send prompt to the local LLM
    analysis = generate_response(prompt)

    return analysis
