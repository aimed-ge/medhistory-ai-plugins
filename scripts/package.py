#!/usr/bin/env python3
"""Checks that every platform's manifest agrees, and builds the ZIP for OpenAI's plugin portal.

    python3 scripts/package.py check
    python3 scripts/package.py build     # check, then dist/medhistory-openai-<version>.zip

Standard library only. The limits are the platforms' published submission limits; each platform's own validator
(`claude plugin validate`, `agy plugin validate`, OpenAI's upload) still has the last word.
"""
import json
import re
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OPENAI_FILES = ["plugin.json", "mcp.json", "README.md", "LICENSE"]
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


def check_shared(manifests: dict[str, dict]) -> None:
    versions = {path: m.get("version") for path, m in manifests.items()}
    expect(len(set(versions.values())) == 1, f"versions differ: {versions}")
    expect(re.fullmatch(r"\d+\.\d+\.\d+", str(manifests["plugin.json"].get("version"))) is not None, "version is not X.Y.Z")
    names = {path: m.get("name") for path, m in manifests.items()}
    expect(len(set(names.values())) == 1, f"names differ: {names}")

    urls = {
        path: load(path).get("mcpServers", {}).get("medhistory", {}).get(key)
        for path, key in {".mcp.json": "url", "mcp.json": "url", "mcp_config.json": "url", "gemini-extension.json": "httpUrl"}.items()
    }
    expect(len(set(urls.values())) == 1, f"MCP addresses differ: {urls}")
    expect(all(str(u).startswith("https://") for u in urls.values()), f"MCP addresses must be https: {urls}")

    for path in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
        listed = [p.get("name") for p in load(path).get("plugins", [])]
        expect(listed == [names["plugin.json"]], f"{path}: lists {listed}")


def check_icon(where: str, relative: str | None) -> None:
    path = ROOT / (relative or "")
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
        check_icon(f"plugin.json: {field}", ui.get(field))
    expect((ROOT / openai.get("onboardingSkill", "-")).is_file(), "plugin.json: onboardingSkill has no file")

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

    server = load("mcp.json").get("mcpServers", {}).get("medhistory", {})
    auth = server.get("extensions", {}).get("com.openai", {}).get("auth", {})
    expect(auth.get("type") == "oauth" and auth.get("client", {}).get("mode") == "dcr", "mcp.json: auth must be oauth with dcr")
    for field in ("authorizationUrl", "tokenUrl", "registrationUrl"):
        expect(str(auth.get(field)).startswith("https://"), f"mcp.json: {field} must be https")


def check() -> dict:
    manifests = {
        path: load(path)
        for path in ("plugin.json", ".claude-plugin/plugin.json", ".antigravity-plugin/plugin.json", "gemini-extension.json")
    }
    if not errors:
        check_shared(manifests)
        check_icon(".claude-plugin/plugin.json: icon", manifests[".claude-plugin/plugin.json"].get("icon"))
        check_icon(".antigravity-plugin/plugin.json: logo", manifests[".antigravity-plugin/plugin.json"].get("logo"))
        expect(len(manifests[".antigravity-plugin/plugin.json"].get("suggestedPrompts", [])) <= 3, "Antigravity: over 3 prompts")
        check_skills()
        check_openai(manifests["plugin.json"])
    if errors:
        print("\n".join(f"error: {e}" for e in errors), file=sys.stderr)
        sys.exit(1)
    print(f"ok: {manifests['plugin.json']['name']} {manifests['plugin.json']['version']}, "
          f"{len(list((ROOT / 'skills').glob('*/SKILL.md')))} skills")
    return manifests["plugin.json"]


def build() -> None:
    manifest = check()
    target = ROOT / "dist" / f"{manifest['name']}-openai-{manifest['version']}.zip"
    target.parent.mkdir(exist_ok=True)
    files = [ROOT / f for f in OPENAI_FILES]
    for folder in ("assets", "skills"):
        files += sorted(p for p in (ROOT / folder).rglob("*") if p.is_file() and not p.name.startswith("."))
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, path.relative_to(ROOT).as_posix())
    print(f"built: {target.relative_to(ROOT)} ({len(files)} files, {target.stat().st_size // 1024} KiB)")


if __name__ == "__main__":
    commands = {"check": check, "build": build}
    if len(sys.argv) != 2 or sys.argv[1] not in commands:
        sys.exit(__doc__)
    commands[sys.argv[1]]()
