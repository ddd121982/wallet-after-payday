import os

# Your Wallet the Day After Payday: One Honest Line: one line in the
# wallet's own voice, the day after payday, naming the exact purchases,
# bill and promise that emptied it: a $68 "emergency" gaming headset,
# the electric bill, and a solemn promise to start saving Monday. The
# line turns on the calendar: payday Friday, emptied by Saturday, and
# the saving promise is already overdue because Monday hasn't arrived.
LINE = "Friday I was fat with payday. By Saturday he'd spent me on a $68 'emergency' headset, the electric bill, and a solemn promise to start saving Monday — and Monday hasn't even come yet."

def main():
    # The gate requires 1 to 200 characters, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "line must be a single line"
    out_path = "/output/entry.txt"
    # For local testing, fall back to ./output/entry.txt if /output is not writable
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)

if __name__ == "__main__":
    main()
