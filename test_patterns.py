from services.pattern_service import detect_recurring_issues


issues = detect_recurring_issues()

print("\n===== CROSS-SPRINT PATTERN ANALYSIS =====")

if issues:
    for item in issues:
        print(f"\nIssue: {item['issue']}")
        print(f"Occurrences: {item['occurrences']}")
        print(f"Sprints: {', '.join(item['sprints'])}")

else:
    print("No recurring issues detected.")