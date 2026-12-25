import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

FRONTMATTER = re.compile(r"\A---[ \t]*\n(.*?)^---[ \t]*$", re.MULTILINE | re.DOTALL)
INLINE_LINK = re.compile(r'(?<!!)\[[^\]\n]+\]\((<[^>\n]+>|[^\s)]+)(?: +"[^"\n]*")?\)')
TOOL_ALIASES = frozenset({"read", "search", "edit", "execute", "web", "agent", "todo"})


def read_frontmatter(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER.match(text)
    if not match:
        raise ValueError("missing YAML frontmatter")
    if not text[match.end():].strip():
        raise ValueError("missing agent instructions")

    header = yaml.safe_load(match[1])
    if not isinstance(header, dict) or any(not isinstance(key, str) for key in header):
        raise ValueError("frontmatter must be a YAML mapping with string keys")
    node = yaml.compose(match[1], Loader=yaml.SafeLoader)
    if isinstance(node, yaml.MappingNode) and len(node.value) != len(header):
        raise ValueError("duplicate YAML frontmatter keys")
    return header


def validate(root: Path) -> list[str]:
    agents = sorted((root / "agents").glob("*.agent.md"))
    if not agents:
        return ["agents/: no .agent.md files found"]

    errors: list[str] = []
    names: dict[str, str] = {}
    for path in agents:
        label = path.relative_to(root).as_posix()
        try:
            header = read_frontmatter(path)
        except (OSError, ValueError, yaml.YAMLError) as exc:
            errors.append(f"{label}: {exc}")
            continue

        name = header.get("name")
        if not isinstance(name, str) or not name.strip():
            errors.append(f"{label}: name must be a non-empty string")
        elif (key := name.strip().casefold()) in names:
            errors.append(f"{label}: duplicate display name {name!r} (also in {names[key]})")
        else:
            names[key] = label

        description = header.get("description")
        if not isinstance(description, str) or not description.strip():
            errors.append(f"{label}: description must be a non-empty string")

        if "tools" in header:
            tools = header["tools"]
            if not isinstance(tools, list) or not tools or not all(isinstance(tool, str) for tool in tools):
                errors.append(f"{label}: tools must be a non-empty list of strings")
            else:
                unknown = sorted(set(tools) - TOOL_ALIASES)
                if unknown:
                    errors.append(f"{label}: unsupported Copilot tool aliases: {', '.join(unknown)}")
                if len(set(tools)) != len(tools):
                    errors.append(f"{label}: duplicate tool aliases")

    readme = root / "README.md"
    try:
        text = readme.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return errors + [f"README.md: {exc}"]

    linked_paths: set[Path] = set()
    for raw in INLINE_LINK.findall(text):
        url = urlsplit(raw.removeprefix("<").removesuffix(">"))
        if url.scheme or url.netloc or not url.path:
            continue
        target = (root / unquote(url.path)).resolve()
        if not target.is_relative_to(root.resolve()) or not target.exists():
            errors.append(f"README.md: broken local link: {raw}")
        else:
            linked_paths.add(target)

    for path in agents:
        if path.resolve() not in linked_paths:
            errors.append(f"README.md: missing link to {path.relative_to(root).as_posix()}")
    return errors


def main() -> int:
    errors = validate(Path(__file__).resolve().parents[1])
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Agent files and README links are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
