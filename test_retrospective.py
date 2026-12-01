from modules.retrospective_coach import analyze_retrospective


retrospective_data = """
What went well:
- Requirements were clear.
- Developer and QA collaboration improved.

What did not go well:
- Code reviews took too long.
- QA environment was unstable.
- Two stories were carried over to the next Sprint.

Suggestions:
- Start code reviews earlier.
- Improve QA environment monitoring.
- Identify dependencies before Sprint Planning.
"""

result = analyze_retrospective(retrospective_data)

print("\n" + "=" * 60)
print("AI RETROSPECTIVE COACH - ANALYSIS")
print("=" * 60)

print(result)
