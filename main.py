import os

# Instant noodles Yelp review entry: writes one review line to entry.txt.

ENTRY = "★★★☆☆ — She names every packet after the deadline it replaced; I'm \"Thesis Chapter Two,\" and still the most finished thing here."

assert 1 <= len(ENTRY) <= 199, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
entry_path = os.path.join(out_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(entry_path, 0o644)
