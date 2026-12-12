#!/usr/bin/env python3
"""Repository hygiene, link, frontmatter, and security validator for marketing-skills."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

TEXT_EXTENSIONS = {".md", ".py", ".yml", ".yaml", ".json", ".txt"}
TEXT_NAMES = {"LICENSE", ".gitattributes"}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
URI_INJECTION_RE = re.compile(
    r"\]\(\s*(?:javascript|data):|href\s*=\s*['\"]?\s*(?:javascript|data):",
    re.IGNORECASE,
)
PROMPT_HIJACK_RE = re.compile(
    r"\bignore\s+(?:previous|all)\s+instructions\b",
    re.IGNORECASE,
)


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def parse_frontmatter(text: str) -> tuple[dict | None, str, str | None]:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        return None, "", "missing or malformed YAML frontmatter"
    raw_fm = m.group(1)
    try:
        data = yaml.safe_load(raw_fm)
    except yaml.YAMLError as exc:
        return None, raw_fm, f"invalid YAML: {exc}"
    if not isinstance(data, dict):
        return None, raw_fm, "frontmatter must be a YAML mapping"
    return data, raw_fm, None


def is_moved_stub(data: dict) -> bool:
    meta = data.get("metadata")
    return data.get("status") == "moved" or (
        isinstance(meta, dict) and meta.get("status") == "moved"
    )


def gh_slug(heading: str) -> str:
    s = heading.strip().lower()
    s = re.sub(r"[`*_~]", "", s)
    s = re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", s)
    s = re.sub(r"[^\w\s-]", "", s)
    return re.sub(r"\s", "-", s)


def extract_anchors(path: Path, cache: dict[Path, set[str]]) -> set[str]:
    if path in cache:
        return cache[path]
    counts: dict[str, int] = {}
    anchors: set[str] = set()
    in_code = False
    for line in path.read_text("utf-8").splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = re.match(r"^#{1,6}\s+(.+)$", line)
        if m:
            slug = gh_slug(m.group(1))
            n = counts.get(slug, 0)
            counts[slug] = n + 1
            anchors.add(slug if n == 0 else f"{slug}-{n}")
    cache[path] = anchors
    return anchors


def collect_doc_markdown_files() -> list[Path]:
    files = [ROOT / "README.md", ROOT / "CONTRIBUTING.md"]
    for folder in ("docs", "templates", "skills"):
        base = ROOT / folder
        if base.exists():
            files.extend(sorted(base.rglob("*.md")))
    return [p for p in files if p.exists()]


def main() -> int:
    errors: list[str] = []
    files_checked = 0

    # 1. Keep skills/ strictly Markdown-only
    for p in sorted(SKILLS_DIR.rglob("*")):
        if p.is_file() and p.suffix != ".md":
            errors.append(f"[skills-non-md] {rel(p)}: only .md files allowed under skills/")

    # 2. Enforce LF line endings and trailing newline across repo text files
    for p in sorted(ROOT.rglob("*")):
        if ".git" in p.parts or not p.is_file():
            continue
        if p.suffix in TEXT_EXTENSIONS or p.name in TEXT_NAMES:
            files_checked += 1
            raw = p.read_bytes()
            if b"\r\n" in raw:
                errors.append(f"[crlf] {rel(p)}: contains CRLF line endings")
            if raw and not raw.endswith(b"\n"):
                errors.append(f"[eof-newline] {rel(p)}: missing trailing newline")

    # 3. Validate SKILL.md frontmatter and index active vs moved skills
    active_skills: dict[str, Path] = {}
    moved_stubs: dict[str, Path] = {}
    seen_names: dict[str, Path] = {}
    skill_data: dict[Path, tuple[dict, str]] = {}

    for p in sorted(SKILLS_DIR.rglob("SKILL.md")):
        text = p.read_text("utf-8")
        data, raw_fm, err = parse_frontmatter(text)
        if err:
            errors.append(f"[yaml] {rel(p)}: {err}")
            continue
        assert data is not None
        skill_data[p] = (data, text)

        name = data.get("name")
        desc = data.get("description")
        if not isinstance(name, str) or not name or len(name) > 64 or not NAME_RE.match(name):
            errors.append(f"[name] {rel(p)}: invalid skill name {name!r}")
        else:
            if name in seen_names:
                errors.append(
                    f"[duplicate-name] {rel(p)}: {name!r} duplicates {rel(seen_names[name])}"
                )
            seen_names[name] = p
            if is_moved_stub(data):
                moved_stubs[name] = p
            else:
                active_skills[name] = p

        if not isinstance(desc, str) or not desc.strip():
            errors.append(f"[description] {rel(p)}: missing or empty description")
        else:
            for fm_line in raw_fm.splitlines():
                if fm_line.startswith("description:"):
                    val = fm_line[len("description:") :].lstrip()
                    if val and val[0] not in ("'", '"', "|", ">") and " #" in val:
                        errors.append(
                            f"[yaml-comment] {rel(p)}: unquoted description contains ' #'"
                        )

    moved_names = set(moved_stubs.keys())
    moved_bold_re = (
        re.compile(r"\*\*(" + "|".join(re.escape(n) for n in sorted(moved_names)) + r")\*\*")
        if moved_names
        else None
    )

    # 4. Active SKILL.md checks (moved stubs, Related Skills resolution)
    for p, (data, text) in skill_data.items():
        if is_moved_stub(data):
            continue
        if moved_bold_re:
            for idx, line in enumerate(text.splitlines(), 1):
                for m in moved_bold_re.finditer(line):
                    errors.append(
                        f"[moved-stub-ref] {rel(p)}:{idx}: references moved stub **{m.group(1)}**"
                    )
        rel_sec = re.search(r"## Related Skills\n(.*?)(?=\n## |\Z)", text, re.DOTALL)
        if rel_sec:
            for line in rel_sec.group(1).splitlines():
                stripped = line.strip()
                if not stripped.startswith("- "):
                    continue
                if "](" in stripped and not stripped.startswith("- **"):
                    continue
                prefix = stripped.split(":", 1)[0].split("—", 1)[0]
                for cited in re.findall(r"\*\*([a-z0-9-]+)\*\*", prefix):
                    if cited not in active_skills:
                        kind = "moved stub" if cited in moved_stubs else "unknown skill"
                        errors.append(
                            f"[related-skills] {rel(p)}: Related Skills bullet references {kind} **{cited}**"
                        )

    # 5. skills/**/*.md checks (.context/ removal and Primary references formatting)
    for p in sorted(SKILLS_DIR.rglob("*.md")):
        text = p.read_text("utf-8")
        if ".context/" in text:
            errors.append(f"[context-path] {rel(p)}: still references '.context/'")
        pref_sec = re.search(r"## Primary references\n(.*?)(?=\n## |\Z)", text, re.DOTALL)
        if pref_sec:
            for line in pref_sec.group(1).splitlines():
                s = line.strip()
                if s.startswith("- ") and ("https://" in s or "http://" in s) and "](" not in s:
                    errors.append(
                        f"[bare-ref-url] {rel(p)}: bare URL bullet in Primary references: {s[:80]}"
                    )

    # 6. Repo-wide Markdown hygiene, GFM tables, local links/anchors, and security checks
    anchor_cache: dict[Path, set[str]] = {}
    for p in collect_doc_markdown_files():
        text = p.read_text("utf-8")
        if CJK_RE.search(text):
            errors.append(f"[cjk] {rel(p)}: contains CJK characters")
        if URI_INJECTION_RE.search(text):
            errors.append(f"[uri-injection] {rel(p)}: unsafe javascript:/data: link URI")
        if rel(p) != "docs/SECURITY.md" and PROMPT_HIJACK_RE.search(text):
            errors.append(f"[prompt-hijack] {rel(p)}: contains 'ignore previous/all instructions'")

        in_code = False
        in_table = False
        expected_cols = 0
        for idx, line in enumerate(text.splitlines(), 1):
            s = line.strip()
            if s.startswith("```"):
                in_code = not in_code
                in_table = False
                continue
            if in_code:
                continue

            if s.startswith("|") and s.endswith("|") and len(s) > 1:
                cols = len(re.split(r"(?<!\\)\|", s[1:-1]))
                if not in_table:
                    in_table = True
                    expected_cols = cols
                elif cols != expected_cols:
                    errors.append(
                        f"[gfm-table] {rel(p)}:{idx}: expected {expected_cols} cols, found {cols}"
                    )
            else:
                in_table = False
                expected_cols = 0

            no_code_line = INLINE_CODE_RE.sub("", line)
            for raw_target in LINK_RE.findall(no_code_line):
                target = raw_target.strip().split()[0]
                if (
                    not target
                    or target in {"URL", "url"}
                    or target.startswith(("http://", "https://", "mailto:"))
                ):
                    continue
                if target.startswith("#"):
                    if target[1:] not in extract_anchors(p, anchor_cache):
                        errors.append(f"[anchor] {rel(p)}:{idx}: missing self anchor {target}")
                    continue
                path_part, _, frag = target.partition("#")
                resolved = (p.parent / path_part).resolve()
                if not resolved.exists():
                    errors.append(f"[link] {rel(p)}:{idx}: missing target {target}")
                elif frag and resolved.is_file() and resolved.suffix == ".md":
                    if frag not in extract_anchors(resolved, anchor_cache):
                        errors.append(
                            f"[anchor] {rel(p)}:{idx}: missing anchor #{frag} in {path_part}"
                        )

    print(
        f"Summary: total_skills={len(seen_names)} active_skills={len(active_skills)} "
        f"moved_stubs={len(moved_stubs)} files_checked={files_checked} errors={len(errors)}"
    )
    if errors:
        for err in errors:
            print("ERROR:", err)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
