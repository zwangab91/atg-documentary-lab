#!/usr/bin/env python3
"""Save and recover immutable ATG checkpoints from the checkout root.

Run plan locally before save. Keep work/ private and idle during snapshots.
Cloud commands use the existing gcloud identity and ATG_GCS_BUCKET.
"""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from datetime import datetime, timezone


WORK = Path("work")
VERSION = re.compile(r"atg/versions/v([0-9]{6})\.json")
BLOB = re.compile(r"atg/(?:objects|renders)/([a-f0-9]{64})/([\w-][\w.-]*)")
SECRET = re.compile(
    r"credential|secret|password|passwd|oauth|service[-_ ]?account|"
    r"private[-_ ]?key|api[-_ ]?key|access[-_ ]?key|"
    r"(^|[._ -])(tokens?|cookies?|auth|keyring|keychain|id_rsa|id_ed25519|"
    r"id_ecdsa|id_dsa|gcloud|kubeconfig)([._ -]|$)|^token|"
    r"(^|[._ -])keys?\.(txt|json|ya?ml|ini)$|"
    r"\.(pem|p12|pfx|key|jks|kdbx|keystore|env|ppk|crt|der)$", re.I)
VIDEO = {".mp4", ".mov", ".mkv", ".webm", ".m4v", ".avi"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def safe_path(name):
    require(isinstance(name, str) and name.isprintable(), "Invalid work path")
    for part in name.split("/"):
        require(part and not part.startswith(".") and part == part.strip()
                and not part.endswith(".") and ":" not in part and "\\" not in part
                and not SECRET.search(part), f"Unsafe or sensitive work path: {name!r}")
    return Path(name)


def stamp(info):
    return (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns)


def scan():
    """Use lstat and iterdir to reject links and surface permission errors."""
    found = {}

    def visit(folder):
        for path in folder.iterdir():
            name = path.relative_to(WORK).as_posix()
            safe_path(name)
            info = path.lstat()
            if stat.S_ISDIR(info.st_mode):
                visit(path)
            else:
                require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
                        f"Refusing link or special file: {path}")
                found[name] = stamp(info)

    require(stat.S_ISDIR(WORK.lstat().st_mode), "work/ must be a real directory")
    visit(WORK)
    require(found, "Refusing an empty checkpoint")
    return found


def md5(data=b""):
    # MD5 is the GCS transport checksum. SHA-256 identifies file content.
    return hashlib.md5(data, usedforsecurity=False)


def digest(checksum):
    return base64.b64encode(checksum.digest()).decode("ascii")


def hash_file(path, expected=None):
    sha, checksum, size = hashlib.sha256(), md5(), 0
    with path.open("rb") as stream:
        if expected:
            require(stamp(os.fstat(stream.fileno())) == expected, f"Changed: {path}")
        tail = b""
        while block := stream.read(4 * 1024 * 1024):
            if expected:
                sample = tail + block
                require(not any(marker in sample for marker in (
                    b"PRIVATE KEY-----", b'"private_key"', b'"refresh_token"',
                    b'"client_secret"', b'"access_token"')),
                    f"Possible credentials in {path}")
                tail = block[-32:]
            size += len(block)
            sha.update(block)
            checksum.update(block)
    return {"size": size, "sha256": sha.hexdigest(), "md5": digest(checksum)}


def checkout():
    def git(*args):
        return subprocess.check_output(["git", *args], text=True).strip()
    require(not git("rev-parse", "--show-prefix"), "Run from the checkout root")
    require(not git("ls-files", "--", "work"), "work/ must have no tracked files")
    require(subprocess.call(["git", "check-ignore", "-q", "--", "work/"]) == 0,
            "Git must ignore /work/")
    return git("rev-parse", "--verify", "HEAD")


