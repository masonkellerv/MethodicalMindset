"""Basic sanity checks for the prompt builder."""

from src.random_prompt import build_prompt


def test_builds_prompt_with_all_keys() -> None:
    prompt = build_prompt(seed=123)

    assert "theme" in prompt
    assert "constraint" in prompt
    assert "format" in prompt
    assert "ingredient" in prompt
    assert "blurb" in prompt


def test_prompt_is_deterministic_with_seed() -> None:
    first = build_prompt(seed=123)
    second = build_prompt(seed=123)
    assert first == second
