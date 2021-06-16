from src.idea_forge import idea_bundle


def test_idea_bundle_has_hooks():
    bundle = idea_bundle(seed=5)
    assert "hooks" in bundle
    assert len(bundle["hooks"]) == 2
