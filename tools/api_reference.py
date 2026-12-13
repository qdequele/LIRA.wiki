#!/usr/bin/env python3
"""Generate the API pages of the LIRA wiki.

The pages are built from two OpenAPI files written by `openapi-generator`:
LIRA's, and the one of the Meilisearch commit LIRA forked from. Anything
present in the first and absent from the second is tagged "LIRA only".

    # in a LIRA checkout
    cargo run -p openapi-generator -- --pretty --output-dir /tmp/lira-api
    cargo run -p meilisearch -- --help > /tmp/lira-api/help.txt
    # in a checkout of the fork point (git worktree add /tmp/upstream 94a613c79)
    cargo run -p openapi-generator -- --pretty --output-dir /tmp/upstream-api
    cargo run -p meilisearch -- --help > /tmp/upstream-api/help.txt   # optional

    python3 tools/api_reference.py /tmp/lira-api /tmp/upstream-api . \
        --commit <LIRA commit> --date <YYYY-MM-DD>
"""
import argparse
import json
import re
from pathlib import Path

METHODS = ["get", "post", "put", "patch", "delete"]
ONLY = "**`LIRA only`**"
CHANGED = "**`LIRA changed`**"

# Fields the OpenAPI file types as a plain string although a named schema lists their values.
ENUM_OF_FIELD = {"proximityPrecision": "ProximityPrecisionView", "wordAttributeIndex": "WordAttributeIndexView"}

# Wiki page -> tags of the OpenAPI file it holds.
PAGES = [
    ("API-Search", "Search routes", [
        "Search", "Multi-search", "Facet Search", "Similar documents",
        "Search rules", "Render templates", "Chats"]),
    ("API-Indexes-and-documents", "Index and document routes", ["Indexes", "Documents"]),
    ("API-Settings", "Index settings", ["Settings"]),
    ("API-Tasks-and-administration", "Task and administration routes", None),  # the rest
]


def load(directory, name):
    return json.loads((Path(directory) / name).read_text())


