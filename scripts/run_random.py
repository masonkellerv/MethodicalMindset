"""Simple CLI to spin a new prompt from the SparkLab Archive."""
import argparse
import textwrap

from src.random_prompt import build_prompt


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a quick SparkLab idea prompt.")
    parser.add_argument("--seed", type=int, help="Optional seed for reproducible prompts.", default=None)
    args = parser.parse_args()

    prompt = build_prompt(seed=args.seed)
    wrapper = textwrap.TextWrapper(width=72)

    print("--- SparkLab Quick Prompt ---")
    print(f"Theme: {prompt['theme']}")
    print(f"Format: {prompt['format']}")
    print(f"Constraint: {prompt['constraint']}")
    print(f"Ingredient: {prompt['ingredient']}")
    print(wrapper.fill(prompt['blurb']))


if __name__ == "__main__":
    main()
