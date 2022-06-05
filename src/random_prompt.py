"""Minimal generator for the SparkLab Archive."""
import json
import random
from pathlib import Path
from typing import Dict, List

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "idea_vocab.json"


def load_vocab() -> Dict[str, List[str]]:
    """Read the vocab file and return its sections."""
    with DATA_FILE.open() as handle:
        return json.load(handle)


def pick_one(items: List[str], rng: random.Random) -> str:
    return rng.choice(items)


def build_prompt(seed: int = None) -> Dict[str, str]:
    """Build a single random prompt from the available sections."""
    rng = random.Random(seed)
    vocab = load_vocab()
    prompt = {
        "theme": pick_one(vocab["themes"], rng),
        "constraint": pick_one(vocab["constraints"], rng),
        "format": pick_one(vocab["formats"], rng),
        "ingredient": pick_one(vocab["ingredients"], rng),
    }
    prompt["blurb"] = (
        f"Spark a {prompt['theme']} {prompt['format']} that obeys {prompt['constraint']} "
        f"and leans on {prompt['ingredient']}."
    )
    return prompt
