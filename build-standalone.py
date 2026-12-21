#!/usr/bin/env python3
"""Build standalone skill folders + zips from the plugin skills.

Each plugin skill becomes `skills-standalone/needt-<name>/` (the main skill stays `needt`).
Every reference file a skill links, directly or through another reference, is copied into its
own references/ folder; links to a sister SKILL.md become "x (the `needt-x` skill)".
"""
import os, pathlib, re, shutil, zipfile

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "plugins" / "needt" / "skills"
OUT = ROOT / "skills-standalone"
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s#]+)(#[^)]*)?\)")


def std_name(skill):
    return "needt" if skill == "needt" else f"needt-{skill}"


def local_name(target, skill):
    owner = target.relative_to(SRC).parts[0]
    return target.name if owner == skill else f"{owner}-{target.name}"


def build(skill_dir):
    skill, dest = skill_dir.name, OUT / std_name(skill_dir.name)
    dest.mkdir(parents=True)
    queue, seen = [skill_dir / "SKILL.md"], set()
    queue += sorted((skill_dir / "references").glob("*.md"))
    while queue:
        src = queue.pop(0)
        if src in seen:
            continue
        seen.add(src)
        is_main = src == skill_dir / "SKILL.md"

        def link(m):
            label, url = m.group(1), m.group(2)
            if "://" in url:
                return m.group(0)
            target = pathlib.Path(os.path.normpath(src.parent / url))
            if target.name == "SKILL.md":
                return f"{label} (the `{std_name(target.parent.name)}` skill)"
            queue.append(target)
            return f"[{label}]({'references/' if is_main else ''}{local_name(target, skill)})"

        text = LINK.sub(link, src.read_text())
        if is_main:
            text = re.sub(rf"^name: {skill}$", f"name: {std_name(skill)}", text, count=1, flags=re.M)
            out = dest / "SKILL.md"
        else:
            out = dest / "references" / local_name(src, skill)
        out.parent.mkdir(exist_ok=True)
        out.write_text(text)
    if (skill_dir / "scripts").exists():
        shutil.copytree(skill_dir / "scripts", dest / "scripts")
    # the transcript script lives in search; every other package falls back to the next route
    zpath = OUT / f"{std_name(skill)}.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(p for p in dest.rglob("*") if p.is_file()):
            z.write(f, f.relative_to(OUT))
    dead = [u for f in dest.rglob("*.md") for _, u, _ in LINK.findall(f.read_text())
            if "://" not in u and not (f.parent / u).exists()]
    print(f"{std_name(skill):16} files={len(seen):3} dead_links={dead}")
    return dead


if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
if any([build(d) for d in sorted(p for p in SRC.iterdir() if p.is_dir())]):
    raise SystemExit("dead links in a standalone skill")
