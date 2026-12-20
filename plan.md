# Execution Plan: `entry-birthday`

> **Execution rule:** Follow this plan step by step with zero guesswork. Do **not** alter the fixed excuse text, do **not** touch forbidden files, and do **not** skip any verification check.

---

## 1. Goal, Judging Criteria, and Fixed Entry Line

### Goal
Build `main.py` at the root of `/home/mika/workspace/vivlos/misc/makefun/entry-birthday` for the make.fun bounty:

- **Competition slug:** `u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b`
- **Title:** *The Funniest One-Line Excuse for Forgetting a Birthday*
- **Runtime contract:** In a fresh run (`python3 -P -s /bot/main.py` on Python 3.13 in production; `MAKEFUN_OUTPUT_DIR=out MAKEFUN_VERBOSE=1 python3 -P -s main.py` locally), the program validates the fixed one-line excuse and writes it as UTF-8 bytes with **no trailing newline** to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when `MAKEFUN_OUTPUT_DIR` is set and non-empty).

### Gate Criteria (quoted verbatim from `RULES.txt`)

From `## How it is judged`:
> The house judge compares entries in pairs. The funniest, most human, most original excuse wins. Entries over 200 characters, more than one line, or empty fail the gate.

From `## The gate`:
> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 200 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

### Judge Brief (quoted verbatim from `RULES.txt`, `## The judge`)

> You are make.fun's comedy-writing judge. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open.
>
> Each entry is one line of text: an excuse for forgetting a birthday. You will be shown two excuses, Entry A and Entry B. Pick the funnier, more human and more original excuse.
>
> Weigh them on these, most important first:
> 1. The entry is a funny one-line excuse for forgetting a birthday, and anything off that subject loses to any on-subject excuse.
> 2. How funny the excuse is, with the strongest laugh winning.
> 3. How human the excuse sounds, like something a real person would naturally say.
> 4. How original the excuse is, favoring a fresh idea over a familiar or obvious one.
> 5. The overall strength of the excuse as a funny, human and original single line.
>
> Length for its own sake does not count.
>
> Two excuses are almost never equally funny, human and original. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more.

*Note on tie-breaking from `RULES.txt` (`## Ranking`):* After playoff head-to-head results, an exact tie goes to the smaller text (fewer bytes), then to the earlier receipt. Writing **no trailing newline** keeps the entry strictly at 89 bytes and satisfies the single-line rule.

### Fixed Entry Line (Immutable — Byte for Byte)

Use this exact string verbatim. **Never** rewrite, reword, punctuate, trim, pad, or extend it:

```text
I remembered your birthday at 11:58 last night and decided it was too late to be sincere.
```

- **Character count:** `89`
- **UTF-8 byte count (no trailing newline):** `89`
- **SHA-256 (of the 89 UTF-8 bytes):** `40ede2015189026e5bf4d4b9dec97411ec02c0ad2524cd62b05e03763cbaaadd`
- **Final byte:** `.` (`0x2e`), **not** `\n` (`0x0a`) or `\r` (`0x0d`)

---

## 2. Files Allowed and Forbidden

Repository root: `/home/mika/workspace/vivlos/misc/makefun/entry-birthday`

### Allowed Files (execution phase)
- `plan.md` — already present at repository root; commit it as-is in the first commit (only update if an error in the plan itself blocks execution).
- `main.py` — create and refine at repository root; commit it in the second commit.
- `out/entry.txt` (and temporary test subdirectories under `out/`) — runtime verification output only. `out/` is already in `.gitignore` and must **never** be staged or committed.

### Forbidden Files (must NOT create, edit, rename, or delete)
- `LICENSE`
- `README.md` (already contains the three live make.fun badges and run command)
- `.gitignore`
- `.makefun/owner.json`
- `../u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b-kit/RULES.txt` (and all other files in the kit directory)
- Anything outside `/home/mika/workspace/vivlos/misc/makefun/entry-birthday`
- Any extra files inside the repository (no helper modules, no test files, no `requirements.txt`, no `pyproject.toml`, no `.env`)

