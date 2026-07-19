from content_automation.formats import FORMATS


def test_formats_registry_has_exact_three_entries():
    assert FORMATS == {
        "technical_explainer": "skills/generate_technical_explainer.md",
        "sales_asset": "skills/generate_sales_asset.md",
        "video_script": "skills/generate_video_script.md",
    }


def test_formats_is_a_plain_dict():
    assert isinstance(FORMATS, dict)
