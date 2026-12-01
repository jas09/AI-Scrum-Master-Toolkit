from services.llm_service import generate_response

prompt = """
Act as an experienced Scrum Master.

Explain how to improve code review delays in a Sprint.
Give 3 practical recommendations.
"""

result = generate_response(prompt)
print(result)