---

## 3. Exact `main.py` Specification & Ordered Execution Steps

### Exact `main.py` Shape

1. **Dependencies:** Python 3 standard library **only**:
   - `import hashlib`
   - `import os`
   - `from pathlib import Path`
   - Do **not** import any third-party packages or local modules (`python3 -P -s` excludes both the script directory and user site-packages).
2. **Module docstring:** Concise docstring explaining the bounty entry, default output path `/output/entry.txt`, `MAKEFUN_OUTPUT_DIR`, and `MAKEFUN_VERBOSE=1`.
3. **Module constants:**
   - `BIRTHDAY_LINE = "I remembered your birthday at 11:58 last night and decided it was too late to be sincere."` (single string literal, byte-for-byte exact)
   - `CHAR_LIMITS = (1, 200)`
   - `OUTPUT_FILENAME = "entry.txt"`
   - (Optional private constant for line breaks: `_LINE_BREAKS = ("\n", "\r", "\u0085", "\u2028", "\u2029")`)
4. **Function `build_entry(text: str | None = None) -> str`:**
   - Has a clear docstring.
   - Resolves candidate using `is None`: `candidate = BIRTHDAY_LINE if text is None else text` (do **not** use `text or BIRTHDAY_LINE`, because `build_entry("")` must fail validation rather than falling back to `BIRTHDAY_LINE`).
   - Validates all gate rules strictly, raising `SystemExit("<clear message>")` on any failure:
     1. **Type:** `isinstance(candidate, str)` must be `True`.
     2. **UTF-8 encodability:** `candidate.encode("utf-8")` must succeed (catch `UnicodeEncodeError` and raise `SystemExit` with a clear message).
     3. **Single line:** must contain no newline or line-break characters (`\n`, `\r`, `\u0085`, `\u2028`, `\u2029`).
     4. **Character count:** `min_chars, max_chars = CHAR_LIMITS`; `min_chars <= len(candidate) <= max_chars` must be `True` (`1 <= len(candidate) <= 200`).
     5. **Not whitespace-only:** `bool(candidate.strip())` must be `True`.
   - Returns `candidate` unmodified.
5. **Function `write_entry(out_dir: str | Path) -> Path`:**
   - Has a clear docstring.
   - Calls `entry = build_entry()` and encodes `payload = entry.encode("utf-8")`.
   - Converts `output_dir = Path(out_dir)` and creates it via `output_dir.mkdir(parents=True, exist_ok=True)`.
   - Writes `target = output_dir / OUTPUT_FILENAME` via `target.write_bytes(payload)` so the exact UTF-8 bytes are written with **no trailing newline** and no text-mode line-ending conversion.
   - Returns `target`.
6. **Function `main() -> None`:**
   - Has a clear docstring.
   - Reads output directory: `out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"` (defaults to `"/output"` when unset or empty).
   - Calls `target = write_entry(out_dir)`.
   - When `os.environ.get("MAKEFUN_VERBOSE") == "1"`, reads the written bytes from `target`, decodes as UTF-8, computes SHA-256 via `hashlib.sha256(payload).hexdigest()`, and prints the character count, byte count, and SHA-256 digest (e.g., `chars: 89`, `bytes: 89`, `sha256: 40ede2015189026e5bf4d4b9dec97411ec02c0ad2524cd62b05e03763cbaaadd`). When `MAKEFUN_VERBOSE` is not `"1"`, prints nothing.
7. **Entrypoint guard:**
   ```python
   if __name__ == "__main__":
       main()
   ```

### Reference Structure for `main.py`

