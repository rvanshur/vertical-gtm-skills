"""Check the staged public library with Python 3 and Git. No network access."""
from io import BytesIO
import posixpath
import re
import subprocess
from pathlib import PurePosixPath
from urllib.parse import unquote, urlsplit


def git(*args):
    return subprocess.check_output(["git", *args])


def staged():
    entries = {}
    for line in git("ls-files", "--stage", "-z").decode().split("\0"):
        if not line:
            continue
        metadata, path = line.split("\t", 1)
        mode, oid, stage = metadata.split()
        if mode not in {"100644", "100755"} or stage != "0":
            raise ValueError(f"Expected regular file at stage 0: {path}")
        entries[path] = oid
    # Read staged blobs, even when a separate local profile or draft is present.
    data = BytesIO(subprocess.check_output(
        ["git", "cat-file", "--batch"],
        input="".join(oid + "\n" for oid in entries.values()).encode(),
    ))
    files = {}
    for path, expected in entries.items():
        header = data.readline()
        actual, kind, size = header.decode().split()
        if kind != "blob" or actual != expected:
            raise ValueError(f"Cannot verify staged content for {path}")
        files[path] = data.read(int(size)).decode("utf-8-sig")
        data.read(1)
    return files


def check(files):
    errors = []
    folders = {str(parent) for name in files for parent in PurePosixPath(name).parents}
    for name in files:
        path = name.lower()
        if (path == "profiles/client-profile.md"
                or re.search(r"(^|/)(\.env($|\.)|_build/|output/)", path)
                or path.endswith((".zip", ".pem", ".key", ".pfx", ".p12"))):
            errors.append(f"Remove private or packaged file: {name}")

    if not files.get("AGENTS.md") or files["AGENTS.md"] != files.get("CLAUDE.md"):
        errors.append("Keep AGENTS.md and CLAUDE.md identical")
    readme = files.get("README.md", "")
    for group, numbers in (("skills", [f"{i:02}" for i in range(1, 15)]),
                           ("operating", [f"O{i}" for i in range(1, 17)])):
        dirs = sorted(p for p in folders if p.startswith(group + "/") and p.count("/") == 1)
        found = [p.split("/")[1].split("-", 1)[0] for p in dirs]
        if sorted(found) != sorted(numbers):
            errors.append(f"Check {group} numbering: {found}")
        for folder in dirs:
            for doc in ("SKILL.md", "CUSTOMIZE.md"):
                if not files.get(f"{folder}/{doc}", "").strip():
                    errors.append(f"Missing or empty {folder}/{doc}")
            if f"]({folder}/SKILL.md)" not in readme:
                errors.append(f"Add README link for {folder}")
    for count in ("30 skills", "14 sales skills", "16 operating skills"):
        if count not in readme.lower():
            errors.append(f"Missing README count: {count}")
    for guide in ("README.md", "AGENTS.md", "CLAUDE.md", "docs/skill-reference.md",
                  "docs/customization.md", "docs/how-it-fits.md", "docs/chatgpt-gpt-setup.md"):
        if re.search(r"\b(29 skills|15 operating skills|15 skills in .operating/)",
                     files.get(guide, ""), re.IGNORECASE):
            errors.append(f"Outdated library count in {guide}")

    for name, body in files.items():
        if not name.endswith(".md"):
            continue
        fenced = False
        for number, line in enumerate(body.splitlines(), 1):
            if line.lstrip().startswith(("```", "~~~")):
                fenced = not fenced
                continue
            if fenced:
                continue
            line = re.sub(r"`[^`]*`", "code", line)
            for raw in re.findall(r"\]\((<[^>]+>|[^\s)]+)", line):
                target = urlsplit(raw.strip("<>"))
                if target.scheme or target.netloc or not target.path:
                    continue
                dest = posixpath.normpath(posixpath.join(
                    posixpath.dirname(name), unquote(target.path)))
                if dest not in files and dest not in folders:
                    errors.append(f"{name}:{number} unresolved link to {dest}")
    return errors


if __name__ == "__main__":
    issues = check(staged())
    if subprocess.run(["git", "check-ignore", "-q", "--no-index",
                       "profiles/client-profile.md"]).returncode != 0:
        issues.append("Keep the completed client profile ignored")
    if issues:
        raise SystemExit("\n".join(issues))
    print("Checked 14 sales and 16 operating skills, guides, links and private paths.")
