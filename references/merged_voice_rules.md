# Merged Humanized LinkedIn Voice Rules

## Contents

- [Research Grounding](#research-grounding)
- [Raw LinkedIn Plain Text Standard](#raw-linkedin-plain-text-standard)
- [Signature Capitalization Rule](#signature-capitalization-rule)
- [Mobile Paragraph Rhythm and Burstiness](#mobile-paragraph-rhythm-and-burstiness)
- [Hard Anti-AI-Tells Ban](#hard-anti-ai-tells-ban)
- [Banned Vocabulary List](#banned-vocabulary-list)
- [First Comment Standard](#first-comment-standard)
- [Silent 9.5/10 Self-Grading Rubric](#silent-9510-self-grading-rubric)

## Research Grounding

These voice rules synthesize two field-tested humanization frameworks:

- Reddit `r/PromptEngineering` anti-AI-tells framework: `https://www.reddit.com/r/PromptEngineering/comments/1vq3f5x/how_we_get_ai_to_write_like_a_human_after/`
- Quora raw-data synthesizer workflow: `https://www.quora.com/Has-anyone-figured-out-a-way-to-use-AI-tools-without-your-content-ending-up-sounding-like-everyone-elses`

Core principle: write from real operational data, debugging logs, and shipped projects rather than generic advice templates. Strip every stylistic fingerprint that makes LinkedIn readers recognize synthetic prose on the first scroll.

## Raw LinkedIn Plain Text Standard

LinkedIn's composer does not render Markdown. Every post body must be 100 percent raw plain text ready for direct copy and paste:

- **Length**: 1,000 to 1,800 characters target; hard maximum 2,000 characters.
- **Forbidden syntax**: Zero `**bold**`, zero `*italic*`, zero `__underline__`, zero `# heading` markers, zero `[bracketed links](url)` or square brackets in prose, and zero `- ` or `* ` bullets.
- **Bullets**: Use Unicode `•` (`\u2022`) followed by a single space ONLY when listing 3 or more parallel items. Do not use a 1-item or 2-item bullet list.
- **Code blocks**: LinkedIn shows backticks literally in feed posts, so use a plain 4-space indented line for single CLI commands, and use a fenced code block ONLY when the user specifically wants a runnable terminal snippet (pass `--allow-code` to the linter).
- **Hashtags**: Include 3 to 5 hashtags on the final line. Every hashtag must be lowercase, except `AI` stays uppercase (examples: `#n8n`, `#mcp`, `#python`, `#AI`, `#AIagents`, `#AIautomation`).
- **External URLs**: Never place raw external URLs inside the main post body. Place portfolio, repository, or project links inside the First Comment.

## Signature Capitalization Rule

Enforce the default builder casing across both the post body and the First Comment (unless the creator explicitly customized these rules in `references/user_profile.md`):

| Category | Required Casing | Forbidden Variants |
| :--- | :--- | :--- |
| Tool and platform names | `n8n`, `claude`, `gemini`, `chatgpt`, `openclaw`, `hermes`, `python`, `github`, `mcp`, `docker`, `slack`, `notion`, `cursor`, `langchain`, `make`, `zapier`, `openai`, `anthropic`, `linkedin`, `reddit`, `shopify`, `stripe`, `woocommerce`, `terraform` | `N8n`, `N8N`, `Claude`, `Gemini`, `ChatGPT`, `OpenClaw`, `Hermes`, `Python`, `GitHub`, `MCP`, `Docker`, `Slack`, `Notion`, `Cursor`, `LangChain`, `Zapier`, `OpenAI`, `Anthropic`, `LinkedIn`, `Reddit`, `Shopify`, `Stripe`, `WooCommerce`, `Terraform` |
| Artificial Intelligence | `AI` (always uppercase, including in `#AI`, `#AIagents`, `#AIautomation`) | `ai`, `Ai`, `aI`, `#ai`, `#aiagents` |

Note on `make`: lowercase `make` refers to the automation platform (or `make.com`). Do not misflag the ordinary English verb "Make" when starting a sentence (for example, "Make sure your webhook returns 200").

## Mobile Paragraph Rhythm and Burstiness

- **Block cap**: Maximum 2 to 3 short lines per paragraph block.
- **Whitespace**: Insert exactly 1 blank line between every paragraph block.
- **Sentence burstiness**: Alternate short 4 to 6 word punches with concrete 12 to 16 word technical sentences. Never stack 4 uniform medium-length sentences in a row.
- **No throat-clearing**: Start line 1 with a concrete observation, failure mode, number, or uncomfortable builder truth.

## Hard Anti-AI-Tells Ban

Eliminate every structural tell below before output:

1. **Zero em-dashes, en-dashes, or prose dashes**: Never use unicode em-dash (`U+2014`), en-dash (`U+2013`), horizontal bar (`U+2015`), minus sign (`U+2212`), double hyphens (`--`), or spaced hyphens (` - `) in prose. Split into two crisp sentences or use a comma.
2. **Zero contrastive reframing**: Never write "it is not X, it is Y", "it's not about X, it's about Y", or "this isn't just X, it's Y". State the direct point plainly.

   - Bad: "Automation is not about speed, it is about reliability."
   - Good: "Speed gets the demo approved. Reliability keeps the workflow alive in month three."

3. **Zero rule-of-three padding**: Do not pad sentences with rhythmic adjective triplets ("faster, smarter, and more scalable"). State one concrete operational metric instead.
4. **Zero colon subtitle headings**: Do not format mini-sections as `The Problem:` or `The Real Fix:` on standalone lines. Transition naturally in prose.
5. **Zero superficial `-ing` tails**: Cut tacked-on participial phrases like `, ensuring reliable delivery.`, `, driving measurable growth.`, or `, empowering teams to scale effortlessly.`
6. **Zero manufactured engagement bait**: Never close with "Thoughts?", "Agree?", "What do you think?", "Drop a comment below", or "Follow for more". End with a grounded peer question tied to the exact technical trade-off in the post, or a clean closing statement.

## Banned Vocabulary List

Reject any draft containing these words, phrases, or their inflected stems (case-insensitive, including curly apostrophes and forms like `leveraged`, `unlocks`, `delving`, `elevated`, `empowered`, `seamlessly`):

- `delve` (`delves`, `delved`, `delving`)
- `leverage` (`leverages`, `leveraged`, `leveraging`)
- `synergy` (`synergies`, `synergistic`)
- `transformative` (`transformatively`)
- `game changer` (and `game-changer`, plural)
- `unlock` (`unlocks`, `unlocked`, `unlocking`)
- `elevate` (`elevates`, `elevated`, `elevating`, `elevation`)
- `empower` (`empowers`, `empowered`, `empowering`, `empowerment`)
- `seamless` (`seamlessly`, `seamlessness`)
- `robust` (`robustly`, `robustness`)
- `cutting edge` (and `cutting-edge`)
- `groundbreaking`
- `landscape` (`landscapes`)
- `tapestry` (`tapestries`)
- `moreover`
- `furthermore`
- `whereas`
- `crucial` (`crucially`)
- `it is worth noting` (and `it's worth noting`)
- `as someone who`
- `in today's world` (straight or curly apostrophe)
- `i am excited to share` (and `i'm excited to share`)
- `let's dive in` (and `lets dive in`)

Also enforce any extra banned phrases saved in `references/user_profile.md` (`EXTRA_BANNED_PHRASES`), and avoid generic freelance marketplace pitching (`upwork`, `fiverr`, `freelancer.com`).

## First Comment Standard

- Length: Strictly **2 to 3 natural sentences** posted immediately after publishing (1 sentence or 4+ sentences fail `--first-comment`).
- Purpose: Hold any portfolio, GitHub, or project URL from `references/user_profile.md` to protect organic feed reach, plus invite readers to inspect or fork a specific detail.
- Hygiene: Same plain-text rules (lowercase tool names, uppercase `AI`, zero prose dashes, zero Markdown, zero banned vocabulary, zero `-ing` participial tails). Verify deterministically with `python3 scripts/lint_linkedin_output.py --first-comment --require-url --file /tmp/first_comment.txt` (optionally adding `--allowed-url-prefix <url>` to lock the link to your domain or GitHub handle).

## Silent 9.5/10 Self-Grading Rubric

Score every draft silently after `scripts/lint_linkedin_output.py` exits 0. Revise if ANY metric scores below 9.5/10:

| Metric | 9.5+ Bar | Common Failure to Fix |
| :--- | :--- | :--- |
| **Hook Power** | First 2 lines create immediate technical curiosity or recognition for the target audience. | Generic industry observation or soft intro line. |
| **Human Voice** | Varied sentence lengths, direct peer tone, concrete practitioner phrasing. | Smooth robotic cadence or predictable transitions. |
| **Mobile Spacing** | Every block is 1 to 3 short lines with real blank lines between blocks. | Dense 4+ line wall of text on mobile screens. |
| **Specificity** | Names real repos, counts, failure modes, or exact commands from verified facts. | Abstract claims or invented percentages without real evidence. |
| **Zero AI Smell** | Exit code 0 from `lint_linkedin_output.py`; zero banned words, dashes, participial tails, or engagement bait. | Subtle contrastive reframing or `-ing` tail slipped through. |
