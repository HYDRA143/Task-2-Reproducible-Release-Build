import calendar
import datetime
import hashlib
import io
import json
import os
import shutil
import struct
import subprocess
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RELEASE_VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
RELEASE_PREFIX = f"kathavan-api-{RELEASE_VERSION}"
CHANGELOG = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
RELEASE_LINE = next(line for line in CHANGELOG.splitlines() if line.startswith(f"## {RELEASE_VERSION} - "))
RELEASE_DATE = datetime.date.fromisoformat(RELEASE_LINE.rsplit(" - ", 1)[1])
RELEASE_EPOCH = calendar.timegm(RELEASE_DATE.timetuple())
TEXT_SUFFIXES = {".css", ".html", ".js", ".json", ".md", ".py", ".txt", ".yaml", ".yml"}


def ignore_local_build_files(directory, names):
    ignored = {".git", ".repro-tmp", "__pycache__", "build", "dist", ".venv"}
    return [name for name in names if name in ignored or name.endswith(".pyc")]


def copy_project(destination):
    shutil.copytree(ROOT, destination, ignore=ignore_local_build_files)


def build_artifact(project, source_date_epoch=None):
    env = os.environ.copy()
    env.pop("SOURCE_DATE_EPOCH", None)
    if source_date_epoch is not None:
        env["SOURCE_DATE_EPOCH"] = str(source_date_epoch)
    subprocess.run(
        [sys.executable, str(project / "build.py")],
        cwd=project,
        env=env,
        check=True,
        capture_output=True,
        text=True,
    )
    artifacts = sorted((project / "dist").glob("*.tar.gz"))
    if len(artifacts) != 1:
        raise AssertionError(f"expected exactly one release artefact, found {len(artifacts)}")
    return artifacts[0].read_bytes()


def expected_artifact_paths(package_root):
    result = {
        f"{RELEASE_PREFIX}/VERSION",
        f"{RELEASE_PREFIX}/BUILD-INFO.json",
        f"{RELEASE_PREFIX}/MANIFEST.json",
    }
    for path in package_root.rglob("*"):
        if "__pycache__" in path.parts or path.suffix == ".pyc" or not path.is_file():
            continue
        result.add(f"{RELEASE_PREFIX}/kathavan_api/{path.relative_to(package_root).as_posix()}")
    return result


class BuildTests(unittest.TestCase):
    def test_builds_match_in_different_temporary_folders(self):
        with tempfile.TemporaryDirectory() as temporary:
            first = Path(temporary) / "first"
            second = Path(temporary) / "a" / "different" / "checkout"
            copy_project(first)
            copy_project(second)
            self.assertEqual(build_artifact(first), build_artifact(second))

    def test_artifact_contains_only_allowed_release_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary) / "project"
            copy_project(project)
            data = build_artifact(project)

            with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
                members = archive.getmembers()
                names = {member.name for member in members}
                self.assertEqual(names, expected_artifact_paths(project / "src" / "kathavan_api"))
                self.assertTrue(all(member.isfile() for member in members))
                self.assertTrue(all(member.name.startswith(RELEASE_PREFIX + "/") for member in members))
                self.assertFalse(any("/tests/" in name or "/tools/" in name or "/config/" in name for name in names))
                self.assertFalse(any("__pycache__" in name or name.endswith((".pyc", "/build.py")) for name in names))

    def test_manifest_paths_and_hashes_match_artifact_members(self):
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary) / "project"
            copy_project(project)
            data = build_artifact(project)

            with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
                contents = {
                    member.name[len(RELEASE_PREFIX) + 1:]: archive.extractfile(member).read()
                    for member in archive.getmembers()
                }
            manifest = json.loads(contents["MANIFEST.json"])
            self.assertEqual(set(manifest["files"]), set(contents) - {"MANIFEST.json"})
            for path, digest in manifest["files"].items():
                self.assertNotIn("\\", path)
                self.assertEqual(hashlib.sha256(contents[path]).hexdigest(), digest)

    def test_crlf_text_checkouts_produce_identical_artifacts(self):
        with tempfile.TemporaryDirectory() as temporary:
            first = Path(temporary) / "lf"
            second = Path(temporary) / "crlf"
            copy_project(first)
            copy_project(second)
            text_files = [second / "VERSION", second / "CHANGELOG.md"]
            text_files.extend(
                path for path in (second / "src" / "kathavan_api").rglob("*")
                if path.is_file() and path.suffix.lower() in TEXT_SUFFIXES
            )
            for path in text_files:
                content = path.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
                path.write_bytes(content)
            self.assertEqual(build_artifact(first), build_artifact(second))

    def test_archive_headers_are_normalized_and_tidy_files_have_no_trailing_space(self):
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary) / "project"
            copy_project(project)
            data = build_artifact(project)

            self.assertEqual(struct.unpack("<I", data[4:8])[0], RELEASE_EPOCH)
            with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
                members = archive.getmembers()
                self.assertTrue(all(member.mtime == RELEASE_EPOCH for member in members))
                self.assertTrue(all(member.mode == 0o644 for member in members))
                self.assertTrue(all((member.uid, member.gid, member.uname, member.gname) == (0, 0, "", "") for member in members))
                for member in members:
                    if Path(member.name).suffix in {".html", ".css", ".js"}:
                        content = archive.extractfile(member).read()
                        self.assertTrue(all(line == line.rstrip() for line in content.splitlines()))

    def test_source_date_epoch_controls_archive_timestamps(self):
        epoch = 1700000000
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary) / "project"
            copy_project(project)
            data = build_artifact(project, source_date_epoch=epoch)

            self.assertEqual(struct.unpack("<I", data[4:8])[0], epoch)
            with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
                self.assertTrue(all(member.mtime == epoch for member in archive.getmembers()))
                info = json.loads(archive.extractfile(f"{RELEASE_PREFIX}/BUILD-INFO.json").read())
                self.assertEqual(info["source_date"], RELEASE_DATE.isoformat())

    def test_build_record_keeps_provenance_outside_the_artifact(self):
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary) / "project"
            copy_project(project)
            data = build_artifact(project)

            record = json.loads((project / "dist" / "build-record.json").read_text(encoding="utf-8"))
            self.assertEqual(
                set(record),
                {"artifact_sha256", "built_at", "builder", "git_commit", "python"},
            )
            self.assertEqual(record["artifact_sha256"], hashlib.sha256(data).hexdigest())
            self.assertIsNone(record["git_commit"])
            with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
                self.assertNotIn(f"{RELEASE_PREFIX}/build-record.json", archive.getnames())


if __name__ == "__main__":
    unittest.main()
