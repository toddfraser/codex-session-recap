#!/usr/bin/env python3
"""Print a read-only snapshot of the current workspace for session recaps."""

from __future__ import annotations

import argparse
import os
import subprocess
from pathlib import Path


def run(cmd: list[str], cwd: Path) -> tuple[int, str]:
    try:
        completed = subprocess.run(
            cmd,
            cwd=str(cwd),
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=8,
            check=False,
        )
    except FileNotFoundError:
        return 127, f"{cmd[0]} not found"
    except subprocess.TimeoutExpired:
        return 124, "command timed out"
    return completed.returncode, completed.stdout.strip()


def print_section(title: str, body: str) -> None:
    print(f"\n## {title}")
    print(body if body else "(none)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cwd", default=os.getcwd(), help="Workspace directory to inspect")
    parser.add_argument("--max-lines", type=int, default=80, help="Maximum status lines to print")
    args = parser.parse_args()

    cwd = Path(args.cwd).expanduser().resolve()
    print(f"# Workspace Snapshot\ncwd: {cwd}")

    code, top = run(["git", "rev-parse", "--show-toplevel"], cwd)
    if code != 0:
        print_section("Git", "Not a git repository or git is unavailable.")
        return 0

    repo = Path(top)
    print(f"git_root: {repo}")

    _, branch = run(["git", "branch", "--show-current"], repo)
    if not branch:
        _, branch = run(["git", "rev-parse", "--short", "HEAD"], repo)
        branch = f"detached at {branch}" if branch else "unknown"
    print(f"branch: {branch}")

    upstream_code, upstream = run(
        ["git", "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}"], repo
    )
    if upstream_code == 0 and upstream:
        print(f"upstream: {upstream}")
        _, divergence = run(["git", "rev-list", "--left-right", "--count", f"HEAD...{upstream}"], repo)
        if divergence:
            ahead_behind = divergence.split()
            if len(ahead_behind) == 2:
                print(f"divergence: ahead {ahead_behind[0]}, behind {ahead_behind[1]}")
    else:
        print("upstream: (none)")

    _, status = run(["git", "status", "--short", "--branch"], repo)
    status_lines = status.splitlines()
    if len(status_lines) > args.max_lines:
        status = "\n".join(status_lines[: args.max_lines]) + f"\n... ({len(status_lines) - args.max_lines} more lines)"
    print_section("Status", status)

    _, stat = run(["git", "diff", "--stat"], repo)
    print_section("Diff Stat", stat)

    _, staged_stat = run(["git", "diff", "--cached", "--stat"], repo)
    print_section("Staged Diff Stat", staged_stat)

    _, commits = run(["git", "log", "--oneline", "--decorate", "-5"], repo)
    print_section("Recent Commits", commits)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
