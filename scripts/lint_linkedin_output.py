#!/usr/bin/env python3
"""Deterministic linter for humanized, copy-paste-ready LinkedIn posts and First Comments.

Validates plain-text LinkedIn posts against anti-AI-tells rules:
character limits, zero Markdown leakage, fenced code block guard (--allow-code),
zero Unicode/prose dashes, signature capitalization (lowercase tools/companies,
uppercase AI), inflected banned vocabulary, contrastive reframing, superficial
-ing participial tails, engagement bait, mobile block line limits, bullet rules,
and hashtag formatting. Supports --first-comment mode enforcing 2 to 3 sentences,
optional --require-url enforcement (any valid https://... URL by default, or
locked to --allowed-url-prefix <url>), and full voice hygiene.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

LOWERCASE_TOOLS = [
    "n8n",
    "claude",
    "gemini",
    "chatgpt",
    "openclaw",
    "hermes",
    "python",
    "github",
    "mcp",
    "docker",
    "slack",
    "notion",
    "cursor",
    "langchain",
    "make",
    "zapier",
    "openai",
    "anthropic",
    "linkedin",
    "reddit",
    "shopify",
    "stripe",
    "woocommerce",
    "terraform",
]

UNICODE_DASH_NAMES = {
    "\u2013": "En-dash (U+2013)",
    "\u2014": "Em-dash (U+2014)",
    "\u2015": "Horizontal bar (U+2015)",
    "\u2212": "Minus sign (U+2212)",
}
UNICODE_DASH_RE = re.compile(r"[\u2013\u2014\u2015\u2212]")

BANNED_VOCABULARY_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("delve", re.compile(r"\bdelv(?:e|es|ed|ing)\b", re.IGNORECASE)),
    ("leverage", re.compile(r"\bleverag(?:e|es|ed|ing)\b", re.IGNORECASE)),
    ("synergy", re.compile(r"\bsynerg(?:y|ies|istic|istically|ize|izes|ized|izing)\b", re.IGNORECASE)),
    ("transformative", re.compile(r"\btransformativ(?:e|ely)\b", re.IGNORECASE)),
    ("game changer", re.compile(r"\bgame[- ]changers?\b", re.IGNORECASE)),
    ("unlock", re.compile(r"\bunlock(?:s|ed|ing)?\b", re.IGNORECASE)),
    ("elevate", re.compile(r"\belevat(?:e|es|ed|ing|ion)\b", re.IGNORECASE)),
    ("empower", re.compile(r"\bempower(?:s|ed|ing|ment)?\b", re.IGNORECASE)),
    ("seamless", re.compile(r"\bseamless(?:ly|ness)?\b", re.IGNORECASE)),
    ("robust", re.compile(r"\brobust(?:ly|ness)?\b", re.IGNORECASE)),
    ("cutting edge", re.compile(r"\bcutting[- ]edge\b", re.IGNORECASE)),
    ("groundbreaking", re.compile(r"\bgroundbreaking(?:ly)?\b", re.IGNORECASE)),
    ("landscape", re.compile(r"\blandscapes?\b", re.IGNORECASE)),
    ("tapestry", re.compile(r"\btapestr(?:y|ies)\b", re.IGNORECASE)),
    ("moreover", re.compile(r"\bmoreover\b", re.IGNORECASE)),
    ("furthermore", re.compile(r"\bfurthermore\b", re.IGNORECASE)),
    ("whereas", re.compile(r"\bwhereas\b", re.IGNORECASE)),
    ("crucial", re.compile(r"\bcrucial(?:ly)?\b", re.IGNORECASE)),
    ("it is worth noting", re.compile(r"\bit(?:'s|\s+is)\s+worth\s+noting\b", re.IGNORECASE)),
    ("as someone who", re.compile(r"\bas\s+someone\s+who\b", re.IGNORECASE)),
    ("in today's world", re.compile(r"\bin\s+today'?s\s+world\b", re.IGNORECASE)),
    ("i am excited to share", re.compile(r"\bi(?:'m|\s+am)\s+excited\s+to\s+share\b", re.IGNORECASE)),
    ("let's dive in", re.compile(r"\blet'?s\s+dive\s+in\b", re.IGNORECASE)),
]

LEGACY_FORBIDDEN = [
    "upwork",
    "fiverr",
    "freelancer.com",
]

CONTRASTIVE_PATTERNS = [
    re.compile(r"\bit\s+is\s+not\s+[^.!?\n]{1,60},\s*it\s+is\b", re.IGNORECASE),
    re.compile(r"\bit's\s+not\s+[^.!?\n]{1,60},\s*it's\b", re.IGNORECASE),
    re.compile(r"\bisn't\s+[^.!?\n]{1,60},\s*it's\b", re.IGNORECASE),
    re.compile(r"\bnot\s+just\s+[^.!?\n]{1,60},\s*it(?:'s|\s+is)\b", re.IGNORECASE),
    re.compile(r"\bnot\s+about\s+[^.!?\n]{1,60},\s*it(?:'s|\s+is)\s+about\b", re.IGNORECASE),
    re.compile(r"\bdoesn't\s+just\s+[^.!?\n]{1,60},\s*it\b", re.IGNORECASE),
]

PARTICIPIAL_TAIL_RE = re.compile(
    r",\s+(?:ensuring|driving|enabling|fostering|empowering|transforming|"
    r"unlocking|streamlining|elevating|highlighting|underscoring|showcasing|"
    r"maximizing|optimizing|enhancing)\b[^.!?\n]*(?:[.!?]|$)",
    re.IGNORECASE | re.MULTILINE,
)

ENGAGEMENT_BAIT_PATTERNS = [
    re.compile(r"(?:^|\s)thoughts\?\s*$", re.IGNORECASE | re.MULTILINE),
    re.compile(r"(?:^|\s)agree\?\s*$", re.IGNORECASE | re.MULTILINE),
    re.compile(r"\bwhat\s+do\s+you\s+think\?", re.IGNORECASE),
    re.compile(r"\bdrop\s+a\s+comment\b", re.IGNORECASE),
    re.compile(r"\bcomment\s+below\b", re.IGNORECASE),
    re.compile(r"\bfollow\s+for\s+more\b", re.IGNORECASE),
    re.compile(r"\blike\s+if\s+you\s+agree\b", re.IGNORECASE),
    re.compile(r"\brepost\s+this\b", re.IGNORECASE),
]

AI_COMPOUND_PREFIX_RE = re.compile(
    r"^(?:ai|Ai|aI)(?:$|_|agents?|automation|ops|workflows?|tools?|systems?|engineering|builders?|skills?|coding|dev)"
)

RAW_HTTPS_URL_RE = re.compile(r"https://\S+")
VALID_HTTPS_URL_RE = re.compile(r"^https://[A-Za-z0-9.-]+\.[A-Za-z]{2,}(?::\d+)?(?:/[^\s]*)?$")


def extract_https_urls(text: str) -> list[str]:
    """Extract valid https://... URLs from text, stripping trailing sentence punctuation."""
    urls: list[str] = []
    for match in RAW_HTTPS_URL_RE.finditer(text):
        candidate = match.group(0).rstrip(".,;:!?)\"'")
        if VALID_HTTPS_URL_RE.match(candidate):
            urls.append(candidate)
    return urls


