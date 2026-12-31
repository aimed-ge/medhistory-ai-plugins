#!/usr/bin/env python3
"""Keeps every platform's plugin folder complete and in agreement, and builds the ZIP for OpenAI's plugin portal.

    python3 scripts/package.py sync      # copy the shared files into plugins/, and two platforms' manifests to the root
    python3 scripts/package.py check     # every copy matches its source, and every manifest is within the limits
    python3 scripts/package.py build     # check, then dist/medhistory-openai-<version>.zip

Standard library only. The limits are the platforms' published submission limits; each platform's own validator
(`claude plugin validate`, `agy plugin validate`, OpenAI's upload) still has the last word.
"""
import json
import re
import shutil
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Each platform's folder: the files edited there, where its icon goes, and its rows in the README's install tables.
PLATFORMS = {
    "claude": {"own": [".claude-plugin/plugin.json", ".mcp.json"], "icon": ".claude-plugin/icon.png", "rows": ["Claude", "Claude Code"]},
    "chatgpt": {"own": ["plugin.json", "mcp.json"], "icon": "assets/icon.png", "rows": ["ChatGPT", "Codex CLI"]},
    "gemini": {"own": ["gemini-extension.json"], "icon": None, "rows": ["Gemini CLI"]},
    "antigravity": {"own": ["plugin.json", "mcp_config.json"], "icon": "assets/icon.png", "rows": ["Google Antigravity"]},
}
FOLDERS = {platform: f"plugins/{platform}/medhistory" for platform in PLATFORMS}
CLAUDE, OPENAI, GEMINI, ANTIGRAVITY = (f"{FOLDERS[p]}/{PLATFORMS[p]['own'][0]}" for p in PLATFORMS)
OPENAI_MCP = f"{FOLDERS['chatgpt']}/mcp.json"
# Gemini CLI and Antigravity install from a repository's address and read its root, where skills/ and assets/ already are.
ROOT_COPIES = {
    "gemini-extension.json": GEMINI,
    ".antigravity-plugin/plugin.json": ANTIGRAVITY,
    "mcp_config.json": f"{FOLDERS['antigravity']}/mcp_config.json",
}
# What a plugin folder's README leaves out: the maintainers' section, and the note on the Gemini app except for Gemini.
MAINTAINERS = re.compile(r"^## For maintainers\n.*?(?=^## )", re.M | re.S)
GEMINI_APP_NOTE = re.compile(r"^(The Gemini app|Gemini-ს აპი) .*?\n\n", re.M | re.S)
ASSISTANTS = {"claude": "claude", "chatgpt": "chatgpt|codex", "gemini": "gemini", "antigravity": "antigravity"}
SYSTEM_FILES = {".DS_Store", "Thumbs.db"}
OPENAI_CATEGORIES = {
    "Productivity", "Creativity", "Developer Tools", "Business & Operations", "Data & Analytics", "Communication",
    "Education & Research", "Security", "Finance", "Healthcare", "Travel", "Entertainment", "Other",
}
# The skills are shared by every assistant, so none may be named, and OpenAI refuses a link to a purchase page.
FORBIDDEN_IN_SKILLS = re.compile(r"\b(claude|chatgpt|codex|gemini|antigravity)\b|medhistory\.ge/(plans|pricing|checkout)", re.I)

errors: list[str] = []


def expect(ok: bool, message: str) -> None:
    if not ok:
        errors.append(message)


