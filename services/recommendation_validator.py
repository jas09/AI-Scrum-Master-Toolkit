import re

def get_section_content(text: str, section_name: str) -> str:
    """
    Extract content belonging to a section until
    the next recognized section heading.
    """

    headings = ["Recommended Action","Owner","Success Metric"]

    pattern = (
        rf"(?ims)^[ \t]*{re.escape(section_name)}[ \t]*:[ \t]*"
        rf"(.*?)"
        rf"(?=^[ \t]*(?:{'|'.join(map(re.escape, headings))})[ \t]*:|\Z)")

    match = re.search(pattern, text)
    if not match:
        return ""
    return match.group(1).strip()


def validate_recommendation(recommendation: str) -> dict:

    action = get_section_content(recommendation, "Recommended Action")
    owner = get_section_content(recommendation, "Owner")
    success_metric = get_section_content(recommendation, "Success Metric")

    checks = {
        "has_action": bool(action),
        "has_owner": bool(owner),
        "has_success_metric": bool(success_metric),
        "has_numeric_target": bool(
            re.search(r"\b\d+\s*(?:%|(?:working\s+)?hours?\b|days?\b|minutes?\b)",success_metric.lower()))}

    return {
        "is_valid": all(checks.values()),
        "checks": checks}