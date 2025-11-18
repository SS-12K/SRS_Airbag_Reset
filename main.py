"""Entry point for the AI-powered BMW coding assistant prototype."""

import sys

from ui.cli import run_cli


if __name__ == "__main__":
    raise SystemExit(run_cli(sys.argv[1:]))