def cloud(*args):
    # Composite uploads require temporary objects, deletion and extra permissions.
    # Codex mounts the OIDC configuration read-only. Keep transfer state separate.
    with tempfile.TemporaryDirectory(prefix="atg-tracker-") as tracker:
        env = dict(os.environ, TMPDIR=tracker, CLOUDSDK_STORAGE_TRACKER_FILES_DIRECTORY=tracker,
                   CLOUDSDK_STORAGE_PROCESS_COUNT="1", CLOUDSDK_STORAGE_THREAD_COUNT="1",
                   CLOUDSDK_STORAGE_PARALLEL_COMPOSITE_UPLOAD_ENABLED="False",
                   CLOUDSDK_CORE_DISABLE_PROMPTS="1")
        result = subprocess.run(["gcloud", "storage", *args], env=env,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode:
        error = result.stderr.decode(errors="replace").strip()
        if args[:2] == ("objects", "list") and re.fullmatch(
                r"ERROR: \(gcloud\.storage\.objects\.list\) "
                r"One or more URLs matched no objects or files\.?\s*", error):
            return b"[]"
        raise ValueError(error or f"gcloud storage {args[0]} failed")
    return result.stdout


def relative_metadata(root, row):
    # Probes run in an isolated, unique prefix, outside the production catalog.
    prefix = root[5:].partition("/")[2]
    require(row["name"].startswith(prefix), "Unexpected object prefix")
    return dict(row, name=row["name"][len(prefix):])


def catalog(root):
    output = cloud("objects", "list", root + "atg/**", "--raw", "--format=json")
    rows = json.loads(output.strip() or b"[]")
    require(isinstance(rows, list), "Invalid object list")
    versions, blobs = {}, {}
    for item in rows:
        row = relative_metadata(root, item)
        name = row["name"]
        if match := VERSION.fullmatch(name):
            versions[int(match[1])] = row
        elif match := BLOB.fullmatch(name):
            blobs.setdefault(match[1], row)
    return versions, blobs


def generation(row):
    number = str(row["generation"])
    require(re.fullmatch("[1-9][0-9]*", number), "Missing or invalid generation")
    return number


def check_remote(row, expected):
    require(str(row["size"]) == str(expected["size"]) and row["md5Hash"] == expected["md5"],
            f"Cloud size or checksum mismatch: {row['name']}")
    return generation(row)


def create(root, name, source, expected):
    url = root + name
    cloud("cp", str(source), url, "--if-generation-match=0", "--content-md5=" + expected["md5"])
    row = json.loads(cloud("objects", "describe", url, "--raw", "--format=json"))
    row = relative_metadata(root, row)
    require(row["name"] == name, "Unexpected uploaded object")
    check_remote(row, expected)
    return row


def upload(root, entry, expected):
    # Send only a private copy. Never let gcloud expand user paths as wildcards.
    path = WORK / entry["path"]
    filename = re.sub(r"[^\w.-]", "_", path.name)
    area = "renders" if path.suffix.lower() in VIDEO else "objects"
    name = f"atg/{area}/{entry['sha256']}/{filename}"
    with tempfile.TemporaryDirectory() as directory:
        copy = Path(directory) / filename
        with path.open("rb") as source, copy.open("xb") as target:
            require(stamp(os.fstat(source.fileno())) == expected, f"Changed: {path}")
            shutil.copyfileobj(source, target, 4 * 1024 * 1024)
            require(stamp(os.fstat(source.fileno())) == expected, f"Changed: {path}")
        return create(root, name, copy, entry)


def validate_label(label):
    require(isinstance(label, str) and label.isprintable() and label.strip()
            and len(label) <= 200, "Use a short, single-line label (1–200 characters)")


def validate(doc, number):
    require(type(doc["schema"]) is int and doc["schema"] == 1
            and type(doc["version"]) is int and doc["version"] == number > 0,
            "Unexpected manifest version")
    validate_label(doc["label"])
    datetime.strptime(doc["created_utc"], "%Y-%m-%dT%H:%M:%SZ")
    require(re.fullmatch(r"[0-9a-f]{40}(?:[0-9a-f]{24})?", doc["git_commit"]),
            "Invalid Git commit")
    require(isinstance(doc["files"], list) and doc["files"], "Empty manifest")
    paths = set()
    for entry in doc["files"]:
        path = safe_path(entry["path"])
        require(path not in paths, "Duplicate file path")
        paths.add(path)
        match = BLOB.fullmatch(entry["object"])
        require(match and match[1] == entry["sha256"], "Unexpected object path")
        require(type(entry["size"]) is int and entry["size"] >= 0
                and re.fullmatch(r"[A-Za-z0-9+/]{22}==", entry["md5"])
                and generation(entry) == entry["generation"], "Invalid file metadata")
    require(not any(p in paths for path in paths for p in path.parents),
            "File and directory paths conflict")


def summary(doc, root):
    files = doc["files"]
    print(f"v{doc['version']:06d}  {doc['created_utc']}  {doc['git_commit'][:12]}  "
          f"{len(files)} files  {sum(f['size'] for f in files)} bytes  {doc['label']}")
    for entry in files:
        if Path(entry["path"]).suffix.lower() in VIDEO:
            print(f"  {entry['path']}  {root}{entry['object']}#{entry['generation']}")


def save(root, label):
    if root:
        validate_label(label)
        commit = checkout()
    snapshot = scan()
    files = [{"path": name, **hash_file(WORK / name, snapshot[name])} for name in sorted(snapshot)]
    require(scan() == snapshot, "work/ changed during hashing")
    if not root:
        for entry in files:
            print(entry["sha256"], entry["size"], entry["path"])
        print(f"{len(files)} files, {sum(f['size'] for f in files)} bytes. Local plan only.")
        return
    versions, blobs = catalog(root)
    number = max(versions, default=0) + 1
    require(number <= 999999, "Version range exhausted")
    for entry in files:
        sha = entry["sha256"]
        if sha not in blobs:
            print("Uploading", entry["path"], flush=True)
            blobs[sha] = upload(root, entry, snapshot[entry["path"]])
        row = blobs[sha]
        entry.update(object=row["name"], generation=check_remote(row, entry))
    require(scan() == snapshot and checkout() == commit, "work/ or HEAD changed during save")
    doc = {"schema": 1, "version": number, "label": label, "git_commit": commit,
           "created_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "files": files}
    validate(doc, number)
    data = (json.dumps(doc, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()
    with tempfile.TemporaryDirectory() as directory:
        manifest = Path(directory) / f"v{number:06d}.json"
        manifest.write_bytes(data)
        row = create(root, "atg/versions/" + manifest.name, manifest,
                     {"size": len(data), "md5": digest(md5(data))})
        require(cloud("cat", root + row["name"] + "#" + generation(row)) == data,
                "Manifest readback mismatch")
    summary(doc, root)


def load(root, row, number):
    data = cloud("cat", root + row["name"] + "#" + generation(row))
    check_remote(row, {"size": len(data), "md5": digest(md5(data))})
    doc = json.loads(data)
    validate(doc, number)
    return doc


def fresh():
    require(not os.path.lexists(WORK), "Restore needs a fresh checkout without work/")


def recover(root, doc, restore):
    """Check every file before exposing a restored tree. Verify uses one file of disk."""
    with tempfile.TemporaryDirectory(prefix=".atg-restore-", dir="." if restore else None) as folder:
        stage = Path(folder) / "work"
        stage.mkdir(mode=0o700)
        tmp = Path(folder) / "payload"
        verified = {}
        for entry in doc["files"]:
            uri = root + entry["object"] + "#" + entry["generation"]
            key = (uri, entry["size"], entry["sha256"], entry["md5"])
            if key not in verified:
                cloud("cp", uri, str(tmp), "--do-not-decompress")
            elif restore:
                shutil.copyfile(verified[key], tmp)
            else:
                continue
            require(stat.S_ISREG(tmp.lstat().st_mode), "Download is not a regular file")
            checks = hash_file(tmp)
            require(all(entry[k] == v for k, v in checks.items()),
                    f"File verification failed: {entry['path']}")
            if restore:
                path = stage / entry["path"]
                path.parent.mkdir(parents=True, exist_ok=True)
                require(not os.path.lexists(path), "Local filename collision")
                tmp.chmod(0o600)
                tmp.rename(path)
                verified[key] = path
            else:
                verified[key] = None
                tmp.unlink()
        if restore:
            fresh()
            stage.rename(WORK)
    print("Restored work/" if restore else "Verified all file sizes and SHA-256 hashes")
    summary(doc, root)


def probe(root):
    """Use a separate namespace and two tiny synthetic revisions, never local footage."""
    import uuid
    repo = Path.cwd()
    root += f"checks/{uuid.uuid4().hex}/"
    with tempfile.TemporaryDirectory() as folder:
        subprocess.run(["git", "clone", "--quiet", "--local", "--no-hardlinks",
                        str(repo), folder], check=True)
        try:
            os.chdir(folder)
            WORK.mkdir(mode=0o700)
            marker = WORK / "edit.txt"
            for n in (1, 2):
                marker.write_text(f"synthetic revision {n}", encoding="utf-8")
                save(root, f"probe {n}")
            versions, _ = catalog(root)
            require(sorted(versions) == [1, 2], "Probe version count mismatch")
            WORK.rename("original")
            for n in (1, 2):
                recover(root, load(root, versions[n], n), True)
                require(marker.read_text(encoding="utf-8") == f"synthetic revision {n}",
                        "Probe restored the wrong bytes")
                WORK.rename(f"checked-{n}")
            print("Storage probe passed. Two revisions recovered in isolation.")
        finally:
            os.chdir(repo)


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("plan", help="Inspect all files under work/ offline")
    commands.add_parser("save", help="Save a new checkpoint").add_argument("--label", required=True)
    commands.add_parser("probe", help="Write and restore two tiny synthetic versions under checks/")
    commands.add_parser("list", help="Show completed checkpoints and private video locations")
    for action in ("verify", "restore"):
        commands.add_parser(action, help=f"Download and {action} a checkpoint").add_argument("version")
    args = parser.parse_args()
    if args.action == "plan":
        return save(None, None)
    bucket = os.environ.get("ATG_GCS_BUCKET", "")
    require(re.fullmatch(r"[a-z0-9][a-z0-9._-]{1,220}[a-z0-9]", bucket)
            and all(1 <= len(part) <= 63 for part in bucket.split(".")),
            "Set ATG_GCS_BUCKET to the bare bucket name")
    root = f"gs://{bucket}/"
    if args.action == "probe":
        return probe(root)
    if args.action == "save":
        return save(root, args.label)
    if args.action == "restore":
        fresh()
        checkout()
    if args.action == "list":
        versions, _ = catalog(root)
        if not versions:
            print("No checkpoints.")
        for number in sorted(versions):
            summary(load(root, versions[number], number), root)
        return
    require(re.fullmatch(r"v?[0-9]{1,6}", args.version), "Expected a version such as 1 or v000001")
    number = int(args.version.lstrip("v"))
    versions, _ = catalog(root)
    require(number in versions, "Checkpoint not found")
    recover(root, load(root, versions[number], number), args.action == "restore")


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.CalledProcessError, ValueError, TypeError, KeyError) as error:
        sys.exit(f"ATG checkpoint error: {error}")
