import os
import re
from datetime import date
from pathlib import Path

import yaml


def get_vault_path() -> Path:
    return Path(os.getenv("OBSIDIAN_VAULT_PATH"))


def collect_existing_tags() -> list[str]:
    """Scan all .md files in vault and collect unique tags."""
    vault = get_vault_path()
    tags = set()

    for md_file in vault.rglob("*.md"):
        try:
            content = md_file.read_text(encoding="utf-8")
            match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
            if not match:
                continue
            frontmatter = yaml.safe_load(match.group(1))
            if not frontmatter or "tags" not in frontmatter:
                continue
            raw = frontmatter["tags"]
            if isinstance(raw, list):
                tags.update(raw)
            elif isinstance(raw, str):
                tags.add(raw)
        except Exception:
            continue

    return sorted(tags)


def write_note(title: str, url: str, summary: str, tags: list[str]) -> Path:
    """Write a new markdown note to the vault."""
    vault = get_vault_path()
    today = date.today().isoformat()

    frontmatter = {
        "tags": tags,
        "repeat": "",
        "due_at": "",
        "source": url,
        "date": today,
    }
    fm_str = yaml.dump(frontmatter, allow_unicode=True, default_flow_style=False, sort_keys=False)
    # YAML dumps empty string as '' — strip quotes to match Obsidian template style
    fm_str = fm_str.replace("repeat: ''\n", "repeat:\n").replace("due_at: ''\n", "due_at:\n")

    content = f"---\n{fm_str}---\n\n# {title}\n\n{summary}\n"

    safe_title = re.sub(r'[\\/*?:"<>|]', "", title)[:80]
    filename = f"{today} {safe_title}.md"
    filepath = vault / filename

    filepath.write_text(content, encoding="utf-8")
    return filepath
