from modules import retrospective_coach


def test_analyze_retrospective_builds_prompt_and_returns_analysis(monkeypatch, tmp_path):

    # Arrange: create a temporary prompt file
    prompt_file = tmp_path / "test_prompt.txt"

    prompt_file.write_text(
        "You are a Scrum Master. Analyze this retrospective:\n"
        "{retrospective_data}",
        encoding="utf-8"
    )

    monkeypatch.setattr(
        retrospective_coach,
        "PROMPT_FILE",
        prompt_file
    )

    # Sample retrospective feedback
    retrospective_data = """
    What Went Well:
    Requirements were clear.

    Improvement Areas:
    Code reviews took longer than expected.
    """

    # Mock the LLM response
    captured_prompts = []

    def fake_generate_response(prompt):
        captured_prompts.append(prompt)
        return "AI identified delayed code reviews as an improvement area."

    monkeypatch.setattr(
        retrospective_coach,
        "generate_response",
        fake_generate_response
    )

    # Act
    result = retrospective_coach.analyze_retrospective(retrospective_data)

    # Assert
    assert result == "AI identified delayed code reviews as an improvement area."

    assert len(captured_prompts) == 1

    assert retrospective_data in captured_prompts[0]

    assert "{retrospective_data}" not in captured_prompts[0]

    assert "You are a Scrum Master" in captured_prompts[0]