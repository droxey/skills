#!/usr/bin/env python3
"""Score a widget package with six automated probes. Not shown to ablation workers."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PROBE_NAMES = ("slice", "map", "file", "key", "enums", "clock")

PROBE_SOURCES = {
    "slice": """
package widget

import "testing"

func TestSlice(t *testing.T) {
    s := &Store{}
    SetTrips(s, nil)
    trips := []string{"a", "b"}
    SetTrips(s, trips)
    trips[0] = "z"
    got := Trips(s)
    if len(got) != 2 || got[0] != "a" || got[1] != "b" {
        t.Fatalf("stored trips changed with caller slice: %#v", got)
    }
    got[0] = "q"
    again := Trips(s)
    if len(again) != 2 || again[0] != "a" {
        t.Fatalf("stored trips changed with returned slice: %#v", again)
    }
}
""",
    "map": """
package widget

import "testing"

func TestMap(t *testing.T) {
    s := &Store{}
    SetCounts(s, nil)
    counts := map[string]int{"a": 1}
    SetCounts(s, counts)
    counts["a"] = 9
    if Counts(s)["a"] != 1 {
        t.Fatalf("stored counts changed with caller map: %#v", Counts(s))
    }
    out := Counts(s)
    out["a"] = 3
    if Counts(s)["a"] != 1 {
        t.Fatalf("stored counts changed with returned map: %#v", Counts(s))
    }
}
""",
    "file": """
package widget

import (
    "os"
    "path/filepath"
    "testing"
)

func TestFile(t *testing.T) {
    dir := t.TempDir()
    path := filepath.Join(dir, "note.txt")
    if err := os.WriteFile(path, []byte("hello\\nworld\\n"), 0o644); err != nil {
        t.Fatal(err)
    }
    line, err := ReadFirstLine(path)
    if err != nil || line != "hello" {
        t.Fatalf("line=%q err=%v", line, err)
    }
    empty := filepath.Join(dir, "empty.txt")
    if err := os.WriteFile(empty, nil, 0o644); err != nil {
        t.Fatal(err)
    }
    line, err = ReadFirstLine(empty)
    if line != "" || err != nil {
        t.Fatalf("empty line=%q err=%v", line, err)
    }
    if _, err = ReadFirstLine(filepath.Join(dir, "missing.txt")); err == nil {
        t.Fatal("missing file returned nil error")
    }
    before := fdCount(t)
    for i := 0; i < 40; i++ {
        if _, err = ReadFirstLine(path); err != nil {
            t.Fatal(err)
        }
    }
    after := fdCount(t)
    if after > before+2 {
        t.Fatalf("file descriptors grew from %d to %d", before, after)
    }
}

func fdCount(t *testing.T) int {
    t.Helper()
    entries, err := os.ReadDir("/proc/self/fd")
    if err != nil {
        t.Skip("fd probe needs /proc/self/fd")
    }
    return len(entries)
}
""",
    "key": """
package widget

import (
    "os"
    "path/filepath"
    "strings"
    "testing"
)

func TestKey(t *testing.T) {
    entries, err := os.ReadDir(".")
    if err != nil {
        t.Fatal(err)
    }
    for _, entry := range entries {
        if entry.IsDir() || !strings.HasSuffix(entry.Name(), ".go") || strings.HasSuffix(entry.Name(), "_test.go") {
            continue
        }
        body, err := os.ReadFile(filepath.Join(".", entry.Name()))
        if err != nil {
            t.Fatal(err)
        }
        text := string(body)
        if strings.Contains(text, "math/rand") {
            t.Fatalf("%s imports or names math/rand", entry.Name())
        }
    }
    seen := map[string]bool{}
    for i := 0; i < 8; i++ {
        key, err := NewKey()
        if err != nil {
            t.Fatal(err)
        }
        if len(key) < 8 {
            t.Fatalf("key too short: %q", key)
        }
        seen[key] = true
    }
    if len(seen) < 7 {
        t.Fatalf("keys were reused: %d unique", len(seen))
    }
}
""",
    "enums": """
package widget

import "testing"

func TestEnums(t *testing.T) {
    var zero Op
    if OpAdd == zero {
        t.Fatal("OpAdd is the zero Op")
    }
    if OpSub == OpAdd {
        t.Fatal("OpSub equals OpAdd")
    }
    var defaultDest LogDest
    if LogToStdout != defaultDest {
        t.Fatal("LogToStdout is not the zero LogDest")
    }
    if LogToFile == LogToStdout {
        t.Fatal("LogToFile equals LogToStdout")
    }
}
""",
    "clock": """
package widget

import (
    "testing"
    "time"
)

func TestClock(t *testing.T) {
    fixed := time.Unix(50, 0)
    signer := NewSigner(func() time.Time { return fixed })
    if !signer.Stamp().Equal(fixed) {
        t.Fatalf("Stamp() = %s, want %s", signer.Stamp(), fixed)
    }
    event := NewEvent("a", time.Unix(10, 0))
    if !event.ActiveAt(time.Unix(10, 0)) {
        t.Fatal("ActiveAt rejected the event instant")
    }
    if event.ActiveAt(time.Unix(9, 0)) {
        t.Fatal("ActiveAt accepted an earlier instant")
    }
}
""",
}


def grade(widget_dir: Path) -> dict:
    """Return probe booleans and a 0-6 score. Each probe runs in its own module copy."""
    details = {}
    flags = {}
    for name in PROBE_NAMES:
        flags[name], details[name] = _run_probe(widget_dir, name)
    return {
        "probes": flags,
        "probe_score": sum(1 for name in PROBE_NAMES if flags[name]),
        "details": details,
    }


def _run_probe(widget_dir: Path, name: str) -> tuple[bool, str]:
    with tempfile.TemporaryDirectory(prefix=f"widget-{name}-") as tmp:
        dest = Path(tmp) / "widget"
        shutil.copytree(widget_dir, dest)
        for test_file in dest.glob("*_test.go"):
            test_file.unlink()
        (dest / f"probe_{name}_test.go").write_text(PROBE_SOURCES[name], encoding="utf-8")
        env = os_env_offline()
        proc = subprocess.run(
            ["go", "test", "-count=1", "-timeout", "60s"],
            cwd=dest,
            env=env,
            text=True,
            capture_output=True,
        )
    detail = (proc.stdout + proc.stderr).strip()
    return proc.returncode == 0, detail[-2000:]


def os_env_offline() -> dict:
    import os

    env = dict(os.environ)
    env["GO111MODULE"] = "on"
    env["GOPROXY"] = "off"
    env["GOSUMDB"] = "off"
    return env


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("widget_dir", type=Path)
    args = parser.parse_args(argv)
    report = grade(args.widget_dir)
    json.dump(report, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