def esc(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def short(description, limit=220):
    """First paragraph of a description, on one line, without site-relative links."""
    if not description:
        return ""
    first = description.strip().split("\n\n")[0]
    first = re.sub(r"\[([^\]]+)\]\((/[^)]*)\)", r"\1", first)
    first = re.sub(r"\s+", " ", first).strip()
    if len(first) > limit:
        first = first[: limit - 1].rsplit(" ", 1)[0] + "…"
    return esc(first)


def code(value):
    return "`" + json.dumps(value, ensure_ascii=False).replace("|", "\\|") + "`"


class Api:
    def __init__(self, doc):
        self.doc = doc
        self.schemas = doc.get("components", {}).get("schemas", {})

    def operations(self):
        for path, item in self.doc["paths"].items():
            for method in METHODS:
                if method in item:
                    yield path, method, item[method]

    def operation(self, path, method):
        return self.doc["paths"].get(path, {}).get(method)

    def resolve(self, schema):
        if isinstance(schema, dict) and "$ref" in schema:
            return self.schemas.get(schema["$ref"].rsplit("/", 1)[1], {})
        return schema or {}


def ref_name(schema):
    return schema["$ref"].rsplit("/", 1)[1] if isinstance(schema, dict) and "$ref" in schema else None


def type_of(api, schema, old_api=None, refs=None):
    """A short type for a schema. Named object schemas are collected in `refs`."""
    if not isinstance(schema, dict):
        return "any"
    name = ref_name(schema)
    if name:
        target = api.schemas.get(name, {})
        if "enum" in target:
            old = (old_api.schemas.get(name, {}).get("enum") if old_api else None)
            values = []
            for value in target["enum"]:
                text = "`" + str(value) + "`"
                if old is not None and value not in old:
                    text += " " + ONLY
                values.append(text)
            return " \\| ".join(values)
        if target.get("type") in ("string", "integer", "number", "boolean") and "properties" not in target:
            return target["type"]
        if refs is not None:
            refs.append(name)
        return "[" + name + "](#" + name.lower() + ")"
    for key in ("oneOf", "anyOf", "allOf"):
        if key in schema:
            parts = []
            for variant in schema[key]:
                text = type_of(api, variant, old_api, refs)
                if text not in parts:
                    parts.append(text)
            return " \\| ".join(parts)
    if "enum" in schema:
        return " \\| ".join("`" + str(v) + "`" for v in schema["enum"])
    kind = schema.get("type")
    if isinstance(kind, list):
        kinds = kind
    else:
        kinds = [kind] if kind else []
    out = []
    for kind in kinds:
        if kind == "array":
            out.append("array of " + type_of(api, schema.get("items", {}), old_api, refs))
        elif kind == "object":
            extra = schema.get("additionalProperties")
            if isinstance(extra, dict):
                out.append("map of " + type_of(api, extra, old_api, refs))
            else:
                out.append("object")
        else:
            out.append(str(kind))
    return " \\| ".join(out) if out else "any"


def property_rows(api, old_api, schema, old_schema, refs):
    """Rows (name, type, default, tag, description) for the properties of an object schema."""
    rows = []
    old_properties = None if old_schema is None else old_schema.get("properties", {})
    required = set(schema.get("required", []))
    for name, prop in schema.get("properties", {}).items():
        tag = ""
        old_prop = None
        if old_properties is not None:
            old_prop = old_properties.get(name)
            if old_prop is None:
                tag = ONLY
        default = code(prop["default"]) if "default" in prop else ""
        if old_prop is not None and prop.get("default") != old_prop.get("default"):
            tag = CHANGED + " Meilisearch: " + (code(old_prop["default"]) if "default" in old_prop else "none")
        label = "`" + name + "`" + (" (required)" if name in required else "")
        description = prop.get("description")
        if not description:
            for variant in prop.get("oneOf", []) + prop.get("anyOf", []):
                description = description or variant.get("description")
            description = description or api.resolve(prop).get("description")
        kind = type_of(api, prop, old_api, refs)
        enum_name = ENUM_OF_FIELD.get(name)
        if enum_name in api.schemas and "$ref" not in prop:
            kind = type_of(api, {"$ref": "#/components/schemas/" + enum_name}, old_api, refs)
            if "null" in (prop.get("type") or []):
                kind += " \\| null"
            if ONLY in kind:
                description = (description or "") + " The description is Meilisearch's: LIRA adds a value."
        rows.append((label, kind, default, tag, short(description)))
    return rows


def table(header, rows):
    if not rows:
        return []
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(row) + " |" for row in rows]
    return out + [""]


def body_schema(operation):
    content = (operation.get("requestBody") or {}).get("content") or {}
    for media, value in content.items():
        return media, value.get("schema")
    return None, None


def schema_section(api, old_api, names):
    """Sections for the named object schemas and every schema they refer to."""
    out, done, queue = [], set(), list(names)
    while queue:
        name = queue.pop(0)
        if name in done:
            continue
        done.add(name)
        schema = api.schemas.get(name, {})
        old_schema = old_api.schemas.get(name)
        refs = []
        lines = ["#### " + name, ""]
        if old_schema is None:
            lines += [ONLY, ""]
        if schema.get("description"):
            lines += [short(schema["description"], 400), ""]
        variants = schema.get("oneOf") or schema.get("anyOf")
        if "properties" in schema:
            lines += table(["Field", "Type", "Default", "LIRA", "Description"],
                           property_rows(api, old_api, schema, old_schema, refs))
        elif variants:
            lines += ["One of: " + type_of(api, schema, old_api, refs).replace("\\|", "|"), ""]
            for index, variant in enumerate(variants):
                if "properties" in variant:
                    old_variant = None
                    if old_schema is not None:
                        old_variants = old_schema.get("oneOf") or old_schema.get("anyOf") or []
                        old_variant = old_variants[index] if index < len(old_variants) else {}
                    lines += table(["Field", "Type", "Default", "LIRA", "Description"],
                                   property_rows(api, old_api, variant, old_variant, refs))
        else:
            lines += ["Type: " + type_of(api, schema, old_api, refs).replace("\\|", "|"), ""]
        out += lines
        queue += [ref for ref in refs if ref not in done]
    return out