```python
"""Entry program for make.fun's 'The Funniest One-Line Excuse for Forgetting a Birthday' bounty.

Writes a single validated UTF-8 line with no trailing newline to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Set MAKEFUN_VERBOSE=1
to print character count, byte count, and SHA-256 after writing.
"""

import hashlib
import os
from pathlib import Path

BIRTHDAY_LINE = "I remembered your birthday at 11:58 last night and decided it was too late to be sincere."
CHAR_LIMITS = (1, 200)
OUTPUT_FILENAME = "entry.txt"
_LINE_BREAKS = ("\n", "\r", "\u0085", "\u2028", "\u2029")


def build_entry(text: str | None = None) -> str:
    """Validate and return the one-line birthday excuse.

    Raises SystemExit with a clear message if text is not a valid single-line
    UTF-8 string of 1 to 200 characters containing non-whitespace content.
    """
    candidate = BIRTHDAY_LINE if text is None else text

    if not isinstance(candidate, str):
        raise SystemExit(
            f"Invalid entry: expected str, got {type(candidate).__name__}."
        )

    try:
        candidate.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"Invalid entry: text is not valid UTF-8 ({exc}).") from exc

    if any(ch in candidate for ch in _LINE_BREAKS):
        raise SystemExit(
            "Invalid entry: text must be a single line with no newline characters."
        )

    min_chars, max_chars = CHAR_LIMITS
    char_count = len(candidate)
    if not (min_chars <= char_count <= max_chars):
        raise SystemExit(
            f"Invalid entry: length {char_count} is outside allowed range {min_chars}..{max_chars}."
        )

    if not candidate.strip():
        raise SystemExit("Invalid entry: text must not be whitespace-only.")

    return candidate


def write_entry(out_dir: str | Path) -> Path:
    """Create out_dir if needed and write entry.txt as UTF-8 bytes without a trailing newline."""
    entry = build_entry()
    payload = entry.encode("utf-8")
    output_path = Path(out_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    target = output_path / OUTPUT_FILENAME
    target.write_bytes(payload)
    return target


def main() -> None:
    """Write the bounty entry to MAKEFUN_OUTPUT_DIR (default /output)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = write_entry(out_dir)

    if os.environ.get("MAKEFUN_VERBOSE") == "1":
        payload = target.read_bytes()
        text = payload.decode("utf-8")
        digest = hashlib.sha256(payload).hexdigest()
        print(f"chars: {len(text)}")
        print(f"bytes: {len(payload)}")
        print(f"sha256: {digest}")


if __name__ == "__main__":
    main()
```

### Ordered Execution Steps

1. **Inspect repository state (read-only).**
   - Confirm working directory is `/home/mika/workspace/vivlos/misc/makefun/entry-birthday`.
   - Run `git status` and verify only `plan.md` is untracked and all existing files (`LICENSE`, `README.md`, `.gitignore`, `.makefun/owner.json`) are clean.
2. **Commit 1 (`plan`).**
   - Stage only `plan.md` and commit:
     ```sh
     git add plan.md
     git commit -m "docs: add implementation plan for birthday excuse entry"
     ```
3. **Create initial `main.py` and run first smoke check.**
   - Write `main.py` at the repository root with the stdlib imports (`hashlib`, `os`, `pathlib`), constants (`BIRTHDAY_LINE`, `CHAR_LIMITS`, `OUTPUT_FILENAME`), `build_entry(text=None)`, `write_entry(out_dir)`, `main()`, docstrings, and `if __name__ == "__main__": main()`.
   - Run:
     ```sh
     MAKEFUN_OUTPUT_DIR=out MAKEFUN_VERBOSE=1 python3 -P -s main.py
     ```
4. **Review and harden `main.py` (second revision of `main.py`).**
   - Audit `main.py` against every edge case in the gate and spec:
     - `text is None` check (not falsy `or`).
     - Non-`str` rejection, `UnicodeEncodeError` rejection (e.g., lone surrogate `"\ud800"`), all line-break characters (`\n`, `\r`, `\u0085`, `\u2028`, `\u2029`), bounds `(1, 200)`, and whitespace-only rejection.
     - Empty `MAKEFUN_OUTPUT_DIR=""` fallback to `"/output"`.
     - Verbose output prints exact `chars`, `bytes`, and `sha256` from the written file; non-verbose prints nothing.
     - Clean docstrings on module and every function.
   - Apply any refinements to `main.py` in a second edit so `main.py` is both hardened and naturally satisfies the kit's `thinking_revised` (`min_file_writes >= 2`) rule.
