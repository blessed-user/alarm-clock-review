import os

LINE = """One star: my 6:30 alarm clock is the only thing in my life that's always on time, and I'm choosing to take that personally."""


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"line length out of range: {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
