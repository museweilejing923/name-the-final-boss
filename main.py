"""Mother Static: a final boss name in two words."""
import os, sys
ENTRY = "Mother Static"
BOSS_NAME = "Mother Static"
FINAL_WORD = "Static"
MAX_LEN = 60
MIN_WORDS, MAX_WORDS = 1, 3
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    """Stop with a clear reason on stderr and a failing exit code."""
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(name):
    """Check the name's form: length, word count, spacing, and encoding."""
    if name.strip() == "": reject("boss name is blank")
    if name != name.strip(): reject("boss name carries edge whitespace")
    if len(name) > MAX_LEN: reject(f"boss name runs past {MAX_LEN} characters")
    if not MIN_WORDS <= len(name.split()) <= MAX_WORDS: reject(f"boss name must be {MIN_WORDS} to {MAX_WORDS} words")
    if "  " in name: reject("boss name carries a double space")
    if "." in name: reject("boss name must carry no full stop")
    if any(ord(ch) < 32 for ch in name): reject("boss name carries a control character")
    try: name.encode("utf-8")
    except UnicodeEncodeError: reject("boss name is not encodable as UTF-8")
def validate_name(name):
    """Check the name itself: the full boss name and its final word."""
    if BOSS_NAME not in name: reject(f"boss name must keep {BOSS_NAME}")
    if not name.endswith(FINAL_WORD): reject(f"boss name must land on {FINAL_WORD}")
def check_entry(name):
    """Run every check in order; the first failure rejects the entry."""
    validate_shape(name); validate_name(name)
def emit(path):
    """Write the expected entry bytes to the output path."""
    with open(path, "wb") as fh: fh.write(EXPECTED)
def confirm(path):
    """Read the output back and reject it if the bytes differ."""
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    """Validate the entry, write it out, and confirm the written bytes."""
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path); confirm(path)
if __name__ == "__main__":
    main()
