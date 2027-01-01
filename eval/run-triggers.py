#!/usr/bin/env python3
"""Which Needt skill loads on which message.

usage: eval/run-triggers.py <plugin-dir> <out.json> [runs] [own|rest]

One fresh `claude -p` per phrase of eval/triggers.json: this plugin only, no connectors, no
user settings, one turn. A run counts as loaded when the model calls the Skill tool with a
Needt skill. `own` phrases should load their skill; `other` (everyday requests) and `near`
(ones that sound like a trigger and are not) should load none.
"""
import concurrent.futures as cf
import json, pathlib, subprocess, sys, tempfile

plugin, out = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2])
runs = int(sys.argv[3]) if len(sys.argv) > 3 else 1
data = json.loads((pathlib.Path(__file__).parent / "triggers.json").read_text())


def loaded(phrase):
    with tempfile.TemporaryDirectory() as cwd:
        p = subprocess.run(
            ["claude", "-p", "--model", "sonnet", "--setting-sources", "project,local",
             "--plugin-dir", str(plugin), "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}',
             "--no-session-persistence", "--output-format", "stream-json", "--verbose",
             "--max-turns", "1", "--allowedTools", "Skill", "--", phrase],
            cwd=cwd, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=240)
    seen, spoke = None, False
    for line in p.stdout.splitlines():
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("type") != "assistant":
            continue
        for c in d["message"]["content"]:
            spoke = spoke or c["type"] in ("text", "tool_use")
            if c["type"] == "tool_use" and c["name"] == "Skill" and seen is None:
                name = str(c["input"].get("skill", ""))
                if name.startswith("needt:"):
                    seen = name.split(":", 1)[1]
    return seen if spoke else "ERROR"


jobs = [(k, p) for k, ps in data["own"].items() for p in ps] + [(k, p) for k in ("other", "near") for p in data[k]]
part = sys.argv[4] if len(sys.argv) > 4 else ""
jobs = [j for j in jobs if not part or (j[0] in data["own"]) == (part == "own")]
jobs = [j for j in jobs for _ in range(runs)]
with cf.ThreadPoolExecutor(6) as pool:
    got = list(pool.map(lambda j: loaded(j[1]), jobs))
rows = [{"want": w, "phrase": p, "got": g} for (w, p), g in zip(jobs, got)]
out.write_text(json.dumps(rows, ensure_ascii=False, indent=1))
for skill in data["own"]:
    mine = [r for r in rows if r["want"] == skill]
    if not mine:
        continue
    print(f"{skill:8} {sum(r['got'] == skill for r in mine)}/{len(mine)}",
          [(r["phrase"][:50], r["got"]) for r in mine if r["got"] != skill])
for kind in ("other", "near"):
    rest = [r for r in rows if r["want"] == kind]
    if not rest:
        continue
    print(f"{kind:8} {sum(r['got'] is None for r in rest)}/{len(rest)} left alone",
          [(r["phrase"][:50], r["got"]) for r in rest if r["got"]])