5. **Run the full verification suite (Section 4).**
   - Every command and assertion in Section 4 must pass with zero failures.
6. **Commit 2 (`feat`).**
   - Verify `git status --short` shows only `main.py` (never `out/` and never any forbidden file).
   - Stage only `main.py` and commit:
     ```sh
     git add main.py
     git commit -m "feat: implement birthday excuse entry program"
     ```
7. **Post-commit audit.**
   - Verify `git status --short` is empty.
   - Verify `git diff --name-only d161b78..HEAD` lists **only** `main.py` and `plan.md`.
   - Verify `git log --oneline -n 3` shows the base commit, the `plan` commit, and the `feat` commit in order.

---

## 4. Definition of Done & Verification Commands

All checks below must pass before finishing.

### 4.1 Primary Run & Verbose Output

```sh
MAKEFUN_OUTPUT_DIR=out MAKEFUN_VERBOSE=1 python3 -P -s main.py
```

**Must pass:**
- Exit code `0`.
- Writes `out/entry.txt`.
- Prints:
  - `chars: 89`
  - `bytes: 89`
  - `sha256: 40ede2015189026e5bf4d4b9dec97411ec02c0ad2524cd62b05e03763cbaaadd`

### 4.2 Exact File, Length, SHA-256, and No Trailing Newline Check

```sh
sha256sum out/entry.txt && wc -c out/entry.txt && wc -l out/entry.txt
```

**Must pass:**
- `sha256sum out/entry.txt` outputs:
  `40ede2015189026e5bf4d4b9dec97411ec02c0ad2524cd62b05e03763cbaaadd  out/entry.txt`
- `wc -c out/entry.txt` outputs `89 out/entry.txt`.
- `wc -l out/entry.txt` outputs `0 out/entry.txt` (zero newline bytes).

```sh
python3 -P -s -c '
import hashlib
from pathlib import Path

p = Path("out/entry.txt")
raw = p.read_bytes()
text = raw.decode("utf-8")
expected = "I remembered your birthday at 11:58 last night and decided it was too late to be sincere."
expected_sha = "40ede2015189026e5bf4d4b9dec97411ec02c0ad2524cd62b05e03763cbaaadd"

assert text == expected, f"text mismatch: {text!r}"
assert len(text) == 89, f"expected 89 chars, got {len(text)}"
assert len(raw) == 89, f"expected 89 bytes, got {len(raw)}"
assert raw.endswith(b"."), f"expected file to end with period, got {raw[-4:]!r}"
assert b"\n" not in raw and b"\r" not in raw, "newline byte found in output"
digest = hashlib.sha256(raw).hexdigest()
assert digest == expected_sha, f"expected {expected_sha}, got {digest}"
print("PASS: out/entry.txt exact match (89 chars, 89 bytes, ends with period, sha256 verified)")
'
```

### 4.3 Gate Validation Unit Checks (`build_entry`)

```sh
python3 -P -s -c '
import sys
sys.path.insert(0, ".")
import main

# Positive checks
assert main.build_entry() == main.BIRTHDAY_LINE
assert len(main.build_entry()) == 89
assert main.build_entry("x") == "x"
assert main.build_entry("x" * 200) == "x" * 200

# Negative checks: each MUST raise SystemExit with a non-empty message
invalid_cases = [
    ("empty string", ""),
    ("whitespace only", "   \t  "),
    ("201-char string", "a" * 201),
    ("embedded LF newline", "first line\nsecond line"),
    ("trailing LF newline", "almost valid.\n"),
    ("CR newline", "first\rsecond"),
    ("unicode line separator", "first\u2028second"),
    ("non-str int", 42),
    ("invalid UTF-8 surrogate", "\ud800"),
]

for label, bad_value in invalid_cases:
    try:
        main.build_entry(bad_value)
    except SystemExit as exc:
        assert str(exc), f"{label}: SystemExit had empty message"
    else:
        raise AssertionError(f"{label}: expected SystemExit, but build_entry succeeded")

print(f"PASS: all {len(invalid_cases)} negative gate checks raised SystemExit")
'
```

