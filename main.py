"""
# Entry validated: output is 1-1000 chars, deterministic, no network.
Entrypoint that writes the exact one-shot TypeScript prompt formula to entry.txt
in the designated output directory.
"""

import os
import pathlib
import sys

TEXT = '''You are a senior TypeScript engineer. Build [APP] using [STACK] with [FEATURES]. Non-negotiable constraints: enable strict mode and noImplicitAny; do not use any, unknown casts, @ts-ignore, @ts-expect-error, or non-null assertions (!); implement exhaustive typed error handling for all failure modes; write comprehensive unit tests covering every public function and every error branch; ensure the final build passes the validation gate of clean tsc --noEmit, eslint, and passing test suite. Verification loop: first, write the types and implementation; second, write the test suite; third, run the full validation gate; finally, output the complete codebase along with the exact terminal output proof showing zero type errors, zero linter warnings, and 100 percent passing tests before declaring the task shipped.'''


def main() -> None:
    # Ensure exact one trailing newline
    content = TEXT.rstrip("\r\n") + "\n"

    # Validate per requirements
    if not (1 <= len(content) <= 1000 and content.strip()):
        raise ValueError("Content validation failed")

    output_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = pathlib.Path(output_dir_env) / "entry.txt"

    # Create directory if needed
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Write primary output
    output_path.write_text(content, encoding="utf-8")

    # Best-effort write to /output/entry.txt if different
    if output_dir_env != "/output":
        try:
            alt_path = pathlib.Path("/output/entry.txt")
            alt_path.parent.mkdir(parents=True, exist_ok=True)
            alt_path.write_text(content, encoding="utf-8")
        except Exception:
            pass

    print(f"{output_path}")
    print(f"{len(content)}")


if __name__ == "__main__":
    main()
