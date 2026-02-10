# Generate a tiny character-level translation dataset:
# Roman Urdu numbers => English numbers
# Writes: data/basic/train.bin, val.bin, meta.pkl (char-level vocab)

import os, pickle, random
from pathlib import Path
import numpy as np

random.seed(42)

# Simple Roman Urdu mapping (enough for a first experiment)
RU_TO_EN = {
    "zero":"zero",
    "aik":"one",
    "do":"two",
    "teen":"three",
    "chaar":"four",
    "paanch":"five",
    "cheh":"six",
    "saat":"seven",
    "aath":"eight",
    "nau":"nine",
    "das":"ten",
    "gyarah":"eleven",
    "baarah":"twelve",
    "terah":"thirteen",
    "chaudah":"fourteen",
    "pandrah":"fifteen",
    "solah":"sixteen",
    "satrah":"seventeen",
    "atharah":"eighteen",
    "unnis":"nineteen",
    "bees":"twenty",
}

# Expand with a few common variants (optional but helpful)
VARIANTS = {
    "chaar": ["chaar", "char"],
    "paanch": ["paanch", "panch"],
    "baarah": ["baarah", "barah"],
    "chaudah": ["chaudah", "chauda"],
    "atharah": ["atharah", "athra"],
}
def sample_ru_word(base: str) -> str:
    if base in VARIANTS:
        return random.choice(VARIANTS[base])
    return base

def make_line() -> str:
    ru = random.choice(list(RU_TO_EN.keys()))
    en = RU_TO_EN[ru]
    ru_variant = sample_ru_word(ru)
    # Use a consistent delimiter so the model can learn structure
    return f"{ru_variant} {en}\n"

def build_text(n_lines: int) -> str:
    return "".join(make_line() for _ in range(n_lines))

def main():
    out_dir = Path("data/basic")
    out_dir.mkdir(parents=True, exist_ok=True)

    # Create a moderately-sized toy corpus
    # (Big enough to learn, small enough to run fast)
    n_train_lines = 6000
    n_val_lines = 800

    train_text = build_text(n_train_lines)
    val_text = build_text(n_val_lines)

    full_text = train_text + val_text

    # Build character vocab
    chars = sorted(list(set(full_text)))
    vocab_size = len(chars)
    stoi = {ch:i for i,ch in enumerate(chars)}
    itos = {i:ch for i,ch in enumerate(chars)}

    def encode(s: str):
        return [stoi[c] for c in s]

    train_ids = np.array(encode(train_text), dtype=np.uint16)
    val_ids   = np.array(encode(val_text), dtype=np.uint16)

    # Save binaries
    (out_dir / "train.bin").write_bytes(train_ids.tobytes())
    (out_dir / "val.bin").write_bytes(val_ids.tobytes())

    meta = {
        "vocab_size": vocab_size,
        "itos": itos,
        "stoi": stoi,
    }
    with open(out_dir / "meta.pkl", "wb") as f:
        pickle.dump(meta, f)

    print(f"Saved dataset to {out_dir}")
    print(f"vocab size: {vocab_size}")
    print(f"train chars: {len(train_text):,} -> tokens: {train_ids.size:,}")
    print(f"val chars:   {len(val_text):,} -> tokens: {val_ids.size:,}")

if __name__ == "__main__":
    main()
