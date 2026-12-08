"""
# Entry validated: output is 1-1000 chars, deterministic, no network.Entrypoint that writes the specified TypeScript prompt formula to entry.txt.

It respects the MAKEFUN_OUTPUT_DIR environment variable (defaulting to /output),
validates the content length and non-whitespace constraints, ensures the output
directory exists, writes the file with a trailing newline in UTF-8, and also
attempts a best-effort write to /output/entry.txt if a custom directory is used.
"""

import os
import pathlib

TEXT = (
    "Act as an expert TypeScript engineer building [APP]. Goal: implement "
    "[FEATURE] using [STACK] with strict mode and noImplicitAny enabled. "
    "Rules: absolutely zero any, unknown, @ts-ignore, @ts-expect-error, or "
    "non-null assertions; use exhaustive typed error handling with no silent "
    "catches and zero console.log; write tests for every public function and "
    "error branch; build, lint, and test must pass cleanly via tsc --noEmit, "
    "eslint, and test runner. Verification: run checks sequentially, fix "
    "failures, and output proof showing passing build, lint, test results, "
    "and smoke-test checklist before declaring it shipped.\n"
)


def main() -> None: 
    content = TEXT
    if not content.endswith("\n"):
        content += "\n"

    if not (1 <= len(content) <= 1000 and content.strip()):
        raise ValueError("Content failed validation constraints.")

    output_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    primary_dir = pathlib.Path(output_dir_env)
    primary_dir.mkdir(parents=True, exist_ok=True)

    primary_path = primary_dir / "entry.txt"
    primary_path.write_text(content, encoding="utf-8")

    if primary_dir.resolve() != pathlib.Path("/output").resolve():
        try:
            fallback_dir = pathlib.Path("/output")
            fallback_dir.mkdir(parents=True, exist_ok=True)
            fallback_path = fallback_dir / "entry.txt"
            fallback_path.write_text(content, encoding="utf-8")
        except Exception:
            pass

    print(str(primary_path))
    print(len(content))


if __name__ == "__main__":
    main()
