import random
from typing import Dict, List

TONE = ["pragmatic", "experimental", "playful", "stealthy"]
GENRES = ["tooling", "trading", "bot", "learning", "automation"]


def idea_bundle(seed: int = None) -> Dict[str, List[str]]:
    """Return a small bundle of queue fictions to explore."""
    rng = random.Random(seed)
    motifs = rng.sample(TONE, 2)
    genres = rng.sample(GENRES, 3)
    return {
        "motifs": motifs,
        "genres": genres,
        "hooks": [
            f"Blend {motif} queue signals with {genre} dashboards" for motif, genre in zip(motifs, genres)
        ],
    }
