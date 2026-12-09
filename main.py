"""Write one DIY Madam Moiselle-inspired perfume recipe to entry.txt."""
import os
from pathlib import Path

ENTRY = (
    "Mix 30ml alcohol with 6 drops bergamot, 4 orange, "
    "3 mandarin, 2 orange blossom; add 3 Turkish rose, 2 jasmine, "
    "2 ylang-ylang, 1 mimosa; then 2 patchouli, 2 vanilla, 1 vetiver, "
    "1 tonka, 1 opoponax, 1 white musk. "
    "Macerate 4 weeks in a dark bottle, shake daily; patch-test first."
)


def main() -> None:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if raw:
        out_dir = Path(raw) if Path(raw).is_absolute() else Path.cwd() / raw
    else:
        out_dir = Path.cwd() / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
