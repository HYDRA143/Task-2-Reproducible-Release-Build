#!/usr/bin/env python3
"""Build the kathavan-api release artefact reproducibly.

Usage (from the repository root):

    python build.py

Output:

    dist/kathavan-api-<version>.tar.gz
"""
import calendar
import datetime
import getpass
import gzip
import hashlib
import io
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PACKAGE = ROOT / "src" / "kathavan_api"
DIST = ROOT / "dist"
TEXT_EXTENSIONS = {".css", ".html", ".js", ".json", ".md", ".py", ".txt", ".yaml", ".yml"}
TIDY_EXTENSIONS = {".css", ".html", ".js"}
GZIP_MTIME_MAX = 0xFFFFFFFF


def read_version():
    return (ROOT / "VERSION").read_text(encoding="utf-8").strip()


def read_source_date(version):
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    pattern = re.compile(r"^##\s+" + re.escape(version) + r"\s+-\s+(\d{4}-\d{2}-\d{2})\s*$", re.MULTILINE)
    match = pattern.search(changelog)
    if match is None:
        raise ValueError(f"build: no release date for version {version} in CHANGELOG.md")
    return datetime.date.fromisoformat(match.group(1))


def archive_epoch(source_date):
    value = os.environ.get("SOURCE_DATE_EPOCH")
    if value is None:
        epoch = calendar.timegm(source_date.timetuple())
    else:
        try:
            epoch = int(value, 10)
        except ValueError as exc:
            raise ValueError("build: SOURCE_DATE_EPOCH must be an integer number of seconds") from exc
    if not 0 <= epoch <= GZIP_MTIME_MAX:
        raise ValueError(f"build: archive timestamp must be between 0 and {GZIP_MTIME_MAX}")
    return epoch


def normalize_file(path):
    data = path.read_bytes()
    if path.name != "VERSION" and path.suffix.lower() not in TEXT_EXTENSIONS:
        return data
    text = data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    if path.suffix.lower() in TIDY_EXTENSIONS:
        text = "".join(line.rstrip() + "\n" for line in text.splitlines())
    return text.encode("utf-8")


def collect_package_files():
    files = {}
    for path in sorted(PACKAGE.rglob("*")):
        if "__pycache__" in path.parts or path.suffix == ".pyc":
            continue
        if path.is_symlink():
            raise ValueError(f"build: symbolic links are not supported in the release package: {path}")
        if not path.is_file():
            continue
        relative = path.relative_to(PACKAGE).as_posix()
        data = normalize_file(path)
        if path.suffix == ".py":
            compile(data.decode("utf-8"), str(path), "exec")
        files[f"kathavan_api/{relative}"] = data
    if not files:
        raise ValueError(f"build: release package is empty: {PACKAGE}")
    return files


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def build_entries(version, source_date):
    entries = {"VERSION": normalize_file(ROOT / "VERSION")}
    entries.update(collect_package_files())
    build_info = {
        "name": "kathavan-api",
        "source_date": source_date.isoformat(),
        "version": version,
    }
    entries["BUILD-INFO.json"] = (json.dumps(build_info, indent=2, sort_keys=True) + "\n").encode("utf-8")
    manifest = {"files": {name: sha256_bytes(data) for name, data in sorted(entries.items())}}
    entries["MANIFEST.json"] = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode("utf-8")
    return entries


def write_artifact(version, entries, epoch):
    DIST.mkdir(parents=True, exist_ok=True)
    output = DIST / f"kathavan-api-{version}.tar.gz"
    prefix = f"kathavan-api-{version}"
    with output.open("wb") as raw_file:
        with gzip.GzipFile(filename="", fileobj=raw_file, mode="wb", compresslevel=9, mtime=epoch) as gzip_file:
            with tarfile.open(fileobj=gzip_file, mode="w", format=tarfile.USTAR_FORMAT) as archive:
                for relative, data in sorted(entries.items()):
                    member = tarfile.TarInfo(f"{prefix}/{relative}")
                    member.size = len(data)
                    member.mode = 0o644
                    member.uid = 0
                    member.gid = 0
                    member.uname = ""
                    member.gname = ""
                    member.mtime = epoch
                    archive.addfile(member, io.BytesIO(data))
    return output


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as artifact:
        for chunk in iter(lambda: artifact.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def git_commit():
    if shutil.which("git") is None:
        return None
    result = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return None
    return result.stdout.strip() or None


def write_build_record(output, artifact_hash):
    record = {
        "artifact_sha256": artifact_hash,
        "built_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "builder": f"{getpass.getuser()}@{platform.node()}",
        "git_commit": git_commit(),
        "python": sys.version,
    }
    record_path = output.parent / "build-record.json"
    record_path.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main():
    version = read_version()
    source_date = read_source_date(version)
    epoch = archive_epoch(source_date)
    entries = build_entries(version, source_date)
    output = write_artifact(version, entries, epoch)
    artifact_hash = sha256_file(output)
    write_build_record(output, artifact_hash)
    print(f"built {output.relative_to(ROOT).as_posix()}")
    print(f"sha256 {artifact_hash}")


if __name__ == "__main__":
    main()
