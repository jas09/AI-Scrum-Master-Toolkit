from services.recommendation_validator import validate_recommendation


def test_ai_recommendation_contains_measurable_success_metric():

    ai_response = """
    Recommended Action:
    Introduce a code review rotation and review checklist.

    Owner:
    Development Team

    Success Metric:
    Ensure 90% of pull requests receive their first review
    within 24 working hours during the next Sprint.
    """

    result = validate_recommendation(ai_response)

    assert result["is_valid"] is True
    assert all(result["checks"].values())


def test_ai_rejects_vague_recommendation():

    ai_response = """
    Recommended Action:
    Improve code reviews.

    Owner:
    Team

    Success Metric:
    Code reviews should be better.
    """

    result = validate_recommendation(ai_response)

    assert result["is_valid"] is False
    assert result["checks"]["has_action"] is True
    assert result["checks"]["has_owner"] is True
    assert result["checks"]["has_success_metric"] is True
    assert result["checks"]["has_numeric_target"] is False


def test_ai_rejects_sprint_number_without_measurable_target():

    ai_response = """
    Recommended Action:
    Improve code review collaboration.

    Owner:
    Development Team

    Success Metric:
    Improve code reviews during Sprint 2.
    """

    result = validate_recommendation(ai_response)

    assert result["is_valid"] is False
    assert result["checks"]["has_numeric_target"] is False


def test_ai_rejects_recommendation_with_empty_owner():

    ai_response = """
    Recommended Action:
    Improve code reviews.

    Owner:

    Success Metric:
    90% of reviews completed within 24 hours.
    """

    result = validate_recommendation(ai_response)

    assert result["is_valid"] is False
    assert result["checks"]["has_owner"] is False


def test_ai_rejects_recommendation_with_empty_action():

    ai_response = """
    Recommended Action:

    Owner:
    Development Team

    Success Metric:
    90% of reviews completed within 24 hours.
    """

    result = validate_recommendation(ai_response)

    assert result["is_valid"] is False
    assert result["checks"]["has_action"] is False


def test_ai_rejects_recommendation_with_empty_success_metric():

    ai_response = """
    Recommended Action:
    Introduce a code review checklist.

    Owner:
    Development Team

    Success Metric:
    """

    result = validate_recommendation(ai_response)

    assert result["is_valid"] is False
    assert result["checks"]["has_success_metric"] is False
    assert result["checks"]["has_numeric_target"] is False