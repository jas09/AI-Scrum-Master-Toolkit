def find_unsupported_claims(ai_response, unsupported_claims):

    normalized_response = " ".join(ai_response.lower().split())

    detected_claims = []

    for claim in unsupported_claims:
        if claim.lower() in normalized_response:
            detected_claims.append(claim)

    return detected_claims


def test_ai_analysis_rejects_unsupported_root_cause():

    ai_response = """
    Root Cause:
    The team did not have sufficient reviewer availability.
    """

    unsupported_claims = [
        "sufficient reviewer availability",
        "lack of developer skills",
        "poor team communication",
        "inadequate management support"
    ]

    detected_claims = find_unsupported_claims(
        ai_response,
        unsupported_claims
    )

    assert detected_claims == ["sufficient reviewer availability"]


def test_ai_analysis_accepts_supported_observation():

    ai_response = """
    Improvement Area:
    Code reviews took longer than expected.

    Root Cause:
    The available retrospective feedback does not establish
    the reason for the delay.
    """

    unsupported_claims = [
        "sufficient reviewer availability",
        "lack of developer skills",
        "poor team communication",
        "inadequate management support"
    ]

    detected_claims = find_unsupported_claims(
        ai_response,
        unsupported_claims
    )

    assert detected_claims == []

    normalized_response = " ".join(ai_response.lower().split())

    assert "code reviews took longer than expected" in normalized_response
    assert "does not establish the reason" in normalized_response