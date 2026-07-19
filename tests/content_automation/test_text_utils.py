from content_automation.text_utils import slugify_heading


def test_slugify_heading_matches_plan_example():
    assert (
        slugify_heading("Why observability changes how teams ship AI features")
        == "why-observability-changes-how-teams-ship-ai-features"
    )


def test_slugify_heading_strips_punctuation_and_collapses_whitespace():
    assert (
        slugify_heading("  Hello, World!!   Multiple   Spaces  ")
        == "hello-world-multiple-spaces"
    )