def url_matches_prefix(url: str, prefix: str) -> bool:
    """Return True if url matches the allowed URL prefix cleanly at a path boundary."""
    if prefix.endswith("/"):
        return url.startswith(prefix)
    return url == prefix or url.startswith(prefix + "/")


def normalize_text(text: str) -> str:
    """Normalize curly apostrophes and collapse repeated horizontal whitespace while preserving newlines."""
    normalized = text.replace("\u2019", "'").replace("\u2018", "'")
    normalized = re.sub(r"[ \t]{2,}", " ", normalized)
    return normalized


def strip_fenced_code_blocks(text: str) -> str:
    """Replace fenced code block bodies with a placeholder line for prose checks."""
    return re.sub(r"```[^\n]*\n.*?\n```", "[CODE_BLOCK_PLACEHOLDER]", text, flags=re.DOTALL)


def strip_urls_for_token_checks(text: str) -> str:
    """Mask URLs so domain/path substrings do not trigger prose casing checks, preserving trailing punctuation."""
    return re.sub(
        r"https?://\S+",
        lambda m: "URL_PLACEHOLDER" + m.group(0)[len(m.group(0).rstrip(".,;:!?")) :],
        text,
    )


def count_sentences(text: str) -> int:
    """Count sentences in prose after masking URLs, decimals, and file extensions."""
    masked = strip_urls_for_token_checks(text)
    masked = re.sub(r"\b\d+\.\d+\b", "NUM", masked)
    masked = re.sub(
        r"\b[\w-]+\.(?:py|txt|md|json|png|jpg|jpeg|pdf|yaml|yml|sh|js|ts|com|dev|io|org|net)\b",
        "FILE",
        masked,
        flags=re.IGNORECASE,
    )
    masked = re.sub(r"\bv\d+(?:\.\d+)+\b", "VER", masked, flags=re.IGNORECASE)
    parts = [p.strip() for p in re.split(r"[.!?]+(?:\s+|$)", masked.strip()) if p.strip()]
    return len(parts)


