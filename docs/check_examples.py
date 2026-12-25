"""Compare the tables and values in the README and docs/ with the source.

Standard library only. The package is read as text, never imported.
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = (ROOT / "ovos_tts_plugin_coqui" / "__init__.py").read_text(encoding="utf-8")
# keys that the base TTS class of ovos-plugin-manager reads for an engine
INHERITED = {"CoquiTTSPlugin": {"lang", "voice"},
             "CoquiXTTSPlugin": {"lang", "voice"},
             "CoquiFreeVCTTS": {"voice"}}

errors = []


def check(what, got, want):
    if got != want:
        errors.append(f"{what}: documented {got!r}, source {want!r}")


def page(name):
    return (ROOT / name).read_text(encoding="utf-8")


def section(text, heading):
    match = re.search(rf"^(#+) {re.escape(heading)}\n(.*?)(?=^\1 |\Z)", text, re.M | re.S)
    if not match:
        sys.exit(f"no section {heading!r}")
    return match.group(2)


def table(text, first_header):
    """Rows of the first table whose first header cell is `first_header`."""
    rows, inside = [], False
    for line in text.splitlines():
        if line.replace("`", "").startswith(f"| {first_header} |"):
            inside = True
        elif inside and not line.startswith("|"):
            break
        elif inside and not line.startswith("| ---"):
            rows.append([c.strip().replace("`", "") for c in line.strip("|").split("|")])
    if not rows:
        sys.exit(f"no table with first column {first_header!r}")
    return rows


classes = {n.name: n for n in ast.parse(SOURCE).body if isinstance(n, ast.ClassDef)}


def class_value(cls, name):
    for node in classes[cls].body:
        if isinstance(node, ast.Assign) and node.targets[0].id == name:
            return ast.literal_eval(node.value)
    sys.exit(f"no {cls}.{name}")


def config_keys(cls):
    """Keys read with self.config.get() in a class, with their literal default."""
    keys = {}
    for node in ast.walk(classes[cls]):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and node.func.attr == "get" and ast.unparse(node.func.value) == "self.config"):
            default = node.args[1].value if len(node.args) > 1 else None
            key = node.args[0].value
            keys[key] = keys.get(key) or default
    return keys


readme = page("README.md")
configuration = page("docs/configuration.md")
models = page("docs/models.md")
licenses = page("docs/model-licenses.md")
docker = page("docs/docker.md")

# entry points
entry_points = tomllib.loads(page("pyproject.toml"))["project"]["entry-points"]["opm.tts"]
want = {name: target.split(":")[1] for name, target in entry_points.items()}
check("entry points", dict(table(configuration, "Entry point")), want)
check("README entry points", sorted(r[0] for r in table(readme, "Entry point")), sorted(want))

# config keys and literal defaults
for heading, cls in (("Coqui engine", "CoquiTTSPlugin"), ("XTTS engine", "CoquiXTTSPlugin"),
                     ("FreeVC engine", "CoquiFreeVCTTS")):
    rows = {r[0]: r[1] for r in table(section(configuration, heading), "Key")}
    read = config_keys(cls)
    check(f"{cls} keys", sorted(rows), sorted(set(read) | INHERITED[cls]))
    for key, default in read.items():
        if default is not None and key in rows:
            check(f"{cls} default of {key}", rows[key], default)
for key, default, _ in table(readme, "Key"):
    if key not in set(config_keys("CoquiTTSPlugin")) | INHERITED["CoquiTTSPlugin"]:
        errors.append(f"README key {key!r} is not read by CoquiTTSPlugin")

# model for each language
lang2model = {key: value[0] if isinstance(value, list) else value
              for key, value in class_value("CoquiTTSPlugin", "LANG2MODEL").items()}
seen = []
for tag, key, model in table(section(models, "Model for each language"), "lang"):
    base = tag.split("-")[0]
    if key == "none":
        check(f"{tag} support", model, "not supported")
        check(f"{tag} in the table", base in lang2model or tag in lang2model, False)
        continue
    check(f"{tag} table key", key, tag if tag in lang2model else base)
    check(f"{tag} model", model, lang2model.get(key))
    seen.append(key)
unselectable = dict(table(section(models, "Table keys that lang does not select"), "Table key"))
for key, model in unselectable.items():
    check(f"{key} model", model, lang2model.get(key))
check("language keys on the page", sorted(set(seen) | set(unselectable)), sorted(lang2model))

# XTTS languages
listed = section(models, "XTTS engine languages").split("accepts these tags:")[1].split("\n")[0]
check("XTTS languages", sorted(re.findall(r"`([a-z]+)`", listed)),
      sorted(class_value("CoquiXTTSPlugin", "SUPPORTED_LANGS")))

# every default model has a license row
credited = {r[0] for r in table(licenses, "Model ID")}
check("default models without a license row", sorted(set(lang2model.values()) - credited), [])

# container
dockerfile = page("Dockerfile")
entry = json.loads(re.search(r"^ENTRYPOINT (\[.*?\])", dockerfile.replace("\\\n", ""), re.M).group(1))
port = entry[entry.index("--port") + 1]
engine = entry[entry.index("--engine") + 1]
lang = re.search(r"^ARG COQUI_LANG=(\S+)", dockerfile, re.M).group(1)
tts_home = re.search(r"^ENV TTS_HOME=(\S+)", dockerfile, re.M).group(1)
for what, text in (("port", f"-p {port}:{port}"), ("engine", f"`{engine}` engine"),
                   ("language", f"Its default is `{lang}`"), ("TTS_HOME", f"`{tts_home}`"),
                   ("base image", "Python " + re.search(r"^FROM python:([\d.]+)", dockerfile, re.M).group(1))):
    if text not in docker:
        errors.append(f"docker.md {what}: {text!r} is missing")
image_tag = re.search(r"ghcr\.io/openvoiceos/ovos-tts-plugin-coqui:(\w+)", docker).group(1)
if f"value={image_tag}," not in page(".github/workflows/docker.yml"):
    errors.append(f"docker.md image tag {image_tag!r} is not built by docker.yml")

print(f"compared: {len(want)} entry points, {len(lang2model)} model table keys, "
      f"{len(credited)} license rows, the key tables of 3 engines, the XTTS languages, the image")
for error in errors:
    print(error)
print(f"check_examples: {len(errors)} differences")
sys.exit(1 if errors else 0)
