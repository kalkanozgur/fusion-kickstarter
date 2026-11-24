# fusion-kickstarter

A Claude skill for hardware / CAD projects: one workflow from project kickoff to parametric Fusion 360 revisions and STEP export.

Türkçe: [README.tr.md](README.tr.md) · Skill language: Turkish

| Mode | What it does |
|---|---|
| A — Project start | English-named modular skeleton (firmware / pcb / mechanical / software / research), README EN+TR, `CLAUDE.md`, `HANDOFF.md`, devlog, CHANGELOG, ADR, git (+ optional LFS) |
| B — Fusion parametric | Step-by-step, approval-gated model revisions via Fusion 360 MCP: working copy, timeline health, user parameters, temporary B-rep checks (volume, interference, symmetry), STEP export + re-import verification, reusable script library |

Mode B writes into the structure Mode A creates (`mechanical/cad/<model>.md`, `mechanical/export/step/`, devlog, ADR, HANDOFF).

## Requirements
- Claude (desktop app / Claude Code) with access to your computer
- A Fusion 360 MCP server connected (for Mode B)
- `git` (optional `git lfs`)

## Install
**Claude app:** download `fusion-kickstarter.zip` from [Releases](../../releases) → Settings → Capabilities → Skills → Upload.

**Claude Code:**
```bash
git clone https://github.com/kalkanozgur/fusion-kickstarter ~/.claude/skills/fusion-kickstarter
```

## First run
Claude asks once for:
| Setting | Meaning |
|---|---|
| `ROOT` | Your projects root folder |
| `SCRIPT_LIB` | Where to keep the shared Fusion script library (seeded from `scripts/`) |
| `LOG_ROOT` | Optional: per-session logs |

Put them in your global `CLAUDE.md` / memory to skip the question.

## Layout
```
SKILL.md                      # router + shared rules + mode A↔B mapping
references/proje-iskelet.md   # Mode A templates
references/fusion-calisma.md  # Mode B rules
references/oturum-logu.md     # optional session log
scripts/                      # Fusion script library (INDEX.md + genel/)
```

## License
MIT, see [LICENSE](LICENSE).
