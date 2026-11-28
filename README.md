# linkedin-post-engine

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Standard-agentskills.io-06B6D4.svg)](https://agentskills.io)
[![Python 3 stdlib](https://img.shields.io/badge/Python-3%20stdlib-3776AB.svg)](scripts/lint_linkedin_output.py)
[![skills.sh](https://img.shields.io/badge/skills.sh-linkedin--post--engine-111827.svg)](https://skills.sh/ameer-agent-dev/linkedin-post-engine/linkedin-post-engine)

An open [Agent Skill](https://agentskills.io) (`v2.0.0`) that drafts **humanized, anti-AI-tell LinkedIn posts**, reach-safe **First Comments**, and **C2PA-free visual specs** across Claude Code, Codex, Gemini CLI, OpenCode, and other [skills.sh](https://skills.sh) clients.

## Why This Skill Exists

LLMs left to their own formatting habits leak literal Markdown (`**bold**`, `- ` bullets), prose dashes, external links inside the post body, and AI-tell phrases that quietly hurt LinkedIn reach. `linkedin-post-engine` enforces plain-text copy-paste hygiene, First Comment link placement, and zero-C2PA image verification in deterministic Python scripts (`scripts/lint_linkedin_output.py` and `scripts/verify_no_c2pa.py`) instead of trusting prompt reminders.

## One-Command Install

```bash
npx skills add ameer-agent-dev/linkedin-post-engine
```

Manual install paths (copy the repository folder into your client's skills directory):

- **Claude Code**: `~/.claude/skills/linkedin-post-engine`
- **Codex**: `~/.codex/skills/linkedin-post-engine`
- **Gemini CLI**: `~/.gemini/skills/linkedin-post-engine`
- **OpenCode**: `~/.config/opencode/skills/linkedin-post-engine`

## 30-Second First-Run Onboarding (Works for Any Niche)

This skill ships with zero hardcoded personal data. On your first run, if `references/user_profile.md` still contains `{{...}}` placeholders, your agent asks 4 quick questions once and saves your answers locally:

1. What is your role and target LinkedIn audience?
2. What is your real portfolio/GitHub URL and 1 to 3 verified proof assets (or reply `"none"`)?
3. Do you want the default voice rules (lowercase tool names, uppercase `AI`, zero AI tells/dashes) or any custom style tweaks?
4. Do you want the included dark obsidian + cyan visual brand theme, or your own brand hex colors?

## Trigger Phrases & When Not to Use

**Trigger phrases:**

- `"Use linkedin-post-engine"`
- `"Write a LinkedIn post with 3 branded images from this topic"`
- `"Turn these raw notes into a copy-paste LinkedIn post and visuals"`

**When Not to Use:**

- Do not use for writing comments on others' posts, carousel-only design without a post, or DM outreach.
- Do not use for git-commit-only build-in-public automation, live LinkedIn scraping, or modifying live LinkedIn accounts.

## What's Inside

```text
linkedin-post-engine/
├── SKILL.md
├── LICENSE
├── .gitignore
├── README.md
├── references/
│   ├── brand_visual_specs.md
│   ├── merged_voice_rules.md
│   └── user_profile.md
└── scripts/
    ├── lint_linkedin_output.py
    └── verify_no_c2pa.py
```

Verified CLI usage (`--help`):

```bash
# Lint the main LinkedIn post body (1000-2000 chars, zero URLs, zero Markdown/dashes)
python3 scripts/lint_linkedin_output.py --file draft_post.txt

# Lint the First Comment (2-3 sentences, exactly one verified https:// URL)
python3 scripts/lint_linkedin_output.py --first-comment --require-url --allowed-url-prefix https://github.com/example-builder/ --file first_comment.txt

# Inspect exported PNG/JPEG/PDF visuals for C2PA metadata and exact dimensions
python3 scripts/verify_no_c2pa.py --expected-width 1200 --expected-height 1200 image_v1.png

# Strip C2PA/JUMB metadata cleanly when flagged (requires Pillow)
python3 scripts/verify_no_c2pa.py --strip image_v1.png
```

Supported flags verified from `--help`:
- `lint_linkedin_output.py`: `--file`, `--first-comment`, `--require-url`, `--allowed-url-prefix`, `--allow-code`, `--min-chars`, `--max-chars`, `--json`
- `verify_no_c2pa.py`: `files...`, `--expected-width`, `--expected-height`, `--expected-pages`, `--strip`, `--output`, `--json`

## Synthetic Walkthrough

*Synthetic example (invented repo and notes for format illustration):*

**Input:**

```text
Topic: Moving 12 n8n workflows into a self-hosted repo with idempotency keys and dead letter logs.
Repo: https://github.com/example-builder/workflow-kit
```

**Validated Output Excerpt:**

```text
LINKEDIN POST (COPY & PASTE DIRECTLY):

Chaining paid glue tools charges you every time a workflow retries a flaky webhook.
...
Small deterministic checks protect production workflows better than expensive orchestration layers.

#n8n #AI #AIautomation #mcp #selfhosted

FIRST COMMENT:

All 12 self hosted n8n workflows and error handling subworkflows are public at https://github.com/example-builder/workflow-kit if you want to inspect the setup or fork a starter template. Happy to break down the dead letter pattern if anyone is migrating off per task pricing.
```

## Part of the Open-Source LinkedIn Agent Skills Suite

| # | Skill | Role in Workflow | Install |
| :--- | :--- | :--- | :--- |
| 1 | [linkedin-niche-radar](https://github.com/ameer-agent-dev/linkedin-niche-radar) | 48-hour niche research & 3-style hook mining | `npx skills add ameer-agent-dev/linkedin-niche-radar` |
| 2 | [linkedin-post-engine](https://github.com/ameer-agent-dev/linkedin-post-engine) | Humanized posts, First Comments & C2PA-free visuals | `npx skills add ameer-agent-dev/linkedin-post-engine` |
| 3 | [linkedin-comment-engine](https://github.com/ameer-agent-dev/linkedin-comment-engine) | 6 proof-of-reading comments routed by post type | `npx skills add ameer-agent-dev/linkedin-comment-engine` |
| 4 | [linkedin-visual-studio](https://github.com/ameer-agent-dev/linkedin-visual-studio) | Deterministic PDF carousels & vector/metric cards | `npx skills add ameer-agent-dev/linkedin-visual-studio` |
| 5 | [linkedin-github-storyteller](https://github.com/ameer-agent-dev/linkedin-github-storyteller) | Commit-verified build-in-public LinkedIn posts | `npx skills add ameer-agent-dev/linkedin-github-storyteller` |
| 6 | [linkedin-dm-dossier](https://github.com/ameer-agent-dev/linkedin-dm-dossier) | 30-second ICP lead dossier & 3 warm DMs under 45 words | `npx skills add ameer-agent-dev/linkedin-dm-dossier` |
| 7 | [linkedin-analytics-loop](https://github.com/ameer-agent-dev/linkedin-analytics-loop) | Dwell-time/save analytics & git-apply voice patches | `npx skills add ameer-agent-dev/linkedin-analytics-loop` |

## Maintainer & License

Built and open-sourced by [Ameer Hamza](https://github.com/ameer-agent-dev) (AI Automation and Agentic AI Builder) under the [MIT License](LICENSE).
