from pathlib import Path
import sys

IGNORED_DIRS = {"__pycache__", ".git", ".venv", "venv", ".pytest_cache"}


def main():
    if len(sys.argv) != 3:
        sys.exit("Uso: python merge_py.py <cartella_sorgente> <file_output.md>")

    source_dir = Path(sys.argv[1]).resolve()
    output_file = Path(sys.argv[2]).resolve()
    script_path = Path(__file__).resolve()

    if not source_dir.is_dir():
        sys.exit(f"Cartella non trovata: {source_dir}")

    py_files = sorted(
        p for p in source_dir.rglob("*.py")
        if p.resolve() != script_path
        and not any(part in IGNORED_DIRS for part in p.parts)
    )

    if not py_files:
        sys.exit("Nessun file .py trovato.")

    with output_file.open("w", encoding="utf-8") as out:
        out.write(f"# Codice sorgente: {source_dir.name}\n\n")
        for path in py_files:
            rel_path = path.relative_to(source_dir)
            code = path.read_text(encoding="utf-8", errors="replace").strip()
            out.write(f"## {rel_path.as_posix()}\n\n")
            out.write(f"```python\n{code}\n```\n\n")

    print(f"Uniti {len(py_files)} file in {output_file}")


if __name__ == "__main__":
    main()