def load(path: str) -> dict:
    try:
        return json.loads((ROOT / path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        errors.append(f"{path}: {e}")
        return {}


def limit(where: str, value, most: int) -> None:
    expect(isinstance(value, str) and value.strip() != "", f"{where}: missing")
    expect(len(value or "") <= most, f"{where}: {len(value or '')} characters, at most {most}")


def frontmatter(path: Path) -> dict[str, str]:
    """`key: value` and folded `key: >` blocks — all a SKILL.md here uses."""
    parts = path.read_text(encoding="utf-8").split("---\n", 2)
    if len(parts) != 3 or parts[0] != "":
        return {}
    fields: dict[str, str] = {}
    key = ""
    for line in parts[1].splitlines():
        match = re.match(r"([A-Za-z][\w-]*):\s*(.*)$", line)
        if match:
            key, value = match.groups()
            fields[key] = "" if value in (">", ">-") else value.strip("\"'")
        elif key:
            fields[key] = f"{fields[key]} {line.strip()}".strip()
    return fields


def readme_for(platform: str) -> str:
    """The root README with only this platform's install steps."""
    text = MAINTAINERS.sub("", (ROOT / "README.md").read_text(encoding="utf-8"))
    if platform != "gemini":
        text = GEMINI_APP_NOTE.sub("", text)
    rows = PLATFORMS[platform]["rows"]
    lines = text.splitlines(keepends=True)
    return "".join(line for line in lines if not (row := re.match(r"\| \*\*(.+?)\*\*", line)) or row.group(1) in rows)


def copies() -> dict[str, bytes]:
    """Every generated file and what it must contain."""
    skills = sorted(p for p in (ROOT / "skills").rglob("*") if p.is_file() and not p.name.startswith("."))
    made: dict[str, bytes] = {}
    for platform, folder in FOLDERS.items():
        made[f"{folder}/README.md"] = readme_for(platform).encode()
        made[f"{folder}/LICENSE"] = (ROOT / "LICENSE").read_bytes()
        if PLATFORMS[platform]["icon"]:
            made[f"{folder}/{PLATFORMS[platform]['icon']}"] = (ROOT / "assets/icon.png").read_bytes()
        for path in skills:
            made[f"{folder}/{path.relative_to(ROOT).as_posix()}"] = path.read_bytes()
    for target, source in ROOT_COPIES.items():
        made[target] = (ROOT / source).read_bytes()
    return made


def sync() -> None:
    made = copies()
    for folder in FOLDERS.values():
        old = ROOT / folder / "skills"  # only copies live here, so a skill removed from the root goes from here too
        if old.is_symlink():
            old.unlink()
        elif old.is_dir():
            shutil.rmtree(old)
    for path, content in made.items():
        target = ROOT / path
        if target.is_symlink():
            target.unlink()
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    print(f"synced: {len(made)} files")
    check()


def check_copies() -> None:
    made = copies()
    for path, content in made.items():
        target = ROOT / path
        if not target.is_file():
            errors.append(f"{path}: missing, run sync")
        elif target.read_bytes() != content:
            errors.append(f"{path}: differs from its source, run sync")

    for platform, folder in FOLDERS.items():
        expected = {f"{folder}/{own}" for own in PLATFORMS[platform]["own"]} | {p for p in made if p.startswith(f"{folder}/")}
        found = {p.relative_to(ROOT).as_posix() for p in (ROOT / folder).rglob("*") if not p.is_dir() and p.name not in SYSTEM_FILES}
        for path in sorted(found - expected):
            errors.append(f"{path}: does not belong in this plugin folder")
        readme = made[f"{folder}/README.md"].decode()
        others = "|".join(names for other, names in ASSISTANTS.items() if other != platform)
        for match in re.finditer(rf"\b({others})\b", readme, re.I):
            errors.append(f"{folder}/README.md: must not name {match.group(0)!r}")
        for row in PLATFORMS[platform]["rows"]:
            expect(f"| **{row}**" in readme, f"README.md: no install row for {row}")

    for folder in ("plugins", "skills", "assets"):
        for path in (ROOT / folder, *(ROOT / folder).rglob("*")):
            expect(not path.is_symlink(), f"{path.relative_to(ROOT).as_posix()}: symbolic link, needs a regular file")


def check_shared(manifests: dict[str, dict]) -> None:
    versions = {path: m.get("version") for path, m in manifests.items()}
    expect(len(set(versions.values())) == 1, f"versions differ: {versions}")
    expect(re.fullmatch(r"\d+\.\d+\.\d+", str(manifests[OPENAI].get("version"))) is not None, "version is not X.Y.Z")
    names = {path: m.get("name") for path, m in manifests.items()}
    expect(len(set(names.values())) == 1, f"names differ: {names}")

    urls = {
        path: load(path).get("mcpServers", {}).get("medhistory", {}).get(key)
        for path, key in {
            f"{FOLDERS['claude']}/.mcp.json": "url",
            OPENAI_MCP: "url",
            GEMINI: "httpUrl",
            f"{FOLDERS['antigravity']}/mcp_config.json": "url",
        }.items()
    }
    expect(len(set(urls.values())) == 1, f"MCP addresses differ: {urls}")
    expect(all(str(u).startswith("https://") for u in urls.values()), f"MCP addresses must be https: {urls}")

    for path, source in {
        ".claude-plugin/marketplace.json": f"./{FOLDERS['claude']}",
        ".agents/plugins/marketplace.json": {"source": "local", "path": f"./{FOLDERS['chatgpt']}"},
    }.items():
        listed = [(p.get("name"), p.get("source")) for p in load(path).get("plugins", [])]
        expect(listed == [(names[OPENAI], source)], f"{path}: lists {listed}")


def check_icon(where: str, folder: str, relative: str | None) -> None:
    path = ROOT / folder / (relative or "")
    if not relative or not path.is_file():
        errors.append(f"{where}: no file {relative}")
        return
    data = path.read_bytes()
    expect(data[:8] == b"\x89PNG\r\n\x1a\n", f"{where}: not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    expect(width == height and 128 <= width <= 4096, f"{where}: {width}x{height}, needs a square of 128 to 4096")
    expect(len(data) <= 5 * 1024 * 1024, f"{where}: over 5 MiB")


def check_skills() -> None:
    folders = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    expect(bool(folders), "skills/: empty")
    for folder in folders:
        path = folder / "SKILL.md"
        where = f"skills/{folder.name}"
        if not path.is_file():
            errors.append(f"{where}: no SKILL.md")
            continue
        fields = frontmatter(path)
        expect(fields.get("name") == folder.name, f"{where}: name is {fields.get('name')!r}")
        expect(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", folder.name) is not None and len(folder.name) <= 64, f"{where}: bad name")
        limit(f"{where}: description", fields.get("description"), 1024)
        text = path.read_text(encoding="utf-8")
        expect(len(text.splitlines()) <= 500, f"{where}: over 500 lines")
        for match in FORBIDDEN_IN_SKILLS.finditer(text):
            errors.append(f"{where}: must not contain {match.group(0)!r}")


def check_openai(manifest: dict) -> None:
    limit("plugin.json: description", manifest.get("description"), 1024)
    expect(len(manifest.get("keywords", [])) <= 25, "plugin.json: over 25 keywords")
    openai = manifest.get("extensions", {}).get("com.openai", {})
    ui = openai.get("interface", {})
    for field, most in {"displayName": 30, "shortDescription": 30, "longDescription": 4000, "developerName": 80}.items():
        limit(f"plugin.json: {field}", ui.get(field), most)
    for field in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        limit(f"plugin.json: {field}", ui.get(field), 1024)
        expect(str(ui.get(field)).startswith("https://"), f"plugin.json: {field} must be https")
    expect(ui.get("category") in OPENAI_CATEGORIES, f"plugin.json: unknown category {ui.get('category')!r}")
    prompts = ui.get("defaultPrompt", [])
    expect(len(prompts) <= 3 and len(set(prompts)) == len(prompts), "plugin.json: at most 3 different defaultPrompt")
    for prompt in prompts:
        limit("plugin.json: defaultPrompt", prompt, 128)
    capabilities = ui.get("capabilities", [])
    expect(len(capabilities) <= 20 and all(len(c) <= 120 for c in capabilities), "plugin.json: capabilities over the limit")
    for field in ("composerIcon", "logo"):
        check_icon(f"plugin.json: {field}", FOLDERS["chatgpt"], ui.get(field))
    expect((ROOT / FOLDERS["chatgpt"] / openai.get("onboardingSkill", "-")).is_file(), "plugin.json: onboardingSkill has no file")

    review = openai.get("review", {})
    cases = review.get("test_cases", {})
    expect(len(cases.get("positive", [])) == 5, "plugin.json: needs exactly 5 positive test cases")
    expect(len(cases.get("negative", [])) == 3, "plugin.json: needs exactly 3 negative test cases")
    for case in cases.get("positive", []):
        for field in ("description", "prompt", "tools_triggered", "expected_behavior"):
            limit(f"plugin.json: positive case {field}", case.get(field), 4000)
    for case in cases.get("negative", []):
        for field in ("description", "prompt"):
            limit(f"plugin.json: negative case {field}", case.get(field), 4000)
    for field in ("test_credentials", "reviewer_instructions"):
        expect(field not in json.dumps(manifest), f"plugin.json: {field} belongs in the portal, never in the package")
    for locale, text in openai.get("publication", {}).get("translations", {}).items():
        limit(f"plugin.json: {locale} subtitle", text.get("subtitle"), 30)
        limit(f"plugin.json: {locale} description", text.get("description"), 4000)

    server = load(OPENAI_MCP).get("mcpServers", {}).get("medhistory", {})
    auth = server.get("extensions", {}).get("com.openai", {}).get("auth", {})
    expect(auth.get("type") == "oauth" and auth.get("client", {}).get("mode") == "dcr", "mcp.json: auth must be oauth with dcr")
    for field in ("authorizationUrl", "tokenUrl", "registrationUrl"):
        expect(str(auth.get(field)).startswith("https://"), f"mcp.json: {field} must be https")


def check() -> dict:
    manifests = {path: load(path) for path in (CLAUDE, OPENAI, GEMINI, ANTIGRAVITY)}
    if not errors:
        check_copies()
        check_shared(manifests)
        check_icon(f"{CLAUDE}: icon", FOLDERS["claude"], manifests[CLAUDE].get("icon"))
        check_icon(f"{ANTIGRAVITY}: logo", FOLDERS["antigravity"], manifests[ANTIGRAVITY].get("logo"))
        expect(len(manifests[ANTIGRAVITY].get("suggestedPrompts", [])) <= 3, "Antigravity: over 3 prompts")
        check_skills()
        check_openai(manifests[OPENAI])
    if errors:
        print("\n".join(f"error: {e}" for e in errors), file=sys.stderr)
        sys.exit(1)
    print(f"ok: {manifests[OPENAI]['name']} {manifests[OPENAI]['version']}, "
          f"{len(list((ROOT / 'skills').glob('*/SKILL.md')))} skills, {len(FOLDERS)} plugin folders")
    return manifests[OPENAI]


def build() -> None:
    manifest = check()
    target = ROOT / "dist" / f"{manifest['name']}-openai-{manifest['version']}.zip"
    target.parent.mkdir(exist_ok=True)
    folder = ROOT / FOLDERS["chatgpt"]
    files = sorted(p for p in folder.rglob("*") if p.is_file() and not p.name.startswith("."))
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, path.relative_to(folder).as_posix())
    print(f"built: {target.relative_to(ROOT)} ({len(files)} files, {target.stat().st_size // 1024} KiB)")


if __name__ == "__main__":
    commands = {"sync": sync, "check": check, "build": build}
    if len(sys.argv) != 2 or sys.argv[1] not in commands:
        sys.exit(__doc__)
    commands[sys.argv[1]]()