def lint_post(
    text: str,
    min_chars: int = 1000,
    max_chars: int = 2000,
    target_max: int = 1800,
    first_comment: bool = False,
    allow_code: bool = False,
    require_url: bool = False,
    allowed_url_prefix: str | None = None,
) -> dict[str, Any]:
    """Run all deterministic LinkedIn post (or First Comment) checks and return structured results."""
    errors: list[str] = []
    warnings: list[str] = []

    cleaned = text.strip()
    char_count = len(cleaned)

    if char_count == 0:
        label = "First Comment" if first_comment else "Post body"
        errors.append(f"{label} is empty.")
        return {
            "passed": False,
            "mode": "first_comment" if first_comment else "post",
            "char_count": 0,
            "sentence_count": 0,
            "errors": errors,
            "warnings": warnings,
        }

    if not first_comment:
        if char_count > max_chars:
            errors.append(f"Character count {char_count} exceeds hard max {max_chars}.")
        elif char_count < min_chars:
            warnings.append(f"Character count {char_count} is below target minimum {min_chars}.")
        elif char_count > target_max:
            warnings.append(
                f"Character count {char_count} is above target ceiling {target_max} (hard max {max_chars})."
            )
    else:
        if char_count > 600:
            warnings.append(f"First Comment is {char_count} chars; aim for 2 to 3 concise sentences.")

    # 0. Fenced code block guard (LinkedIn renders backticks literally unless --allow-code is set)
    if "```" in cleaned and not allow_code:
        errors.append(
            "fenced_code_block: Fenced code block (```) detected; LinkedIn renders backticks literally "
            "(use a plain indented line or pass --allow-code)."
        )

    prose = strip_fenced_code_blocks(cleaned)
    prose_no_placeholder = prose.replace("[CODE_BLOCK_PLACEHOLDER]", "")
    prose_for_tokens_raw = (
        strip_urls_for_token_checks(prose_no_placeholder) if first_comment else prose_no_placeholder
    )
    prose_for_tokens = normalize_text(prose_for_tokens_raw)

    sentence_count = count_sentences(prose_for_tokens)
    if first_comment and (sentence_count < 2 or sentence_count > 3):
        errors.append(f"First Comment has {sentence_count} sentence(s); expected 2 to 3 sentences.")

    if first_comment and (require_url or allowed_url_prefix):
        found_urls = extract_https_urls(cleaned)
        if allowed_url_prefix:
            matching_urls = [u for u in found_urls if url_matches_prefix(u, allowed_url_prefix)]
            if len(matching_urls) != 1:
                errors.append(
                    f"First Comment has {len(matching_urls)} URL(s) matching allowed prefix "
                    f"'{allowed_url_prefix}'; expected exactly 1."
                )
        else:
            if len(found_urls) != 1:
                errors.append(
                    f"First Comment has {len(found_urls)} valid 'https://...' URL(s); "
                    "--require-url requires exactly 1."
                )

    # 1. Zero Unicode dashes (U+2013, U+2014, U+2015, U+2212) and prose dashes
    seen_unicode_dashes: set[str] = set()
    for match in UNICODE_DASH_RE.finditer(cleaned):
        ch = match.group(0)
        if ch not in seen_unicode_dashes:
            seen_unicode_dashes.add(ch)
            label = UNICODE_DASH_NAMES.get(ch, f"Unicode dash (U+{ord(ch):04X})")
            errors.append(f"{label} detected (forbidden).")
    # Allow CLI long flags like --file while rejecting prose double hyphens (word--word or spaced --)
    if re.search(r"(?:[A-Za-z0-9]--[A-Za-z0-9])|(?:^|\s)--(?:\s|$)", prose_for_tokens):
        errors.append("Double hyphen prose dash detected (forbidden).")
    if re.search(r"\s-\s", prose_for_tokens):
        errors.append("Spaced hyphen used as prose dash (' - ') detected (forbidden).")

    # 2. Zero Markdown leakage in prose
    if re.search(r"\*\*[^*\n]+\*\*", prose_no_placeholder):
        errors.append("Markdown bold (**text**) detected in prose.")
    if re.search(r"(?<!\*)\*(?!\*)([^*\n]+)(?<!\*)\*(?!\*)", prose_no_placeholder):
        errors.append("Markdown italic (*text*) detected in prose.")
    if re.search(r"__[^_\n]+__", prose_no_placeholder):
        errors.append("Markdown underline/bold (__text__) detected in prose.")
    if re.search(r"(?m)^\s*#{1,6}\s+\S", prose_no_placeholder):
        errors.append("Markdown heading (# ...) detected in prose.")
    if re.search(r"\[[^\]\n]+\]", prose_no_placeholder):
        errors.append("Square brackets detected in prose.")
    if re.search(r"(?m)^\s*[-*]\s+\S", prose_no_placeholder):
        errors.append("Dash or asterisk bullet list detected (use Unicode bullet only for 3+ items).")

    # 3. Signature capitalization: lowercase tool/company names
    for tool in LOWERCASE_TOOLS:
        for match in re.finditer(rf"\b{re.escape(tool)}\b", prose_for_tokens, re.IGNORECASE):
            token = match.group(0)
            if token == tool:
                continue
            if tool == "make":
                # Allow sentence-initial English verb "Make" unless followed by .com
                start = match.start()
                end = match.end()
                is_make_dot_com = prose_for_tokens[end : end + 4].lower() == ".com"
                prefix = prose_for_tokens[:start].rstrip()
                is_sentence_start = (len(prefix) == 0) or (prefix[-1] in ".!?\n")
                if token == "Make" and is_sentence_start and not is_make_dot_com:
                    continue
            errors.append(f"Tool/company name '{token}' must be strictly lowercase ('{tool}').")

    # 4. Signature capitalization: AI must always be uppercase
    for match in re.finditer(r"\b(?:ai|Ai|aI)\b", prose_for_tokens):
        errors.append(f"'{match.group(0)}' must be uppercase 'AI'.")

    # 5. Banned vocabulary (with inflected stems and normalized apostrophes)
    for label, pat in BANNED_VOCABULARY_PATTERNS:
        m = pat.search(prose_for_tokens)
        if m:
            errors.append(f"Banned vocabulary detected: '{m.group(0)}' (rule: '{label}').")

    # 6. Out-of-scope marketplace pitch terms
    lower_prose = prose_for_tokens.lower()
    for legacy in LEGACY_FORBIDDEN:
        if re.search(rf"\b{re.escape(legacy)}\b", lower_prose):
            errors.append(f"Forbidden marketplace term detected: '{legacy}'.")

    # 7. Contrastive reframing
    for pat in CONTRASTIVE_PATTERNS:
        m = pat.search(prose_for_tokens)
        if m:
            errors.append(f"Contrastive reframing detected: '{m.group(0)}'.")

    # 8. Superficial -ing participial tails
    for m in PARTICIPIAL_TAIL_RE.finditer(prose_for_tokens):
        errors.append(f"Superficial -ing participial tail detected: '{m.group(0).strip()}'.")

    # 9. Manufactured engagement bait
    for pat in ENGAGEMENT_BAIT_PATTERNS:
        m = pat.search(prose_for_tokens)
        if m:
            errors.append(f"Manufactured engagement bait detected: '{m.group(0).strip()}'.")

    blocks = [b for b in re.split(r"\n\s*\n", prose) if b.strip()]
    hashtags = re.findall(r"#[A-Za-z0-9_]+", prose_for_tokens)

    if not first_comment:
        # 10. Block rhythm, bullet count (3+ items only), and colon subtitle headings
        for idx, block in enumerate(blocks):
            lines = [ln.rstrip() for ln in block.splitlines() if ln.strip()]
            if not lines or lines == ["[CODE_BLOCK_PLACEHOLDER]"]:
                continue

            bullet_lines = [ln for ln in lines if ln.lstrip().startswith("\u2022 ")]
            if bullet_lines:
                if len(bullet_lines) < 3:
                    errors.append(
                        f"Block {idx + 1} has {len(bullet_lines)} Unicode bullet(s); use bullets only for 3+ items."
                    )
            else:
                if len(lines) > 3:
                    errors.append(
                        f"Block {idx + 1} has {len(lines)} lines; mobile paragraph blocks must be max 2 to 3 lines."
                    )
                if len(lines) == 1 and lines[0].endswith(":") and len(lines[0].split()) <= 5:
                    next_block = blocks[idx + 1] if idx + 1 < len(blocks) else ""
                    next_is_list_or_code = (
                        next_block.lstrip().startswith("\u2022 ")
                        or next_block.strip() == "[CODE_BLOCK_PLACEHOLDER]"
                        or next_block.startswith("    ")
                    )
                    if not next_is_list_or_code:
                        errors.append(f"Colon subtitle heading detected: '{lines[0]}'.")

        # 11. Hashtag validation (3 to 5 hashtags, lowercase except AI)
        if len(hashtags) < 3 or len(hashtags) > 5:
            errors.append(f"Found {len(hashtags)} hashtags; expected 3 to 5 hashtags.")

        for tag in hashtags:
            body = tag[1:]
            if (
                re.search(r"(?<![A-Za-z])(?:ai|Ai|aI)(?![A-Za-z])", body)
                or re.search(r"Ai|aI", body)
                or (AI_COMPOUND_PREFIX_RE.match(body) and not body.startswith("AI"))
            ):
                errors.append(f"Hashtag '{tag}' must keep 'AI' uppercase.")
            else:
                stripped_ai = body.replace("AI", "")
                if stripped_ai != stripped_ai.lower():
                    errors.append(f"Hashtag '{tag}' must be lowercase except 'AI'.")

        # 12. Raw external URL in main post body error
        if re.search(r"https?://\S+", prose_no_placeholder):
            errors.append("External URL detected in main post body; move links to FIRST COMMENT.")

    return {
        "passed": len(errors) == 0,
        "mode": "first_comment" if first_comment else "post",
        "char_count": char_count,
        "sentence_count": sentence_count,
        "hashtag_count": len(hashtags),
        "block_count": len(blocks),
        "errors": errors,
        "warnings": warnings,
    }


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Lint a LinkedIn post or First Comment against anti-AI-tells and formatting rules."
    )
    parser.add_argument(
        "--file",
        type=Path,
        help="Path to a plain-text file containing the LinkedIn post body or First Comment (reads stdin if omitted).",
    )
    parser.add_argument(
        "--first-comment",
        action="store_true",
        help="Lint a First Comment (allows URLs, enforces 2 to 3 sentences, and enforces full voice hygiene).",
    )
    parser.add_argument(
        "--require-url",
        action="store_true",
        help="In --first-comment mode, require exactly one valid https://... URL (or one matching --allowed-url-prefix).",
    )
    parser.add_argument(
        "--allowed-url-prefix",
        type=str,
        default=None,
        help="Optional URL prefix (e.g. https://github.com/your-handle/) to enforce in --first-comment mode.",
    )
    parser.add_argument(
        "--allow-code",
        action="store_true",
        help="Allow fenced code blocks (```) in the post body (flagged by default because LinkedIn renders backticks literally).",
    )
    parser.add_argument(
        "--min-chars",
        type=int,
        default=1000,
        help="Target minimum character count for post body (default: 1000).",
    )
    parser.add_argument(
        "--max-chars",
        type=int,
        default=2000,
        help="Hard maximum character count for post body (default: 2000).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit machine-readable JSON output.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.file:
        if not args.file.is_file():
            print(f"ERROR: File not found: {args.file}", file=sys.stderr)
            return 2
        text = args.file.read_text(encoding="utf-8")
    else:
        text = sys.stdin.read()

    result = lint_post(
        text,
        min_chars=args.min_chars,
        max_chars=args.max_chars,
        first_comment=args.first_comment,
        allow_code=args.allow_code,
        require_url=args.require_url,
        allowed_url_prefix=args.allowed_url_prefix,
    )

    if args.as_json:
        print(json.dumps(result, indent=2))
    else:
        status = "PASS" if result["passed"] else "FAIL"
        print(
            f"STATUS: {status} | mode={result['mode']} | chars={result['char_count']} "
            f"| sentences={result.get('sentence_count', 0)} "
            f"| hashtags={result.get('hashtag_count', 0)} | blocks={result.get('block_count', 0)}"
        )
        for err in result["errors"]:
            print(f"  [ERROR] {err}")
        for warn in result["warnings"]:
            print(f"  [WARN]  {warn}")

    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
