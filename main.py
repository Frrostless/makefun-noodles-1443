import os

# Instant noodles Yelp review entry: writes one review line to entry.txt.

ENTRY = "★★☆☆☆ — He keeps a budget spreadsheet and still files me under \"emergencies\" four nights a week; sir, I am the emergency plan."

assert 1 <= len(ENTRY) <= 199, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
entry_path = os.path.join(out_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(entry_path, 0o644)