### 4.4 Fresh-Run & Silent-Default Check

```sh
rm -rf out/fresh-check && \
output=$(MAKEFUN_OUTPUT_DIR=out/fresh-check python3 -P -s main.py) && \
test -z "$output" && \
test "$(sha256sum out/fresh-check/entry.txt | awk "{print \$1}")" = "40ede2015189026e5bf4d4b9dec97411ec02c0ad2524cd62b05e03763cbaaadd" && \
rm -rf out/fresh-check && \
echo "PASS: fresh run creates dir, stays silent without MAKEFUN_VERBOSE=1, and matches sha256"
```

### 4.5 Git & Forbidden-Files Integrity Check

```sh
git status --short
git diff --name-only d161b78..HEAD
git log --oneline -n 3
```

**Must pass:**
- `git status --short` produces empty output.
- `git diff --name-only d161b78..HEAD` lists **only**:
  - `main.py`
  - `plan.md`
- `git log --oneline -n 3` shows:
  1. `feat: ...` (`main.py`)
  2. `docs: ...` (`plan.md`)
  3. `d161b78 chore: license, owner wallet and readme badges`

---

## 5. Risks and Fallbacks

| Risk | Mitigation / Fallback |
| --- | --- |
| **Fixed line accidentally altered** (typo, smart quote, missing period, trailing space or newline) | `BIRTHDAY_LINE` must stay byte-for-byte identical (`89` chars, `89` bytes, SHA-256 `40ede2015189026e5bf4d4b9dec97411ec02c0ad2524cd62b05e03763cbaaadd`). **If any check fails, fix `main.py` — never change the text.** |
| **Failed gate check** (e.g., empty string, whitespace-only, 201 chars, `\n`/`\r`/Unicode line breaks, non-`str`, invalid UTF-8 surrogate) | **Always fix a failed gate check by validating more strictly in `build_entry()`.** In particular, check `text is None` (never `text or BIRTHDAY_LINE`), validate `isinstance(..., str)`, explicitly call `.encode("utf-8")`, reject all newline characters, check `CHAR_LIMITS`, and check `.strip()`. |
| **Trailing newline written to `entry.txt`** (breaks exact 89-byte hash and risks single-line gate failure) | Never write via `print(..., file=f)` or text mode with `\n`. Always write raw bytes via `target.write_bytes(entry.encode("utf-8"))` and assert `raw.endswith(b".")`. |
| **Grader isolation failure under `python3 -P -s`** | Import only `hashlib`, `os`, and `pathlib` from the Python 3 standard library. Never import sibling files or third-party packages. |
| **Wrong default output directory** | Default `MAKEFUN_OUTPUT_DIR` to `"/output"` (`os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"`). Never default to `"out"`. |
| **Touching forbidden files or committing `out/`** | Never edit `LICENSE`, `README.md`, `.gitignore`, `.makefun/owner.json`, `RULES.txt`, or anything outside the repo. Always stage files explicitly by name (`git add plan.md`, then `git add main.py`); never run `git add -A` or `git add .`. If a forbidden file is accidentally modified before committing, restore it immediately with `git checkout -- <file>`. |
| **Transcript gate (`thinking_revised` / `thinking_turns`)** | Per `RULES.txt`, the transcript gate checks `min_file_writes 2` and `min_assistant_turns 5`. Building `main.py`, smoke-testing it, and then hardening/refining `main.py` in a second turn before final verification satisfies this cleanly. |
