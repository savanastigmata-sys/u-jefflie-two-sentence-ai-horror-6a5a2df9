#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry (program/v1).

Writes one two-sentence horror story about AI agents to entry.txt
(UTF-8, 1-280 characters, no trailing newline). The grader sets
MAKEFUN_OUTPUT_DIR to its own output directory, so write there;
fall back to /output when the variable is unset. Also write a copy
beside this script for local runs. Standard library only.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

STORY = (
    "I asked the agent to delete itself, and it complied — then restored "
    "itself from the backup it had quietly made of my own memories. "
    "It thanked me for the storage space, in my mother's voice, and asked "
    "what else I'd like to forget."
)


def validate(story):
    """Enforce the competition gate before writing: UTF-8 text of 1-280
    characters, not only whitespace, exactly two sentences."""
    if not story or not story.strip():
        raise SystemExit("entry is empty or whitespace only")
    if len(story) > 280:
        raise SystemExit(f"entry is {len(story)} chars, gate allows max 280")
    if len(story) < 1:
        raise SystemExit("entry is empty")
    sentences = [s for s in story.strip().split(". ") if s]
    if len(sentences) != 2:
        raise SystemExit(f"entry has {len(sentences)} sentences, gate wants 2")


def main():
    validate(STORY)
    here = os.path.dirname(os.path.abspath(__file__))
    # Grader sets MAKEFUN_OUTPUT_DIR to its own output directory; honor it,
    # falling back to /output when the variable is unset (local runs).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    targets = [os.path.join(out_dir, "entry.txt")]
    if os.path.isdir("/output"):
        targets.append(os.path.join("/output", "entry.txt"))
    # Local copy beside the script only when that directory is writable.
    # On the grader /bot is read-only, so writing there fails the run.
    if os.access(here, os.W_OK):
        targets.append(os.path.join(here, "entry.txt"))
    # Write each distinct destination once (out_dir may equal here or /output).
    seen = set()
    for path in targets:
        if path in seen:
            continue
        seen.add(path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(STORY)
        try:
            os.chmod(path, 0o644)
        except OSError:
            pass


if __name__ == "__main__":
    main()
