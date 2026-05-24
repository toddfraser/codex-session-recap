# Codex Session Recap

A small Codex skill for producing Claude Code-style session recaps on demand.

By default, the recap is one or two plain sentences and skips git/workspace status unless explicitly requested.

## Install

Ask Codex to install the skill from GitHub:

```text
Use $skill-installer to install https://github.com/toddfraser/codex-session-recap/tree/main/session-recap
```

Or install it manually.

Copy the `session-recap` folder into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R session-recap ~/.codex/skills/session-recap
```

Restart Codex after installing so the skill is discovered.

## Use

Ask Codex for a short recap:

```text
Use $session-recap to recap this session.
```

Or simply ask:

```text
Where are we?
```

## Notes

This skill is manual and prompt-triggered. It does not automatically run after idle time or terminal focus changes.
