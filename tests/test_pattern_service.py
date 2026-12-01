from services import pattern_service


def test_detect_recurring_code_review_delays(monkeypatch):

    # Arrange: create fake retrospective records
    fake_retrospectives = [
        (1, "Sprint 1", "Good teamwork", "Code reviews are taking too long", "", "", ""),
        (2, "Sprint 2", "Stable environment", "Pull request reviews are delayed", "", "", ""),
        (3, "Sprint 3", "Requirements were clear", "PR review turnaround is slow again", "", "", ""),
        (4, "Sprint 4", "Team collaboration was excellent", "No major improvement areas", "", "", ""),]

    # Replace the real database function with our fake data
    monkeypatch.setattr(pattern_service,"get_all_retrospectives",lambda: fake_retrospectives)

    # Act: run pattern detection
    result = pattern_service.detect_recurring_issues()

    # Assert: verify the expected issue was detected
    code_review_issue = next(
        issue for issue in result
            if issue["issue"] == "Code Review Delays")

    assert code_review_issue["occurrences"] == 3

    assert code_review_issue["sprints"] == [
        "Sprint 1",
        "Sprint 2",
        "Sprint 3"]



def test_single_occurrence_is_not_recurring(monkeypatch):

    # Arrange: issue appears in only one Sprint
    fake_retrospectives = [
        (1, "Sprint 1", "Good teamwork",
         "Code reviews are taking too long", "", "", ""),
        (2, "Sprint 2", "Stable environment",
         "No major improvement areas", "", "", ""),
    ]

    monkeypatch.setattr(
        pattern_service,
        "get_all_retrospectives",
        lambda: fake_retrospectives
    )

    # Act
    result = pattern_service.detect_recurring_issues()

    # Assert
    assert not any(
        issue["issue"] == "Code Review Delays"
        for issue in result
    )


def test_detect_multiple_recurring_issues(monkeypatch):

    fake_retrospectives = [
        (1, "Sprint 1", "", "Code reviews are taking too long; external dependency blocked", "", "", ""),
        (2, "Sprint 2", "", "Pull request reviews are delayed; dependency issue", "", "", ""),
        (3, "Sprint 3", "", "PR review turnaround is slow again", "", "", ""),
    ]

    monkeypatch.setattr(
        pattern_service,
        "get_all_retrospectives",
        lambda: fake_retrospectives
    )

    result = pattern_service.detect_recurring_issues()

    issue_counts = {
        issue["issue"]: issue["occurrences"]
        for issue in result
    }

    assert issue_counts["Code Review Delays"] == 3
    assert issue_counts["Dependency Issues"] == 2
    assert len(result) == 2