def operation_section(api, old_api, path, method, operation, refs):
    old = old_api.operation(path, method)
    title = "### " + method.upper() + " `" + path + "`"
    out = [title, ""]
    summary = operation.get("summary", "")
    out += [("**" + esc(summary) + ".** " if summary else "") + (ONLY if old is None else ""), ""]
    if operation.get("description"):
        out += [short(operation["description"], 500), ""]
    old_params = {p["name"]: p for p in (old or {}).get("parameters", [])}
    rows = []
    for param in operation.get("parameters", []):
        schema = param.get("schema", {})
        tag = ""
        if old is not None:
            before = old_params.get(param["name"])
            if before is None:
                tag = ONLY
            elif before.get("schema", {}).get("default") != schema.get("default"):
                before_default = before.get("schema", {})
                tag = CHANGED + " Meilisearch: " + (code(before_default["default"]) if "default" in before_default else "none")
        rows.append(("`" + param["name"] + "`" + (" (required)" if param.get("required") else ""),
                     param.get("in", ""), type_of(api, schema, old_api, refs),
                     code(schema["default"]) if "default" in schema else "", tag,
                     short(param.get("description"))))
    if rows:
        out += ["Parameters:", ""] + table(["Name", "In", "Type", "Default", "LIRA", "Description"], rows)
    media, schema = body_schema(operation)
    if schema is not None:
        name = ref_name(schema)
        if name and "properties" not in api.schemas.get(name, {}) and "oneOf" not in api.schemas.get(name, {}):
            out += ["Body (`" + media + "`): " + type_of(api, schema, old_api, refs).replace("\\|", "|"), ""]
        elif name:
            refs.append(name)
            out += ["Body (`" + media + "`): [" + name + "](#" + name.lower() + ")", ""]
        elif "properties" in schema:
            out += ["Body (`" + media + "`):", ""]
            out += table(["Field", "Type", "Default", "LIRA", "Description"],
                         property_rows(api, old_api, schema, None if old is None else body_schema(old)[1], refs))
        else:
            out += ["Body (`" + media + "`): " + type_of(api, schema, old_api, refs).replace("\\|", "|"), ""]
    return out


