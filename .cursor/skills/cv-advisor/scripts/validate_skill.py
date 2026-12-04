#!/usr/bin/env python3
"""Deterministic validator for the cv-advisor skill.

Checks:
1. SKILL.md YAML frontmatter has non-empty `name` (matching folder name) and `description`
   stating when to use the skill.
2. Every file in references/ is referenced by SKILL.md (no orphan references).
3. Every local markdown link [label](target) resolves to an existing file and, if a
   #fragment is present, to an actual GFM heading slug in the target file.
4. Every prose section reference (`Section N of [file](...)` or `in Section N`) resolves
   to an actual `## N.` heading in the target file.
5. All bracketed provenance tags belong to the canonical neutral vocabulary, and
   general-best-practices.md + elicitation-interview.md carry required tags.
6. No source attribution leakage (speaker/talk/event names) in skill or eval files.
7. Lost-content regression check against baseline commit `b11becf` (when reachable in git):
   every market/audit percentage, sample size, data source, and provenance-tagged rule
   from `b11becf` must still appear somewhere in the skill corpus (comparing content,
   not attribution names).
8. Basic unslop checks: zero curly quotes, zero banned AI vocabulary words, zero prose
   arrow characters (`→`) outside fenced code blocks.
9. PDF template consistency: `templates/resume-template.html`, `templates/resume-template.pdf`,
   and `templates/example-filled.pdf` exist, and the `{placeholder}` tokens in
   `templates/resume-template.html` match the documented placeholder table in
   `references/pdf-template.md` 1:1.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
SKILL_MD = SKILL_DIR / "SKILL.md"
REFS_DIR = SKILL_DIR / "references"
TEMPLATES_DIR = SKILL_DIR / "templates"
REPO_ROOT = SKILL_DIR.parent.parent.parent
EVALS_DIR = REPO_ROOT / ".cursor" / "skill-evals" / "cv-advisor"
BASELINE_COMMIT = "b11becf"

BANNED_AI_VOCAB = (
    "additionally",
    "crucial",
    "delve",
    "enhance",
    "foster",
    "landscape",
    "pivotal",
    "showcase",
    "testament",
    "underscore",
    "vibrant",
)

BANNED_ATTRIBUTION_PATTERNS = (
    (r"\bandreas\b", "speaker name `Andreas`"),
    (r"\bmasis\b", "speaker name `Masis`"),
    (r"\baagesen\b", "speaker name `Aagesen`"),
    (r"lea el mercado", "talk title `Lea el mercado`"),
    (r"read the market,\s*adapt your profile", "talk title `Read the Market, Adapt Your Profile`"),
    (r"\bmeetupstation\b", "event name `MeetupStation`"),
    (r"amasis@telescoped\.com", "speaker email `amasis@telescoped.com`"),
    (r"andreas-talk1\.pdf", "deck filename `andreas-talk1.pdf`"),
)

CANONICAL_EXACT_TAGS = {
    "Core rule",
    "Core rule: alignment check",
    "Adapted from core rules",
    "Adapted",
    "Inferred from sample CV",
    "Generic best practice",
    "Elicitation technique",
}

CANONICAL_PREFIX_TAGS = (
    "Elicitation technique — ",
    "Generic best practice; ",
)

REQUIRED_DATA_SOURCES = (
    "Indeed Hiring Lab",
    "FRED",
    "Stack Overflow",
    "JobGlance",
    "Dice",
    "Telescoped",
)


def gfm_slugify(heading: str) -> str:
    s = heading.strip().lower()
    s = re.sub(r"[`*_~]", "", s)
    s = re.sub(r"[^\w\s-]", "", s)
    s = s.replace(" ", "-")
    return s


def parse_headings(md_path: Path) -> tuple[set[str], set[int]]:
    slugs: set[str] = set()
    h2_nums: set[int] = set()
    in_fence = False
    for line in md_path.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            level, text = len(m.group(1)), m.group(2).strip()
            slugs.add(gfm_slugify(text))
            if level == 2:
                nm = re.match(r"^(\d+)\.\s+", text)
                if nm:
                    h2_nums.add(int(nm.group(1)))
    return slugs, h2_nums


def check_frontmatter(errors: list[str]) -> None:
    if not SKILL_MD.exists():
        errors.append("SKILL.md is missing.")
        return
    text = SKILL_MD.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append("SKILL.md is missing YAML frontmatter delimited by ---.")
        return
    fm = m.group(1)
    name_m = re.search(r"^name:\s*(.+)$", fm, re.M)
    desc_m = re.search(r"^description:\s*(.+)$", fm, re.M)
    if not name_m or not name_m.group(1).strip():
        errors.append("SKILL.md frontmatter is missing `name`.")
    else:
        name_val = name_m.group(1).strip().strip("\"'")
        if name_val != SKILL_DIR.name:
            errors.append(
                f"SKILL.md frontmatter name `{name_val}` does not match folder `{SKILL_DIR.name}`."
            )
    if not desc_m or not desc_m.group(1).strip():
        errors.append("SKILL.md frontmatter is missing `description`.")
    else:
        desc_val = desc_m.group(1).strip().lower()
        if "use when" not in desc_val and "use whenever" not in desc_val:
            errors.append(
                "SKILL.md frontmatter `description` must state when to use the skill (`Use when...` / `Use whenever...`)."
            )


def check_orphan_references(errors: list[str]) -> None:
    skill_text = SKILL_MD.read_text(encoding="utf-8")
    for ref in sorted(REFS_DIR.glob("*.md")):
        rel = f"references/{ref.name}"
        if rel not in skill_text:
            errors.append(f"Orphan reference file not linked in SKILL.md: {rel}")


def check_links_and_sections(
    md_files: list[Path],
    slugs_by_file: dict[Path, set[str]],
    h2_nums_by_file: dict[Path, set[int]],
    errors: list[str],
) -> None:
    for md in md_files:
        rel = md.relative_to(SKILL_DIR)
        text = md.read_text(encoding="utf-8")

        for m in re.finditer(r"\[([^\]]+)\]\(([^)]+)\)", text):
            target = m.group(2).strip()
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if "#" in target:
                path_part, frag = target.split("#", 1)
            else:
                path_part, frag = target, None
            resolved = (md.parent / path_part).resolve() if path_part else md.resolve()
            if not resolved.exists():
                errors.append(f"{rel}: broken file link `{target}`")
                continue
            if frag and resolved in slugs_by_file:
                if frag not in slugs_by_file[resolved]:
                    errors.append(f"{rel}: broken anchor `#{frag}` in `{target}`")

        for m in re.finditer(r"Section\s+(\d+)\s+of\s+\[[^\]]+\]\(([^)#]+)\)", text):
            sec_num = int(m.group(1))
            resolved = (md.parent / m.group(2).strip()).resolve()
            if resolved in h2_nums_by_file and sec_num not in h2_nums_by_file[resolved]:
                errors.append(
                    f"{rel}: prose reference `Section {sec_num}` not found in `{m.group(2)}`"
                )

        for m in re.finditer(r"\[[^\]]+\]\(([^)#]+)\)\s*\([^)]*in\s+Section\s+(\d+)", text):
            resolved = (md.parent / m.group(1).strip()).resolve()
            sec_num = int(m.group(2))
            if resolved in h2_nums_by_file and sec_num not in h2_nums_by_file[resolved]:
                errors.append(
                    f"{rel}: prose reference `Section {sec_num}` not found in `{m.group(1)}`"
                )

        for m in re.finditer(r"\(Section\s+(\d+)\)", text):
            sec_num = int(m.group(1))
            if sec_num not in h2_nums_by_file[md.resolve()]:
                errors.append(
                    f"{rel}: same-file reference `(Section {sec_num})` does not match any `## {sec_num}.` heading"
                )


def check_provenance_tags(md_files: list[Path], errors: list[str]) -> None:
    tag_re = re.compile(r"`\[([^\]]+)\]`")
    required_tagged = {
        "references/general-best-practices.md": "Generic best practice",
        "references/elicitation-interview.md": "Elicitation technique",
        "references/pdf-template.md": "Generic best practice",
    }
    found_in_file: dict[str, set[str]] = {}

    for md in md_files:
        rel = str(md.relative_to(SKILL_DIR))
        found_in_file[rel] = set()
        for idx, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
            for m in tag_re.finditer(line):
                tag = m.group(1)
                if tag in {
                    "brackets",
                    "X%",
                    "N services",
                    "sic",
                    "needs metric",
                    "needs verification / metric",
                    "bracketed",
                    "bracketed placeholder",
                }:
                    continue
                if tag in CANONICAL_EXACT_TAGS or any(
                    tag.startswith(p) for p in CANONICAL_PREFIX_TAGS
                ):
                    found_in_file[rel].add(tag)
                else:
                    errors.append(f"{rel}:{idx}: unrecognized provenance tag `[{tag}]`")

    for rel_path, expected_prefix in required_tagged.items():
        tags = found_in_file.get(rel_path, set())
        if not any(t == expected_prefix or t.startswith(expected_prefix) for t in tags):
            errors.append(f"{rel_path}: missing required provenance tag `{expected_prefix}`")


def check_no_attribution(md_files: list[Path], errors: list[str]) -> None:
    check_files = list(md_files)
    if EVALS_DIR.exists():
        check_files.extend(sorted(EVALS_DIR.rglob("*.md")))
    for path in check_files:
        rel = path.relative_to(REPO_ROOT)
        for idx, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for pat, label in BANNED_ATTRIBUTION_PATTERNS:
                if re.search(pat, line, re.I):
                    errors.append(f"{rel}:{idx}: banned source attribution ({label})")


def check_unslop(md_files: list[Path], errors: list[str]) -> None:
    for md in md_files:
        rel = md.relative_to(SKILL_DIR)
        in_fence = False
        for idx, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if any(q in line for q in ("“", "”", "‘", "’")):
                errors.append(f"{rel}:{idx}: curly quote found (unslop #19)")
            if not in_fence and "→" in line:
                errors.append(f"{rel}:{idx}: arrow symbol `→` in prose (unslop #33)")
            for word in BANNED_AI_VOCAB:
                if re.search(rf"\b{word}\w*\b", line, re.I):
                    errors.append(f"{rel}:{idx}: banned AI vocabulary `{word}` (unslop #7)")


def _git_read_baseline_corpus() -> str | None:
    try:
        res = subprocess.run(
            ["git", "rev-parse", "--verify", f"{BASELINE_COMMIT}^{{commit}}"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode != 0:
            return None
        ls = subprocess.run(
            ["git", "ls-tree", "-r", "--name-only", BASELINE_COMMIT, ".cursor/skills/cv-advisor"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        chunks: list[str] = []
        for rel in ls.stdout.splitlines():
            if not rel.endswith(".md"):
                continue
            show = subprocess.run(
                ["git", "show", f"{BASELINE_COMMIT}:{rel}"],
                cwd=REPO_ROOT,
                capture_output=True,
                text=True,
                check=True,
            )
            chunks.append(show.stdout)
        return "\n".join(chunks)
    except OSError:
        return None


def _normalize_content(text: str) -> str:
    t = text.lower()
    t = re.sub(r"\([^)]*andreas[^)]*\)", "", t)
    t = re.sub(r"andreas'?s?\s+", "", t)
    t = re.sub(r"[^\w\s%.,+/-]", " ", t)
    t = re.sub(r"\s+", " ", t)
    return t


def check_lost_content(md_files: list[Path], errors: list[str]) -> str:
    current_raw = "\n".join(p.read_text(encoding="utf-8") for p in md_files)
    current_norm = _normalize_content(current_raw)

    for src in REQUIRED_DATA_SOURCES:
        if src.lower() not in current_raw.lower():
            errors.append(f"Lost-content check: missing data source `{src}`")

    baseline_raw = _git_read_baseline_corpus()
    if baseline_raw is None:
        return "skipped (baseline commit not in git)"

    # 1. Every percentage (e.g. 74%, 4.5%, 35.5%) from baseline must remain
    baseline_pcts = set(re.findall(r"\b\d+(?:\.\d+)?%", baseline_raw))
    # Ignore the 61%/52% audience-poll distractor guesses if poll trivia was trimmed
    poll_distractors = {"61%", "52%"}
    current_pcts = set(re.findall(r"\b\d+(?:\.\d+)?%", current_raw))
    missing_pcts = sorted(baseline_pcts - current_pcts - poll_distractors)
    for pct in missing_pcts:
        errors.append(f"Lost-content check: percentage `{pct}` from {BASELINE_COMMIT} missing")

    # 2. Every comma-formatted sample size (e.g. 15,133; 14,977; 1,992; 5,965; 10,000) must remain
    baseline_big_nums = set(re.findall(r"\b\d{1,3},\d{3}\b", baseline_raw))
    current_big_nums = set(re.findall(r"\b\d{1,3},\d{3}\b", current_raw))
    for num in sorted(baseline_big_nums - current_big_nums):
        errors.append(f"Lost-content check: sample size `{num}` from {BASELINE_COMMIT} missing")

    # 3. Every distinct `[Generic best practice]` or `[Elicitation technique...]` bold rule lead-in
    #    from baseline must still appear in normalized current content (ignoring pointer-only summaries).
    rule_re = re.compile(
        r"^\s*[-*]\s+(?:\[[ x]\]\s+)?\*\*([^*]{4,80})\*\*[^`\n]*`\[(Generic best practice|Elicitation technique[^\]]*)\]`",
        re.M,
    )
    baseline_rules = sorted({m.group(1).strip() for m in rule_re.finditer(baseline_raw)})
    missing_rules = []
    for rule in baseline_rules:
        norm_rule = _normalize_content(rule).strip(" :")
        if not norm_rule:
            continue
        if norm_rule not in current_norm:
            missing_rules.append(rule)
    for rule in missing_rules:
        errors.append(
            f"Lost-content check: tagged rule `{rule}` from {BASELINE_COMMIT} missing"
        )

    return (
        f"verified vs {BASELINE_COMMIT} "
        f"({len(baseline_pcts - poll_distractors)} percentages, "
        f"{len(baseline_big_nums)} sample sizes, "
        f"{len(baseline_rules)} tagged rules, "
        f"{len(REQUIRED_DATA_SOURCES)} data sources)"
    )


def check_pdf_template(errors: list[str]) -> str:
    html_path = TEMPLATES_DIR / "resume-template.html"
    tpl_pdf = TEMPLATES_DIR / "resume-template.pdf"
    ex_pdf = TEMPLATES_DIR / "example-filled.pdf"
    doc_path = REFS_DIR / "pdf-template.md"

    for p in (html_path, tpl_pdf, ex_pdf, doc_path):
        if not p.exists():
            errors.append(f"PDF template check: missing required file `{p.relative_to(SKILL_DIR)}`")
        elif p.suffix == ".pdf" and p.stat().st_size == 0:
            errors.append(f"PDF template check: empty PDF `{p.relative_to(SKILL_DIR)}`")
    if not html_path.exists() or not doc_path.exists():
        return "failed (missing files)"

    html_raw = html_path.read_text(encoding="utf-8")

    # Verify balanced OPTIONAL and REPEAT comment markers
    for kind in ("OPTIONAL", "REPEAT"):
        opens = re.findall(rf"<!--\s*{kind}:\s*([a-z][a-z0-9_]*)\b[^>]*-->", html_raw)
        closes = re.findall(rf"<!--\s*END {kind}:\s*([a-z][a-z0-9_]*)\s*-->", html_raw)
        for name in sorted(set(opens) - set(closes)):
            errors.append(f"PDF template check: unclosed `<!-- {kind}: {name} -->` marker")
        for name in sorted(set(closes) - set(opens)):
            errors.append(f"PDF template check: unmatched `<!-- END {kind}: {name} -->` marker")

    html_no_style = re.sub(r"<style\b[^>]*>.*?</style>", "", html_raw, flags=re.S | re.I)
    html_no_comments = re.sub(r"<!--.*?-->", "", html_no_style, flags=re.S)

    raw_braces = re.findall(r"\{([^}]+)\}", html_no_comments)
    tpl_placeholders: set[str] = set()
    for token in raw_braces:
        if re.fullmatch(r"[a-z][a-z0-9_]*", token):
            tpl_placeholders.add(token)
        else:
            errors.append(
                f"PDF template check: malformed placeholder `{{{token}}}` in resume-template.html"
            )

    doc_raw = doc_path.read_text(encoding="utf-8")
    doc_placeholders = set(
        re.findall(r"^\|\s*\*\*[^|]+\*\*\s*\|\s*`\{([a-z][a-z0-9_]*)\}`\s*\|", doc_raw, flags=re.M)
    )

    undocumented = sorted(tpl_placeholders - doc_placeholders)
    missing_from_tpl = sorted(doc_placeholders - tpl_placeholders)
    for ph in undocumented:
        errors.append(
            f"PDF template check: placeholder `{{{ph}}}` in resume-template.html is not documented in references/pdf-template.md"
        )
    for ph in missing_from_tpl:
        errors.append(
            f"PDF template check: documented placeholder `{{{ph}}}` in references/pdf-template.md not found in resume-template.html"
        )

    # When poppler tools are available, verify example-filled.pdf page count and zero leftover braces
    pdf_notes: list[str] = []
    if ex_pdf.exists():
        try:
            info = subprocess.run(
                ["pdfinfo", str(ex_pdf)], capture_output=True, text=True, check=False
            )
            if info.returncode == 0:
                m = re.search(r"^Pages:\s+(\d+)", info.stdout, re.M)
                if m:
                    pages = int(m.group(1))
                    if not (1 <= pages <= 2):
                        errors.append(
                            f"PDF template check: example-filled.pdf has {pages} pages (expected 1-2)"
                        )
                    pdf_notes.append(f"example={pages}p")
        except OSError:
            pass
        try:
            txt = subprocess.run(
                ["pdftotext", str(ex_pdf), "-"], capture_output=True, text=True, check=False
            )
            if txt.returncode == 0:
                leftovers = re.findall(r"\{[a-zA-Z0-9_ -]+\}", txt.stdout)
                if leftovers:
                    errors.append(
                        f"PDF template check: leftover placeholders in example-filled.pdf: {leftovers}"
                    )
                pdf_notes.append("0 leftover braces")
        except OSError:
            pass

    suffix = f", {', '.join(pdf_notes)}" if pdf_notes else ""
    return f"{len(tpl_placeholders)} placeholders matched{suffix}"


def main() -> int:
    errors: list[str] = []
    md_files = sorted([SKILL_MD] + list(REFS_DIR.glob("*.md")))
    slugs_by_file: dict[Path, set[str]] = {}
    h2_nums_by_file: dict[Path, set[int]] = {}
    for md in md_files:
        if md.exists():
            slugs, h2_nums = parse_headings(md)
            slugs_by_file[md.resolve()] = slugs
            h2_nums_by_file[md.resolve()] = h2_nums

    check_frontmatter(errors)
    check_orphan_references(errors)
    check_links_and_sections(md_files, slugs_by_file, h2_nums_by_file, errors)
    check_provenance_tags(md_files, errors)
    check_no_attribution(md_files, errors)
    lost_summary = check_lost_content(md_files, errors)
    check_unslop(md_files, errors)
    tpl_summary = check_pdf_template(errors)

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} issue(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"VALIDATION PASSED: {len(md_files)} markdown files checked "
        f"(frontmatter, links, anchors, section refs, provenance tags, no attribution, "
        f"lost-content [{lost_summary}], unslop, pdf-template [{tpl_summary}])."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
