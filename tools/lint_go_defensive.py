#!/usr/bin/env python3
"""Lint Go sources for mechanical rules from the go-defensive skill.

The enum zero-value exception is a judgment call. This linter does not flag iota.
Standard library only.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

RULE_MESSAGES = {
    "rand-key": "math/rand is used where a key, token, secret, nonce, or password is minted; use crypto/rand",
    "panic-escape": "panic is outside init, a Must* function, or a function that calls recover",
    "open-without-close": "os.Open, os.OpenFile, or os.Create is missing defer Close in the same function",
    "slice-alias-in": "slice parameter stored into a field without a copy",
    "slice-alias-out": "slice field returned without a copy",
    "map-alias-in": "map parameter stored into a field without a copy",
    "map-alias-out": "map field returned without a copy",
    "int-instant": "instant field uses a raw number; use time.Time",
    "mutable-global": "package-level var holds a key, secret, token, or signer",
    "iota-zero": "typed const uses a raw zero iota; start at iota + 1 unless the name is a stdout or default zero value",
}

INSTANT_FIELDS = {"when", "at", "start", "stop", "deadline", "timestamp"}
GLOBAL_NAME = re.compile(
    r"(?i)(secret|passwd|password|apikey|api_key|defaultkey|defaultsigner|authtoken)"
)
IDENT = r"[A-Za-z_]\w*"


def mask_source(src: str) -> str:
    """Replace comments and string contents with spaces. Newlines stay."""
    chars = list(src)
    i = 0
    n = len(src)
    while i < n:
        if src.startswith("//", i):
            while i < n and src[i] != "\n":
                chars[i] = " "
                i += 1
            continue
        if src.startswith("/*", i):
            end = src.find("*/", i + 2)
            stop = n if end == -1 else end + 2
            while i < stop:
                if chars[i] != "\n":
                    chars[i] = " "
                i += 1
            continue
        if src[i] == "`":
            end = src.find("`", i + 1)
            stop = n if end == -1 else end + 1
            i += 1
            while i < stop:
                if chars[i] != "\n":
                    chars[i] = " "
                i += 1
            continue
        if src[i] in {'"', "'"}:
            quote = src[i]
            i += 1
            while i < n and src[i] != quote:
                if src[i] == "\\" and quote == '"':
                    chars[i] = " "
                    i += 1
                    if i < n:
                        if chars[i] != "\n":
                            chars[i] = " "
                        i += 1
                    continue
                if chars[i] != "\n":
                    chars[i] = " "
                i += 1
            i += 1
            continue
        i += 1
    return "".join(chars)


def line_of(src: str, index: int) -> int:
    return src.count("\n", 0, index) + 1


def _skip_ws(text: str, i: int) -> int:
    while i < len(text) and text[i].isspace():
        i += 1
    return i


def _matching_paren(text: str, open_at: int) -> int:
    depth = 0
    for i in range(open_at, len(text)):
        if text[i] == "(":
            depth += 1
        elif text[i] == ")":
            depth -= 1
            if depth == 0:
                return i
    return -1


def parse_func_header(header: str) -> tuple[str, str, str]:
    """Return (name, params, results) from a `func` header that ends at `{`."""
    i = header.find("func")
    i = _skip_ws(header, i + 4)
    if i < len(header) and header[i] == "(":
        close = _matching_paren(header, i)
        i = _skip_ws(header, close + 1)
    name_match = re.match(IDENT, header[i:])
    name = name_match.group(0) if name_match else ""
    i = _skip_ws(header, i + len(name))
    params = ""
    if i < len(header) and header[i] == "(":
        close = _matching_paren(header, i)
        params = header[i + 1 : close]
        i = _skip_ws(header, close + 1)
    results = header[i:].strip()
    return name, params, results


def parse_params(params: str) -> list[tuple[str, str]]:
    """Split a Go parameter list on top-level commas."""
    parts: list[str] = []
    buf: list[str] = []
    depth = 0
    for char in params:
        if char in "([{":
            depth += 1
        elif char in ")]}":
            depth -= 1
        if char == "," and depth == 0:
            parts.append("".join(buf).strip())
            buf = []
            continue
        buf.append(char)
    tail = "".join(buf).strip()
    if tail:
        parts.append(tail)
    parsed: list[tuple[str, str]] = []
    for part in parts:
        match = re.match(rf"({IDENT})\s+(.+)$", part.strip())
        if match:
            parsed.append((match.group(1), match.group(2).strip()))
    return parsed


def find_functions(masked: str) -> list[dict]:
    found = []
    i = 0
    n = len(masked)
    while i < n:
        k = masked.find("func", i)
        if k == -1:
            break
        before_ok = k == 0 or not (masked[k - 1].isalnum() or masked[k - 1] == "_")
        after_ok = k + 4 >= n or not (masked[k + 4].isalnum() or masked[k + 4] == "_")
        if not (before_ok and after_ok):
            i = k + 4
            continue
        j = k
        paren = 0
        body_at = -1
        while j < n:
            if masked[j] == "(":
                paren += 1
            elif masked[j] == ")":
                paren -= 1
            elif masked[j] == "{" and paren == 0:
                body_at = j
                break
            j += 1
        if body_at == -1:
            break
        depth = 0
        j = body_at
        while j < n:
            if masked[j] == "{":
                depth += 1
            elif masked[j] == "}":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        header = masked[k:body_at]
        name, params, results = parse_func_header(header)
        found.append(
            {
                "name": name,
                "params": parse_params(params),
                "results": results,
                "header_at": k,
                "body_start": body_at + 1,
                "body_end": j,
            }
        )
        i = k + 4
    return found


def innermost(funcs: list[dict], index: int) -> dict | None:
    matches = [fn for fn in funcs if fn["body_start"] <= index <= fn["body_end"]]
    if not matches:
        return None
    return min(matches, key=lambda fn: fn["body_end"] - fn["body_start"])


def _kind(type_text: str) -> str | None:
    if "map[" in type_text:
        return "map"
    if "[]" in type_text:
        return "slice"
    return None


def strip_comments(src: str) -> str:
    """Replace comments with spaces. String literals stay readable."""
    chars = list(src)
    i = 0
    n = len(src)
    while i < n:
        if src[i] == "`":
            end = src.find("`", i + 1)
            i = n if end == -1 else end + 1
            continue
        if src[i] in {'"', "'"}:
            quote = src[i]
            i += 1
            while i < n and src[i] != quote:
                if src[i] == "\\" and quote == '"':
                    i += 2
                    continue
                i += 1
            i += 1
            continue
        if src.startswith("//", i):
            while i < n and src[i] != "\n":
                chars[i] = " "
                i += 1
            continue
        if src.startswith("/*", i):
            end = src.find("*/", i + 2)
            stop = n if end == -1 else end + 2
            while i < stop:
                if chars[i] != "\n":
                    chars[i] = " "
                i += 1
            continue
        i += 1
    return "".join(chars)


def lint_source(path: str, src: str) -> list[tuple[int, str, str]]:
    """Return (line, rule_id, message) findings for one Go source."""
    masked = mask_source(src)
    visible = strip_comments(src)
    findings: list[tuple[int, str, str]] = []
    funcs = find_functions(masked)

    rand_at = re.search(r'"math/rand(?:/v2)?"', visible)
    if rand_at and re.search(r"(?:Key|Token|Secret|Nonce|Password)\b", masked):
        findings.append((line_of(src, rand_at.start()), "rand-key", RULE_MESSAGES["rand-key"]))

    for match in re.finditer(r"\bpanic\s*\(", masked):
        fn = innermost(funcs, match.start())
        if fn is None:
            findings.append((line_of(src, match.start()), "panic-escape", RULE_MESSAGES["panic-escape"]))
            continue
        body = masked[fn["body_start"] : fn["body_end"]]
        name = fn["name"]
        if name == "init" or name.startswith("Must") or re.search(r"\brecover\s*\(", body):
            continue
        findings.append((line_of(src, match.start()), "panic-escape", RULE_MESSAGES["panic-escape"]))

    for fn in funcs:
        body = masked[fn["body_start"] : fn["body_end"]]
        if re.search(r"\bos\.(?:Open|OpenFile|Create)\s*\(", body) and not (
            "defer" in body and re.search(r"\bClose\s*\(", body)
        ):
            at = fn["header_at"]
            findings.append((line_of(src, at), "open-without-close", RULE_MESSAGES["open-without-close"]))

        for param, type_text in fn["params"]:
            kind = _kind(type_text)
            if kind is None:
                continue
            assign = re.compile(
                rf"^\s*{IDENT}(?:\.{IDENT})+\s*=\s*{re.escape(param)}(?:\s*\[:\])?\s*$",
                re.MULTILINE,
            )
            hit = assign.search(body)
            if hit:
                rule = "map-alias-in" if kind == "map" else "slice-alias-in"
                abs_at = fn["body_start"] + hit.start()
                findings.append((line_of(src, abs_at), rule, RULE_MESSAGES[rule]))

        kind = _kind(fn["results"])
        if kind is not None:
            ret = re.compile(
                rf"^\s*return\s+{IDENT}\.{IDENT}\s*$",
                re.MULTILINE,
            )
            hit = ret.search(body)
            if hit:
                rule = "map-alias-out" if kind == "map" else "slice-alias-out"
                abs_at = fn["body_start"] + hit.start()
                findings.append((line_of(src, abs_at), rule, RULE_MESSAGES[rule]))

    iota_line = re.compile(
        rf"({IDENT})\s+(?:{IDENT}\s+)?=\s*iota\b(?!\s*\+)"
    )
    for line_no, line in enumerate(masked.splitlines(), start=1):
        match = iota_line.search(line)
        if not match:
            continue
        name = match.group(1)
        if re.search(r"(?i)stdout|default", name) or "zero-value" in line.lower():
            continue
        findings.append((line_no, "iota-zero", RULE_MESSAGES["iota-zero"]))

    for match in re.finditer(
        rf"^\s*({IDENT})\s+(?:int|int32|int64|float32|float64)\b",
        masked,
        re.MULTILINE,
    ):
        if match.group(1).lower() in INSTANT_FIELDS:
            findings.append((line_of(src, match.start()), "int-instant", RULE_MESSAGES["int-instant"]))

    depth = 0
    in_var = False
    for line_no, line in enumerate(masked.splitlines(), start=1):
        stripped = line.strip()
        if depth == 0 and stripped.startswith("var"):
            in_var = True
        if depth == 0 and in_var:
            for name in re.findall(IDENT, stripped):
                if name == "var":
                    continue
                if GLOBAL_NAME.search(name):
                    findings.append((line_no, "mutable-global", RULE_MESSAGES["mutable-global"]))
        if depth == 0 and in_var and stripped.endswith(")") and not stripped.startswith("var"):
            in_var = False
        if depth == 0 and in_var and stripped == ")":
            in_var = False
        depth += line.count("{") - line.count("}")
        if depth < 0:
            depth = 0

    findings.sort(key=lambda item: (item[0], item[1]))
    # One finding per line and rule.
    unique: list[tuple[int, str, str]] = []
    seen = set()
    for item in findings:
        key = (item[0], item[1])
        if key in seen:
            continue
        seen.add(key)
        unique.append(item)
    return unique


def lint_path(path: Path) -> list[tuple[str, int, str, str]]:
    files = [path] if path.is_file() else sorted(path.rglob("*.go"))
    rows = []
    for file_path in files:
        if not file_path.is_file() or file_path.suffix != ".go":
            continue
        if file_path.name.endswith("_test.go"):
            continue
        text = file_path.read_text(encoding="utf-8")
        for line, rule, message in lint_source(str(file_path), text):
            rows.append((str(file_path), line, rule, message))
    return rows


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path, help="Go file or directory")
    args = parser.parse_args(argv)
    rows = []
    for path in args.paths:
        rows.extend(lint_path(path))
    for file_path, line, rule, message in rows:
        print(f"{file_path}:{line}: {rule}: {message}")
    print(f"\n{len(rows)} finding(s)")
    return 1 if rows else 0


if __name__ == "__main__":
    sys.exit(main())