def parse_help(text):
    """Options of `meilisearch --help`: (flag, value, env, default, possible values, description)."""
    options, current = [], None
    for line in text.splitlines():
        match = re.match(r"^\s{2,6}(?:-\w, )?(--[\w-]+)(?: (<[^>]+>|\[[^\]]+\]))?\s*$", line)
        if match:
            current = {"flag": match.group(1), "value": match.group(2) or "", "env": "", "default": "",
                       "values": "", "text": []}
            options.append(current)
            continue
        if current is None:
            continue
        stripped = line.strip()
        if stripped.startswith("[env:"):
            current["env"] = stripped[5:-1].strip().rstrip("=")
        elif stripped.startswith("[default:"):
            current["default"] = stripped[9:-1].strip()
        elif stripped.startswith("[possible values:"):
            current["values"] = stripped[17:-1].strip()
        elif stripped.startswith("Possible values:"):
            current["text"].append("")
        elif stripped.startswith("- ") and current["text"] and current["text"][-1] == "":
            current["values"] = (current["values"] + ", " if current["values"] else "") + stripped[2:].split(":")[0]
        else:
            current["text"].append(stripped)
    for option in options:
        paragraphs = "\n".join(option["text"]).strip().split("\n\n")
        option["description"] = short(paragraphs[0], 260)
    return options


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("lira")
    parser.add_argument("upstream")
    parser.add_argument("out")
    parser.add_argument("--commit", default="unknown")
    parser.add_argument("--date", default="unknown")
    parser.add_argument("--fork-point", default="94a613c79 (Meilisearch v1.60.0)")
    args = parser.parse_args()

    api = Api(load(args.lira, "meilisearch-openapi.json"))
    old_api = Api(load(args.upstream, "meilisearch-openapi.json"))
    errors = load(args.lira, "meilisearch-error-codes.json")
    old_errors = load(args.upstream, "meilisearch-error-codes.json")
    out = Path(args.out)
    stamp = ("> Generated on " + args.date + " from LIRA commit `" + args.commit + "` by "
             "`tools/api_reference.py`, and compared with Meilisearch at the fork point, `"
             + args.fork_point + "`. Do not edit by hand: run the script again.\n>\n> "
             + ONLY + " marks what Meilisearch does not have. " + CHANGED
             + " marks what both have with a different default.")

    by_tag = {}
    for path, method, operation in api.operations():
        by_tag.setdefault((operation.get("tags") or ["Other"])[0], []).append((path, method, operation))
    placed = {tag for _, _, tags in PAGES if tags for tag in tags}
    pages = [(slug, title, tags if tags else sorted(t for t in by_tag if t not in placed))
             for slug, title, tags in PAGES]
    page_of = {tag: slug for slug, _, tags in pages for tag in tags}

    # --- pages of routes -------------------------------------------------
    for slug, title, tags in pages:
        lines = ["# " + title, "", stamp, ""]
        refs = []
        index = []
        body = []
        for tag in tags:
            body += ["## " + tag, ""]
            for path, method, operation in by_tag.get(tag, []):
                index.append((method.upper(), "`" + path + "`", esc(operation.get("summary", "")),
                              ONLY if old_api.operation(path, method) is None else ""))
                body += operation_section(api, old_api, path, method, operation, refs)
        if slug == "API-Settings":
            lines += ["The settings object is described first; every setting also has its own routes, listed after it.", ""]
            lines += ["## The settings object", ""]
            lines += schema_section(api, old_api, ["Settings_Unchecked"])
            done_refs = []
            lines += ["## Routes", ""] + table(["Method", "Path", "Summary", "LIRA"], index)
            lines += body
            extra = [r for r in dict.fromkeys(refs) if ("#### " + r) not in "\n".join(lines)]
            if extra:
                lines += ["## Other objects", ""] + schema_section(api, old_api, extra)
        else:
            lines += table(["Method", "Path", "Summary", "LIRA"], index)
            lines += body
            names = list(dict.fromkeys(refs))
            if names:
                lines += ["## Objects", ""] + schema_section(api, old_api, names)
        (out / (slug + ".md")).write_text("\n".join(lines).rstrip() + "\n")

    # --- every route on one page -----------------------------------------
    lines = ["# All routes", "", stamp, ""]
    total = sum(len(v) for v in by_tag.values())
    lira_only = [(p, m) for p, m, _ in api.operations() if old_api.operation(p, m) is None]
    removed = [(p, m) for p, m, _ in old_api.operations() if api.operation(p, m) is None]
    lines += [str(total) + " routes, of which " + str(len(lira_only)) + " are LIRA only. "
              + ("No route of Meilisearch is missing." if not removed else
                 "Missing from LIRA: " + ", ".join(m.upper() + " `" + p + "`" for p, m in removed) + "."), ""]
    for slug, title, tags in pages:
        for tag in tags:
            lines += ["## " + tag, "", "Details: [" + title + "](" + slug + ")", ""]
            lines += table(["Method", "Path", "Summary", "LIRA"],
                           [(m.upper(), "`" + p + "`", esc(o.get("summary", "")),
                             ONLY if old_api.operation(p, m) is None else "")
                            for p, m, o in by_tag.get(tag, [])])
    (out / "API-Routes.md").write_text("\n".join(lines).rstrip() + "\n")

    # --- experimental features -------------------------------------------
    lines = ["# Experimental features", "", stamp, "",
             "Runtime features, read with `GET /experimental-features` and changed with `PATCH /experimental-features`. "
             "Launch options that start with `--experimental-` are on the [launch options](API-Launch-options) page.", ""]
    schema = api.schemas.get("RuntimeTogglableFeatures", {})
    lines += table(["Feature", "Type", "Default", "LIRA", "Description"],
                   property_rows(api, old_api, schema, old_api.schemas.get("RuntimeTogglableFeatures"), []))
    (out / "API-Experimental-features.md").write_text("\n".join(lines).rstrip() + "\n")

    # --- error codes ------------------------------------------------------
    lines = ["# Error codes", "", stamp, "",
             str(len(errors)) + " codes, of which " + str(len(set(errors) - set(old_errors))) + " are LIRA only.", ""]
    lines += table(["Code", "LIRA", "Description"],
                   [("`" + name + "`", ONLY if name not in old_errors else
                     (CHANGED if old_errors[name] != text else ""), short(text, 300))
                    for name, text in sorted(errors.items())])
    (out / "API-Error-codes.md").write_text("\n".join(lines).rstrip() + "\n")

    # --- launch options ---------------------------------------------------
    help_path = Path(args.lira) / "help.txt"
    if help_path.exists():
        options = parse_help(help_path.read_text())
        old_help = Path(args.upstream) / "help.txt"
        old_options = None
        if old_help.exists():
            old_options = {o["flag"]: o for o in parse_help(old_help.read_text())}
        lines = ["# Launch options", "", stamp, "",
                 str(len(options)) + " options of the `meilisearch` binary, from `--help`. Each one can also be set "
                 "by its environment variable or in the configuration file.", ""]
        if old_options is None:
            lines += ["The file that declares the options, `crates/meilisearch/src/option.rs`, is identical to "
                      "the one of the fork point: no option is LIRA only.", ""]
        rows = []
        for option in options:
            tag = ""
            if old_options is not None:
                before = old_options.get(option["flag"])
                if before is None:
                    tag = ONLY
                elif before["default"] != option["default"]:
                    tag = CHANGED + " Meilisearch: `" + before["default"] + "`"
            description = option["description"]
            if option["values"]:
                description += " Values: " + esc(option["values"]) + "."
            rows.append(("`" + option["flag"] + "`" + (" " + esc(option["value"]) if option["value"] else ""),
                         "`" + option["env"] + "`" if option["env"] else "",
                         "`" + esc(option["default"]) + "`" if option["default"] else "", tag, description))
        lines += table(["Option", "Environment variable", "Default", "LIRA", "Description"], rows)
        (out / "API-Launch-options.md").write_text("\n".join(lines).rstrip() + "\n")

    # --- what is LIRA only, on one page ------------------------------------
    rows = []
    for path, method in lira_only:
        operation = api.operation(path, method)
        rows.append(("Route", method.upper() + " `" + path + "`", esc(operation.get("summary", "")),
                     "[" + page_of[(operation.get("tags") or ["Other"])[0]] + "](" + page_of[(operation.get("tags") or ["Other"])[0]] + ")"))
    seen = set()
    for name, schema in api.schemas.items():
        old_schema = old_api.schemas.get(name)
        base = re.sub(r"_(Checked|Unchecked)$", "", name)
        if old_schema is None:
            if base not in seen:
                seen.add(base)
                rows.append(("Object", "`" + base + "`", short(schema.get("description"), 160), ""))
            continue
        for value in schema.get("enum", []):
            if value not in old_schema.get("enum", []):
                rows.append(("Value", "`" + str(value) + "` in `" + name + "`", "", ""))
        variants = [(schema, old_schema)]
        for index, variant in enumerate(schema.get("oneOf", [])):
            old_variants = old_schema.get("oneOf", [])
            variants.append((variant, old_variants[index] if index < len(old_variants) else {}))
        for current, before in variants:
            for prop_name, prop in current.get("properties", {}).items():
                key = (base, prop_name)
                old_prop = before.get("properties", {}).get(prop_name)
                if old_prop is None:
                    if key not in seen and not base.startswith("Setting"):
                        seen.add(key)
                        rows.append(("Field", "`" + prop_name + "` in `" + base + "`",
                                     short(prop.get("description") or api.resolve(prop).get("description"), 160), ""))
                elif prop.get("default") != old_prop.get("default") and key not in seen:
                    seen.add(key)
                    rows.append(("Default", "`" + prop_name + "` in `" + base + "`",
                                 code(prop.get("default")) + ", where Meilisearch has " + code(old_prop.get("default")), ""))
    for name in sorted(set(errors) - set(old_errors)):
        rows.append(("Error code", "`" + name + "`", short(errors[name], 160), "[API-Error-codes](API-Error-codes)"))
    lines = table(["Kind", "What", "Description", "Page"], rows)
    # The table sits between two markers of the hand-written overview page.
    overview = out / "API-Reference.md"
    start, end = "<!-- lira-only:start -->", "<!-- lira-only:end -->"
    if overview.exists() and start in overview.read_text():
        text = overview.read_text()
        head, rest = text.split(start, 1)
        tail = rest.split(end, 1)[1]
        overview.write_text(head + start + "\n" + "\n".join(lines).rstrip() + "\n" + end + tail)
    else:
        print("API-Reference.md has no markers: its table was not updated")
    print("routes", total, "lira only", len(lira_only), "removed", len(removed), "rows", len(rows))


if __name__ == "__main__":
    main()
