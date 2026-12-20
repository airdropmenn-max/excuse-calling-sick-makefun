"""Write the one-line sick-day excuse to entry.txt (no trailing newline)."""
import os

TEXT = "I'm sick today: my body scheduled maintenance at 6:30, no ETA, and the status page just says 'sweating.'"

def main():
    assert 1 <= len(TEXT) <= 160
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
