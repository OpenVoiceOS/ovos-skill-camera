#!/usr/bin/env python3
"""Compare the tables in README.md and docs/ with the source files."""
import ast
import itertools
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCALE = ROOT / "locale"
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL",
           "da-DK", "kab", "hi-IN", "bn-IN", "mwr"]
DEFAULTS = {"play_sound": "`true`", "camera_sound_path": "unset",
            "pictures_folder": "`~/Pictures`", "countdown": "unset"}
errors = []


def check(ok, what):
    if not ok:
        errors.append(what)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def rows(text, header):
    """Cells of the table whose header row starts with `header`."""
    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith(header))
    out = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        out.append([cell.strip() for cell in line.strip("|").split("|")])
    return out


def expand(line):
    """All sentences of one intent line: (a|b) is a choice, [a] is optional."""
    match = re.search(r"\(([^()\[\]]*)\)|\[([^()\[\]]*)\]", line)
    if not match:
        return {" ".join(line.split())}
    options = match.group(1).split("|") if match.group(1) is not None \
        else match.group(2).split("|") + [""]
    return set(itertools.chain.from_iterable(
        expand(line[:match.start()] + o + line[match.end():]) for o in options))


def sentences(lang, intent):
    path = LOCALE / lang / f"{intent}.intent"
    return set().union(*(expand(line) for line in
                         path.read_text(encoding="utf-8").splitlines() if line.strip()))


tree = ast.parse(read("__init__.py"))
strings = [n.value for n in ast.walk(tree)
           if isinstance(n, ast.Constant) and isinstance(n.value, str)]

# settings keys and defaults
keys = set()
get_defaults = {}
for node in ast.walk(tree):
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
            and node.func.attr == "get"
            and ast.unparse(node.func.value) == "self.settings"):
        keys.add(node.args[0].value)
        if len(node.args) > 1:
            get_defaults[node.args[0].value] = f"`{node.args[1].value}`"
    if isinstance(node, ast.Subscript) and ast.unparse(node.value) == "self.settings":
        keys.add(node.slice.value)
        if isinstance(node.ctx, ast.Store):
            assign = next(a for a in ast.walk(tree)
                          if isinstance(a, ast.Assign) and node in a.targets)
            get_defaults[node.slice.value] = f"`{str(assign.value.value).lower()}`"
table = {r[0].strip("`"): r[1] for r in rows(read("README.md"), "| Key |")}
check(set(table) == keys, f"settings keys: README {sorted(table)}, code {sorted(keys)}")
for key, cell in table.items():
    expected = get_defaults.get(key, "unset")
    check(cell == expected == DEFAULTS.get(key), f"default of {key}: {cell}, code {expected}")
print(f"settings compared: {len(table)}")

# bus messages
topics = {s for s in strings if s.startswith("ovos.phal.")}
table = {r[0].strip("`") for r in rows(read("docs/bus-messages.md"), "| Message |")}
check(table == topics, f"bus messages: page {sorted(table)}, code {sorted(topics)}")
print(f"bus messages compared: {len(table)}")

# intents
intents = {s for s in strings if s.endswith(".intent")}
table = rows(read("docs/voice-commands.md"), "| Intent file |")
check({r[0].strip("`") for r in table} == intents, "intent table differs from the handlers")
for r in table:
    said = r[2].strip('"')
    check(said in sentences("en-US", r[0].strip("`").removesuffix(".intent")),
          f"not an en-US sentence: {said}")
print(f"intents compared: {len(table)}")

# languages
langs = {d.name for d in LOCALE.iterdir() if d.is_dir()}
table = rows(read("docs/voice-commands.md"), "| Language |")
listed = [r[0] for r in table]
check(listed == LEADERS + sorted(langs - set(LEADERS)), f"language order or set: {listed}")
columns = ["take_picture", "take_picture", "have_camera", "picture_location"]
for row in table:
    lang, cells = row[0], row[1:]
    if lang not in langs:
        check(cells == ["not supported"] * 4, f"{lang} has no locale folder")
        continue
    has_countdown = any("{countdown}" in s for s in sentences(lang, "take_picture"))
    check((cells[1] != "—") == has_countdown, f"{lang}: countdown column")
    for i, (intent, cell) in enumerate(zip(columns, cells)):
        if cell == "—" and i == 1:
            continue
        check(cell in sentences(lang, intent), f"{lang} {intent}: {cell}")
        check(("{countdown}" in cell) == (i == 1), f"{lang}: {cell} is in the wrong column")
check(f"3 intents in {len(langs)} languages" in read("docs/index.md")
      and len(intents) == 3, "count in docs/index.md")
print(f"language rows compared: {len(table)} ({len(langs)} locale folders)")

# README sentences and answers
dialogs = set()
for path in (LOCALE / "en-US").glob("*.dialog"):
    dialogs.update(line.replace("{path}", "~/Pictures")
                   for line in path.read_text(encoding="utf-8").splitlines() if line)
en = set().union(*(sentences("en-US", i.removesuffix(".intent")) for i in intents))
table = rows(read("README.md"), "| You say |")
for said, _, answers in table:
    said = said.strip('"')
    check(said in en or said.replace("five", "{countdown}") in en,
          f"not an en-US sentence: {said}")
    for answer in re.findall(r'"([^"]*)"', answers):
        check(answer in dialogs, f"not an en-US dialog line: {answer}")
print(f"README sentences compared: {len(table)}")

# entry point
project = tomllib.loads(read("pyproject.toml"))["project"]
skill_id = next(iter(project["entry-points"]["opm.skill"]))
check(f"skills/{skill_id}/settings.json" in read("README.md"), f"skill id {skill_id}")
check(f"uv pip install --prerelease=allow {project['name']} " in read("README.md"),
      "package name in the install line")

for error in errors:
    print(f"FAIL {error}")
print(f"differences: {len(errors)}")
sys.exit(1 if errors else 0)
