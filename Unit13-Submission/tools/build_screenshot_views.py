from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKET = ROOT / "evidence-packet"
RAW = PACKET / "raw-evidence"
OUTPUT = PACKET / "screenshots"


def write_text(path: Path, text: str) -> None:
    with path.open("w", encoding="utf-8", newline="\n") as stream:
        stream.write(text)


def write_view(name: str, title: str, source: str, content: str, language: str) -> None:
    page = (
        f"# {title}\n\n"
        f"Rendered directly from `{source}`. This page is a local evidence view, not a cloud "
        "console or external scan result.\n\n"
        f"```{language}\n{content.rstrip()}\n```\n"
    )
    write_text(OUTPUT / name, page)


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    write_view(
        "five-correlated-audit-events.md",
        "Five correlated audit events (simulated)",
        "raw-evidence/audit-0300.jsonl",
        (RAW / "audit-0300.jsonl").read_text(encoding="utf-8"),
        "jsonl",
    )
    write_view(
        "detection-tests.md",
        "Local detection test result",
        "raw-evidence/detection-test.txt",
        (RAW / "detection-test.txt").read_text(encoding="utf-8"),
        "text",
    )
    write_view(
        "integrity-verification.md",
        "Local integrity verification",
        "raw-evidence/integrity-test.txt",
        (RAW / "integrity-test.txt").read_text(encoding="utf-8"),
        "text",
    )
    write_view(
        "hosted-github-verification.md",
        "Hosted GitHub verification",
        "raw-evidence/github-hosted-verification.txt",
        (RAW / "github-hosted-verification.txt").read_text(encoding="utf-8"),
        "text",
    )

    submission = ROOT / "Unit13-Submission"
    entries = sorted(
        path.relative_to(submission).as_posix()
        for path in submission.rglob("*")
        if path.is_file()
        and "__pycache__" not in path.parts
        and path.name != "submission-contents.md"
    )
    contents = "\n".join(f"- `{entry}`" for entry in entries)
    write_text(
        OUTPUT / "submission-contents.md",
        "# Submission folder inventory\n\n"
        "Generated from the current `Unit13-Submission/` directory. This file inventory excludes "
        "itself; it is not a screenshot of a desktop file manager.\n\n"
        f"{contents}\n",
    )


if __name__ == "__main__":
    main()
