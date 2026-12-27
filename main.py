"""The five-more-minutes bargain: wake up as a better person, allegedly."""
from pathlib import Path

line = "Five more minutes and I'll wake up as someone who exercises, meal-preps, and answers emails before coffee."
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
