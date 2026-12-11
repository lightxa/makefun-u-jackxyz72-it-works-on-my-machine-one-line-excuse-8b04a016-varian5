"""Assemble one excuse line from small, checkable fragments.

The entry is built rather than stored whole, so every clause can be
inspected on its own and the finished sentence can be validated
before anything reaches the output file.
"""

from dataclasses import dataclass
from pathlib import Path


OUTPUT_PATH = Path("/output/entry.txt")
MAXIMUM_LENGTH = 200
EXPECTED_FRAGMENT_COUNT = 5

OPENING_CLAUSE = "because my machine runs on a secret .env"
CACHE_CLAUSE = "a cache from March"
FOLDER_CLAUSE = "and a folder named final_v2 holding the real code"
CLOSING_CLAUSE = "which has never once been introduced to git"

CLAUSE_SEPARATOR = ", "
FINAL_MARK = "."


def ordered_clauses() -> tuple[str, ...]:
    """Return the clauses in the only order that tells the story."""
    opening = OPENING_CLAUSE.strip()
    cache = CACHE_CLAUSE.strip()
    folder = FOLDER_CLAUSE.strip()
    closing = CLOSING_CLAUSE.strip()
    return (opening, cache, folder, closing)


def join_clauses(clauses: tuple[str, ...]) -> str:
    """Join clauses with commas and close the sentence once."""
    body = CLAUSE_SEPARATOR.join(clause for clause in clauses if clause)
    if body.endswith(FINAL_MARK):
        return body
    return body + FINAL_MARK


@dataclass(frozen=True)
class EntryLine:
    """One immutable entry line plus the rules it must obey."""

    clauses: tuple[str, ...]
    maximum_length: int = MAXIMUM_LENGTH

    def render(self) -> str:
        """Render the clauses into the single finished sentence."""
        rendered = join_clauses(self.clauses)
        return " ".join(rendered.split())

    def validate(self) -> str:
        """Return the rendered line, raising ValueError if it breaks a rule."""
        rendered = self.render()
        problems = collect_problems(rendered, self.maximum_length)
        if problems:
            joined = "; ".join(problems)
            raise ValueError(f"entry line is not acceptable: {joined}")
        return rendered

    def clause_count(self) -> int:
        """Expose how many clauses were supplied, for sanity checks."""
        return len(self.clauses)


def collect_problems(line: str, maximum_length: int) -> list[str]:
    """List every rule the line breaks, in a stable order."""
    problems: list[str] = []
    if not line:
        problems.append("line is empty")
    if len(line) > maximum_length:
        problems.append(f"line has {len(line)} characters, limit is {maximum_length}")
    if "\n" in line or "\r" in line:
        problems.append("line contains a line break")
    if line != line.strip():
        problems.append("line has surrounding whitespace")
    if "  " in line:
        problems.append("line contains a double space")
    if line and not line.endswith(FINAL_MARK):
        problems.append("line does not end with a full stop")
    return problems



def build_entry() -> EntryLine:
    """Construct the entry from the ordered clause fragments."""
    clauses = ordered_clauses()
    if len(clauses) + 1 != EXPECTED_FRAGMENT_COUNT:
        raise ValueError("unexpected number of clause fragments")
    for clause in clauses:
        if not clause:
            raise ValueError("a clause fragment is empty")
        if clause.endswith(FINAL_MARK):
            raise ValueError("clause fragments must not carry the final mark")
    return EntryLine(clauses=clauses)


def write_entry(line: str, destination: Path = OUTPUT_PATH) -> Path:
    """Write exactly one line, creating the output folder if needed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    return destination


def describe(line: str) -> str:
    """Summarise the finished line for the console, never for the file."""
    words = len(line.split())
    characters = len(line)
    return f"wrote one line with {words} words and {characters} characters"



def main() -> int:
    """Build, validate, and persist the single entry line."""
    entry = build_entry()
    line = entry.validate()
    destination = write_entry(line)
    print(describe(line))
    print(f"destination: {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
