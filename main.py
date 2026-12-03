"""One Pan, One Perfect Omelette — a complete omelette recipe in one text."""

import os

ENTRY = """The One-Pan Golden Omelette (serves 1)
3 eggs, 1 tbsp butter, 2 tbsp milk, pinch of salt, 30g cheese, 2 tbsp chopped chives.
1. Whisk eggs, milk and salt for 20 seconds until just combined.
2. Melt butter in a pan on medium heat until foaming, about 1 minute.
3. Pour in the eggs; stir gently with a spatula for 30 seconds until half-set.
4. Add cheese and chives, fold in half, cook 1 more minute.
5. Slide onto a warm plate and rest 30 seconds.
Variations: (a) mushroom & Swiss, saute the mushrooms first; (b) smoked salmon & cream cheese, skip the chives.
Tips: 1) Do not over-whisk, streaks of white keep it fluffy. 2) Pull the pan off the heat early, it keeps cooking. 3) Cold fillings go in last or they cool the eggs."""
LIMIT = 1000


def run():
    text = ENTRY.strip()
    assert text and len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    assert "Variations" in text and "Tips" in text, "entry must carry variations and tips"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    run()
