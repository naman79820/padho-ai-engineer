"""The only three filesystem tools available to the Day 19 agents."""

import os
from dataclasses import dataclass
from pathlib import Path
from tempfile import NamedTemporaryFile

WORKSPACE = Path(__file__).resolve().parent / "workspace"
EXTENSIONS = {".cpp", ".cc", ".cxx", ".h", ".hpp"}
MAX_BYTES = 32_768


@dataclass(frozen=True)
class Source:
    path: Path
    original: bytes

    @property
    def lines(self):
        return self.original.decode("utf-8-sig").splitlines(keepends=True)

    def numbered(self):
        return "\n".join(f"{i} | {line.rstrip()}"
                         for i, line in enumerate(self.lines, 1))


def search_files(workspace: Path, query: str) -> dict[str, list[str]]:
    """Return candidate filenames and up to four matching lines per file."""
    candidates = {}
    for path in sorted(workspace.iterdir()):
        if (path.name.startswith(".") or path.suffix.lower() not in EXTENSIONS
                or path.is_symlink() or not path.is_file() or path.stat().st_size > MAX_BYTES):
            continue
        hits = []
        if query:
            for i, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
                if query.casefold() in line.casefold():
                    hits.append(f"{i} | {line[:160]}")
                    if len(hits) == 4:
                        break
        candidates[path.name] = hits
    return candidates


def read_file(workspace: Path, candidates: dict, filename: str) -> Source:
    """Only read a filename actually returned by search_files."""
    if filename not in candidates:
        raise ValueError("The selected file was not in the search results.")
    path = workspace / filename
    if path.is_symlink() or not path.is_file() or path.stat().st_size > MAX_BYTES:
        raise ValueError("The selected file changed after the search. Run again.")
    return Source(path, path.read_bytes())


def replace_line(source: Source, line_number: int, old_line: str, new_line: str,
                 *, dry_run: bool = False) -> str:
    """Bind the edit to the exact file snapshot the reader inspected."""
    lines = source.lines
    if type(line_number) is not int or not 1 <= line_number <= len(lines):
        raise ValueError("Line number outside the file.")
    if any(s.splitlines() != [s] for s in (old_line, new_line)):
        raise ValueError("Each argument must be one non-empty line without line breaks.")

    original = lines[line_number - 1]
    if not new_line.strip() or original.strip() != old_line.strip():
        raise ValueError("The old line must match and the replacement cannot be blank.")
    if original.strip() == new_line.strip():
        raise ValueError("The proposed edit would change nothing.")

    indent = original[:len(original) - len(original.lstrip())]
    ending = original[len(original.rstrip("\r\n")):]
    lines[line_number - 1] = indent + new_line.strip() + ending
    encoding = "utf-8-sig" if source.original.startswith(b"\xef\xbb\xbf") else "utf-8"
    updated = "".join(lines).encode(encoding)
    path = source.path

    if path.is_symlink() or path.read_bytes() != source.original:
        raise ValueError("File changed since read_file. Rerun to avoid losing your edits.")
    if dry_run:
        return "Preview only. No file changed."

    # Write alongside the original so a failed write cannot truncate the source.
    temp = NamedTemporaryFile(dir=path.parent, delete=False)
    pending = Path(temp.name)
    try:
        with temp:
            temp.write(updated)
        if path.is_symlink() or path.read_bytes() != source.original:
            raise ValueError("File changed while preparing the edit. Run again.")
        os.replace(pending, path)
    finally:
        pending.unlink(missing_ok=True)

    if path.read_bytes() != updated:
        raise OSError("The saved file differs from the proposed edit. Inspect it manually.")
    return f"Saved and verified {path.name}:{line_number} on disk."
