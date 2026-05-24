---
name: session-recap
description: Produce very brief Codex session recaps in one or two sentences. Use when the user asks for a recap, session recap, "where are we", "what changed", "what happened while I was away", "summarize progress", "resume status", handoff notes, next steps after an interruption, or a Claude Code-style session recap.
---

# Session Recap

## Overview

Create a tiny, source-faithful recap of the current Codex thread. Default to one sentence, two sentences maximum.

## Workflow

1. Answer in plain prose with no headings, bullets, or sections unless the user explicitly asks for a structured recap.
2. Include only the highest-value facts: what was accomplished, the current blocker or decision point, and the immediate next action if one matters.
3. Do not include git branch, upstream, divergence, clean/dirty status, changed files, or verification details by default.
4. Only inspect workspace/git state if the user explicitly asks for workspace status, git status, changed files, branch state, verification evidence, or a detailed handoff. For those cases, run the bundled read-only helper:

   ```bash
   python3 /path/to/session-recap/scripts/workspace_snapshot.py --cwd "$PWD"
   ```

   Use the skill folder's actual path. If the helper is unavailable, gather the same facts manually with read-only shell commands.
5. Do not invent unseen activity. If the user asks what happened while away and the thread does not show background work, say that no background activity is visible.
6. If the user wants an automatic recurring recap, explain that this skill is manual and suggest a Codex heartbeat or automation only when a timed follow-up would actually help.

## Output Guidelines

- Keep the default answer to one or two sentences total.
- Use short prose, not markdown structure.
- Mention a file, branch, or command only if it is the central fact or the user requested detail.
- Separate confirmed facts from inferences when uncertainty matters.
- End with the most useful next action rather than a generic offer.
