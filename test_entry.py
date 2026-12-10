#!/usr/bin/env python3
"""Gate tests for the BTC Tomorrow entry: 1 sentence, exact close, named catalyst, <=160 chars."""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main as entry


def test_gate():
    text = entry.TEXT.strip()
    assert 1 <= len(text) <= 160, len(text)
    assert text.count(".") >= 1 and "\n" not in text
    assert "$48,000" in text, "exact close level missing"
    assert "core CPI" in text and "Dec 10" in text, "dated catalyst missing"
    assert "tomorrow" in text.lower(), "tomorrow close missing"
    # conviction: no conditional hedge / opposing clause after the call
    lowered = text.lower()
    for bad in [" if ", "unless", "invalidation", "above $51,000"]:
        assert bad not in lowered, f"hedge phrase present: {bad!r}"
    # incumbent must not be copied
    assert "$53,200" not in text


def test_clean_run():
    target = "/output/entry.txt"
    if os.path.exists(target):
        os.remove(target)
    repo = os.path.dirname(os.path.abspath(__file__))
    result = subprocess.run([sys.executable, os.path.join(repo, "main.py")],
                            capture_output=True, text=True, timeout=30)
    assert result.returncode == 0, result.stderr
    with open(target, encoding="utf-8") as fh:
        out = fh.read()
    assert out.strip() == entry.TEXT.strip()
    assert 1 <= len(out.strip()) <= 160


if __name__ == "__main__":
    test_gate()
    test_clean_run()
    print("PASS gate+clean-run chars=", len(entry.TEXT.strip()))
    print(entry.TEXT.strip())
