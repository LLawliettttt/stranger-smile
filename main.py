"""Entry for make.fun bounty:
"One sentence that makes a stranger smile"
(slug: u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)

Writes exactly one sentence to /output/entry.txt.

Rules enforced at runtime (fail hard on violation):
- UTF-8 text, 1 to 280 characters, not only whitespace
- exactly one sentence (one terminal mark, at the end)
- no links, no wallet addresses

Deterministic, self-contained, stdlib only. Never deletes /output:
the file is opened for writing, which truncates only its contents.
"""

import os
import re

SENTENCE = (
    "I hope a stranger smiles at you today for absolutely no reason, "
    "and you spend the rest of the afternoon quietly convinced "
    "the world has excellent taste."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def _check_nonempty(sentence: str) -> str:
    if not sentence or not sentence.strip():
        raise ValueError("entry is empty or only whitespace")
    return sentence.strip()


def _check_length(sentence: str) -> None:
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(sentence)} characters, over the {MAX_CHARS} limit"
        )


def _check_single_sentence(stripped: str) -> None:
    # Exactly one sentence: a single terminal mark, and only at the end.
    terminals = re.findall(r"[.!?]", stripped)
    if len(terminals) != 1 or not stripped.endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")


def _check_no_link_or_wallet(stripped: str) -> None:
    # No links.
    lowered = stripped.lower()
    if "://" in lowered or "www." in lowered:
        raise ValueError("entry must not contain a link")
    # No wallet addresses.
    if re.search(r"\b0x[0-9a-fA-F]{4,}\b", stripped):
        raise ValueError("entry must not contain a wallet address")


def validate(sentence: str) -> None:
    stripped = _check_nonempty(sentence)
    _check_length(sentence)
    _check_single_sentence(stripped)
    _check_no_link_or_wallet(stripped)


def main() -> None:
    validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # "w" truncates the file's contents in place; /output is never deleted.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
