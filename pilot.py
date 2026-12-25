"""Private delivery checks. Only prepare writes review drafts. Requires Python 3.9+."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
OPENINGS = {"O1": "Reported discovery", "O2": "Viewer participation", "O3": "Investigation"}
STORIES = {"N1": "News", "N2": "Mystery", "N3": "Framework"}
PACKAGES = {"P1": "Familiar mystery", "P2": "Unexpected connection", "P3": "Unified framework"}
TRIO = ("O1N1", "O2N3", "O3N2")
ALL = tuple(a+b for a in OPENINGS for b in STORIES)
MODES = {"FULL3": TRIO, "FULL9": ALL}
DIMENSIONS = ("SCIENCE", "CLARITY", "CRAFT")
PANEL = tuple(f"{dimension}_{n}" for dimension in DIMENSIONS for n in range(1, 4))
PANEL_PREFIXES = tuple(d+"_" for d in DIMENSIONS) + ("RECHECK_",)
REVIEW_FORMAT = "2"
CLAIMS = ("claim_id", "wording", "source_url", "section_or_theorem", "version_or_date",
          "verified_on", "status", "limits", "cut_timecodes", "review_status", "review_evidence")
RIGHTS = ("asset", "origin", "source_url_or_path", "permissions_or_license", "proof_path",
          "credit", "cut_timecodes", "disclosure_decision", "clearance")
STAMP = r"[0-9]{2}:[0-5][0-9]:[0-5][0-9]"

def reference_sources():
    with (ROOT/"tracking/references-template.csv").open(encoding="utf-8-sig", newline="") as stream:
        return {row["reference_id"]:row["source"] for row in csv.DictReader(stream)}

def matrix():
    for film in ALL:
        for p in PACKAGES:
            yield (film+"-"+p, film, OPENINGS[film[:2]], STORIES[film[2:]], p, PACKAGES[p],
                   "yes" if film in TRIO else "no",
                   "ABC"[TRIO.index(film)] if film in TRIO and p=="P2" else "",
                   "deliver/"+film+"/film.mp4", "deliver/packages/"+p)

def film_files(film):
    return tuple(f"deliver/{film}/{s}" for s in ("film.mp4", "en.srt", "description.md"))

def package_files(package):
    return tuple(f"deliver/packages/{package}/{s}" for s in ("title.txt", "thumbnail.jpg"))

def inventory(mode):
    yield from ("shared/brief.md", "shared/claims.csv", "shared/rights.csv", "shared/references.csv",
                "PROGRESS.md")
    for name in PACKAGES:
        yield from package_files(name)
    for name in MODES[mode]:
        yield from film_files(name)
        yield f"deliver/{name}/review.md"
    yield "deliver/HANDOFF.md"

def timing(srt):
    blocks = re.split(r"\n\s*\n", srt.lstrip("\ufeff").strip().replace("\r\n","\n"))
    stamp = r"(\d{2,}):([0-5]\d):([0-5]\d),(\d{3})"
    end = 0
    for b in blocks:
        lines = b.splitlines()
        if len(lines)<3 or not lines[0].isdigit() or not "".join(lines[2:]).strip():
            raise ValueError("invalid or empty SRT cue")
        match = re.fullmatch(stamp+r"\s+-->\s+"+stamp, lines[1].strip())
        if not match:
            raise ValueError("malformed SRT timestamp")
        nums = list(map(int, match.groups()))
        start, stop = [sum(n*k for n,k in zip(nums[i:i+4], (3600,60,1,0.001))) for i in (0,4)]
        if start < end-0.001 or stop <= start:
            raise ValueError("overlapping, unordered or nonpositive SRT cue")
        end = stop
    return len(blocks), end

def hash_file(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for data in iter(lambda:f.read(1024*1024), b""):
            h.update(data)
    return h.hexdigest()

def read_media(path, decode):
    if not shutil.which("ffprobe"):
        raise ValueError("ffprobe missing")
    p = subprocess.run(["ffprobe","-v","error","-show_streams","-show_format",
                        "-of","json",str(path)], capture_output=True,text=True)
    if p.returncode or p.stderr.strip():
        raise ValueError("ffprobe failed "+p.stderr[:200])
    data = json.loads(p.stdout)
    video = [s for s in data["streams"] if s["codec_type"]=="video" and
             not s.get("disposition",{}).get("attached_pic")]
    if not video:
        raise ValueError("no picture")
    v = video[0]
    w,h = int(v["width"]),int(v["height"])
    if h<=0 or w*9 != h*16 or v.get("sample_aspect_ratio","1:1") not in ("1:1","N/A","0:1"):
        raise ValueError("expected square pixels and 16:9")
    duration = None
    if path.suffix == ".jpg":
        if w<1280 or v["codec_name"]!="mjpeg":
            raise ValueError("expected JPEG at least 1280x720")
    else:
        audio = [s for s in data["streams"] if s["codec_type"]=="audio"]
        if len(video)!=1 or len(audio)!=1 or w<1920 or v["codec_name"]!="h264" or audio[0]["codec_name"]!="aac":
            raise ValueError("expected one 1080p+ H.264 picture and one AAC track")
        if "mp4" not in data["format"]["format_name"].split(","):
            raise ValueError("expected MP4 container")
        duration = float(data["format"]["duration"])
        if not math.isfinite(duration) or duration<=0:
            raise ValueError("invalid duration")
        if "duration" in audio[0] and "duration" in v and abs(float(audio[0]["duration"])-float(v["duration"]))>1:
            raise ValueError("audio and video lengths differ by over one second")
    if decode:
        if not shutil.which("ffmpeg"):
            raise ValueError("ffmpeg missing")
        p = subprocess.run(["ffmpeg","-v","error","-xerror","-nostdin","-i",str(path),
                            "-map","0:v:0","-map","0:a?","-f","null","-"],capture_output=True,text=True)
        if p.returncode or p.stderr.strip():
            raise ValueError("decode failed "+p.stderr[:200])
    return duration

def claim_issues(rows, mode, durations=None):
    """Check each claim location against the available film durations."""
    issues, identifiers, covered = [], set(), set()
    for line, row in enumerate(rows, 2):
        fields = {key: (row.get(key) or "").strip() for key in CLAIMS}
        label = f"row {line}"
        missing = [k for k, v in fields.items() if not v]
        if missing:
            issues.append(f"{label} missing {', '.join(missing)}")
        if None in row:
            issues.append(f"{label} has extra CSV fields")
        key = fields["claim_id"]
        if key and key in identifiers:
            issues.append(f"{label} duplicates claim ID {key}")
        identifiers.add(key)
        if fields["review_status"] != "PASS":
            issues.append(f"{label} {key} needs scientific review (expected PASS)")
        locations = re.split(r"[\s,;|]+", fields["cut_timecodes"].strip(" ,;|\n\t"))
        for location in locations:
            target, _, value = location.partition("@")
            if target in PACKAGES and value in ("title", "thumbnail"):
                continue
            if target in ALL and value in ("description", "captions"):
                continue
            stamp = re.fullmatch(r"(?:(\d{1,2}):)?([0-5]?\d):([0-5]\d)", value)
            if target not in ALL or not stamp:
                issues.append(f"{label} {key} invalid claim location {location!r}")
                continue
            h, m, s = map(int, stamp.groups("0"))
            if durations and target in durations and h*3600 + m*60 + s >= durations[target]:
                issues.append(f"{label} {key} {location} falls outside the film")
                continue
            covered.add(target)
    for film in MODES[mode]:
        if film not in covered:
            issues.append(f"no timestamped claim for {film}")
    return issues

def private_file(root, value, folders):
    """Resolve a project-relative reference without following it outside private folders."""
    path = Path(value)
    if not path.parts or path.parts[0] not in folders or ".." in path.parts:
        raise ValueError(f"expected a relative file under {', '.join(folders)}")
    base = root.resolve()
    try:
        target = (base / path).resolve()
    except (OSError, RuntimeError) as exc:
        raise ValueError("cannot resolve file reference") from exc
    if not target.is_relative_to(base / path.parts[0]):
        raise ValueError("file points outside its private folder")
    if not target.is_file() or not target.stat().st_size:
        raise ValueError("missing or empty file")
    return target

def rights_issues(rows, root):
    """Check documented clearance and local supporting files. Reviewers assess permission."""
    issues = []
    for line, row in enumerate(rows, 2):
        label = f"row {line}"
        missing = [k for k in RIGHTS if not (row.get(k) or "").strip()]
        if missing:
            issues.append(f"{label} missing {', '.join(missing)}")
            continue
        if None in row:
            issues.append(f"{label} has extra CSV fields")
        if row["clearance"].strip() != "CLEARED":
            issues.append(f"{label} needs rights review (expected CLEARED)")
        license_text = row["permissions_or_license"].strip()
        if license_text.casefold() == "open" or re.match(
            r"^(unresolved|pending|unknown|blocked|denied|expired|uncleared|tbd|not cleared)\b",
            license_text, re.I
        ):
            issues.append(f"{label} has unresolved permissions")
        try:
            private_file(root, row["proof_path"].strip(), ("private", "shared", "work"))
        except ValueError as exc:
            issues.append(f"{label} proof_path: {exc}")
    return issues

def reference_study(rows):
    """Validate records of audiovisual viewing. Only a reviewer can attest to the viewing."""
    required = reference_sources()
    fields = ("reference_id", "source", "viewer", "coverage", "timecode", "observation", "effect", "lesson")
    times, sources = {}, set()
    for line, row in enumerate(rows, 2):
        missing = [key for key in fields if not (row.get(key) or "").strip()]
        if missing:
            raise ValueError(f"row {line} missing {', '.join(missing)}")
        ref, source = row["reference_id"].strip(), row["source"].strip()
        if None in row or ref not in required or ref in times or source in sources:
            raise ValueError(f"row {line} needs a distinct reference ID and source from the study")
        if source != required[ref] and not (row.get("substitution") or "").strip():
            raise ValueError(f"{ref} needs a reason for the substitute source")
        if row["coverage"].strip() != "FULL_AV":
            raise ValueError(f"{ref} needs complete audiovisual viewing")
        stamps = row["timecode"].split()
        if not all(re.fullmatch(STAMP, t) for t in stamps):
            raise ValueError(f"{ref} needs HH:MM:SS reference timestamps")
        times[ref] = set(stamps)
        sources.add(source)
    missing = required.keys() - times.keys()
    if missing:
        raise ValueError("missing viewing records for " + ", ".join(sorted(missing)))
    return times

def review_metadata(mode, film, digests, times):
    """A cut survives a change of scope. The joint decision covers all selected pairings."""
    def fingerprint(paths):
        entries = [(name, digests[name]) for name in paths]
        return hashlib.sha256(json.dumps(entries).encode()).hexdigest()

    if film:
        files = film_files(film)
        return {"VERSION": fingerprint(files), "REVIEW_FORMAT": REVIEW_FORMAT, "MASTER_SHA256": digests[files[0]],
                "SECONDS": f"{times[film]:.6f}"}
    return {"VERSION": fingerprint(name for cut in MODES[mode] for name in film_files(cut)),
            "REVIEW_FORMAT": REVIEW_FORMAT,
            **{p+"_SHA256": fingerprint(package_files(p)) for p in PACKAGES}}

def open_review(root, name, metadata):
    """Preserve current work, including superseded reviews. Never grant approval."""
    path = root/name
    if path.is_symlink() or path.parent.resolve() != root.resolve()/Path(name).parent:
        raise ValueError("review drafts require a local, non-symlinked delivery path")
    old = path.read_bytes() if path.exists() else b""
    if old:
        lines = old.decode("utf-8-sig").splitlines()
        if all(lines.count(f"{k}={v}") == 1 for k, v in metadata.items()):
            return "unchanged"
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix=path.stem+"-previous-",
                                         suffix=".md", delete=False) as backup:
            backup.write(old)
    fields = dict(metadata, SCIENCE="OPEN", CLARITY="OPEN", CRAFT="OPEN", VERDICT="OPEN")
    if path.name == "HANDOFF.md":
        fields["RECOVERY"] = "OPEN"
    else:
        fields.update(SOURCE="", COMPARE="")
        fields.update(dict.fromkeys(PANEL, "OPEN"))
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as draft:
        draft.write("".join(f"{k}={v}\n" for k, v in fields.items()).encode())
    Path(draft.name).replace(path)
    return "reopened" if old else "created"

def prepare(mode, root=ROOT):
    """Prepare each available cut independently, then the shared package review."""
    digests, times, problems = {}, {}, []
    for film in (*MODES[mode], None):
        name = f"deliver/{film}/review.md" if film else "deliver/HANDOFF.md"
        if not film and problems:
            break
        item = name
        try:
            inputs = film_files(film) if film else [f for p in PACKAGES for f in package_files(p)]
            for item in inputs:
                path = private_file(root, item, ("deliver",))
                digests[item] = hash_file(path)
                if item.endswith(".mp4"):
                    times[film] = read_media(path, False)
            item = name
            state = open_review(root, name, review_metadata(mode, film, digests, times))
            print(state, name)
        except (OSError, ValueError, TypeError, KeyError) as e:
            problems.append(f"{item} — {e}")
    return problems

def check_panel(fields):
    """Check independent-report records. Do not calculate a winner or grant approval."""
    def complete(parts, count):
        return len(parts) == count and all(v and not re.fullmatch(r"<[^>]+>", v) for v in parts)

    reviewers = set()
    for slot in PANEL:
        record = [v.strip() for v in fields.get(slot, "").split("|", 3)]
        if not complete(record, 4):
            raise ValueError(f"{slot} needs a reviewer ID, FULL_AV, finding and evidence")
        reviewer, coverage, finding, _ = record
        if reviewer.casefold() in reviewers:
            raise ValueError(f"{slot} repeats reviewer {reviewer} on this film")
        reviewers.add(reviewer.casefold())
        if coverage != "FULL_AV" or finding not in ("PASS", "CONCERN"):
            raise ValueError(f"{slot} needs a complete screening and PASS or CONCERN")
        recheck = "RECHECK_"+slot
        if finding == "CONCERN" or recheck in fields:
            result = [v.strip() for v in fields.get(recheck, "").split("|", 2)]
            if not complete(result, 3) or result[0] != "RESOLVED":
                raise ValueError(f"{recheck} needs RESOLVED, independent reviewer ID and evidence")
            if result[1].casefold() == reviewer.casefold():
                raise ValueError(f"{recheck} needs a different independent reviewer")

def check_review(data, handoff, root, study=None, duration=None, metadata=None):
    """Validate current decision lines and references, without grading creative work."""
    expected = dict.fromkeys(DIMENSIONS, "PASS")
    expected["VERDICT"] = "READY"
    expected.update(metadata or {})
    if handoff:
        expected["RECOVERY"] = "VERIFIED"
    else:
        expected["SOURCE"] = None
        expected["COMPARE"] = None
        expected.update(dict.fromkeys(PANEL))
        expected.update(dict.fromkeys("RECHECK_"+slot for slot in PANEL))
    fields = {}
    evidence = []
    for line in data.splitlines():
        line = line.strip()
        if not line or line.startswith("```"):
            continue
        key, sep, value = line.partition("=")
        key = key.strip().upper()
        if sep and key not in expected and key.startswith(PANEL_PREFIXES):
            raise ValueError(f"unexpected review field {key}")
        if sep and key in expected:
            if key in fields:
                raise ValueError(f"duplicate {key} decision or reference")
            fields[key] = value.strip()
            continue
        # A legacy verdict can contradict the current structured decision.
        if re.match(r"(?:(?:overall )?verdict:\s*)?(blocked|needs[ _]revision)\b",
                    line.strip("# *_.:"), re.I):
            raise ValueError("conflicting overall verdict")
        evidence.append(line)
    for key, required in expected.items():
        if required is not None and fields.get(key) != required:
            if metadata and key in metadata:
                raise ValueError(f"missing or stale {key}. Run prepare and recheck affected decisions")
            raise ValueError(f"expected {key}={required} after review")
    if not evidence:
        raise ValueError("review needs evidence beyond decision lines")
    if not handoff:
        check_panel(fields)
        pair = re.fullmatch(rf"(\w+)@({STAMP}) CUT@({STAMP})", fields.get("COMPARE", ""))
        if not pair:
            raise ValueError("expected COMPARE=ID@HH:MM:SS CUT@HH:MM:SS")
        ref, moment, cut = pair.groups()
        if ref not in (study if study is not None else reference_sources()):
            raise ValueError(f"unknown comparison reference {ref}")
        if study is not None and moment not in study[ref]:
            raise ValueError(f"{ref}@{moment} absent from the reference study")
        h, m, s = map(int, cut.split(":"))
        if duration is not None and 3600*h + 60*m + s >= duration:
            raise ValueError("comparison falls outside the film")
        try:
            source = private_file(root, fields.get("SOURCE", ""), ("work",))
        except ValueError as exc:
            raise ValueError(f"SOURCE: {exc}") from exc
        if source.suffix.lower() in {".mp4", ".mov", ".mkv", ".webm", ".avi", ".m4v"}:
            raise ValueError("SOURCE must point to an editable project or build script")

def file_state(path):
    stat = path.stat()
    return stat.st_dev, stat.st_ino, stat.st_size, stat.st_mtime_ns, stat.st_ctime_ns

def audit(mode, decode=False, root=ROOT):
    problems, notes, times, seen = [], [], {}, {}
    digests, states = {}, {}
    study = None
    claims = None
    for name in inventory(mode):
        f = root/name
        try:
            if not f.is_file() or f.stat().st_size==0:
                raise ValueError("missing or empty")
            states[name] = file_state(f)
            if f.name in ("film.mp4", "en.srt", "description.md", "title.txt", "thumbnail.jpg"):
                digests[name] = hash_file(f)
            if f.suffix in (".jpg",".mp4"):
                d = read_media(f,decode)
                digest = digests[name]
                if digest in seen:
                    raise ValueError("byte-identical to "+seen[digest])
                seen[digest]=name
                if d is not None:
                    times[f.parent.name]=d
            elif f.suffix == ".srt":
                count, stop = timing(f.read_text(encoding="utf-8-sig"))
                runtime = times.get(f.parent.name)
                if runtime and stop>runtime+0.5:
                    raise ValueError("captions run beyond movie")
                if runtime and (stop < runtime-60 or count<30):
                    notes.append(name+" review caption coverage")
            elif f.suffix == ".csv":
                with f.open(encoding="utf-8-sig",newline="") as stream:
                    reader = csv.DictReader(stream)
                    headers = reader.fieldnames or []
                    if len(set(headers)) != len(headers):
                        raise ValueError("duplicate register fields")
                    rows = list(reader)
                if not rows or not any(any((v or "").strip() for v in r.values() if isinstance(v,str)) for r in rows):
                    raise ValueError("empty register")
                if f.name=="claims.csv":
                    claims = rows
                elif f.name=="rights.csv":
                    problems.extend(name+" — "+issue for issue in rights_issues(rows, root))
                elif f.name=="references.csv":
                    study = reference_study(rows)
            else:
                data = f.read_text(encoding="utf-8-sig").strip()
                if not data:
                    raise ValueError("empty text")
                if f.name in ("review.md", "HANDOFF.md"):
                    film = f.parent.name if f.name=="review.md" else None
                    try:
                        metadata = review_metadata(mode, film, digests, times)
                    except KeyError as exc:
                        raise ValueError(f"cannot verify version without {exc}") from exc
                    check_review(data, film is None, root, study, times.get(film), metadata)
                if f.name=="title.txt":
                    if len(data)>100 or "\n" in data:
                        raise ValueError("expected one title up to 100 characters")
                    key = "title_"+data.casefold()
                    if key in seen:
                        raise ValueError("same title as "+seen[key])
                    seen[key]=name
        except (OSError,ValueError,TypeError,KeyError,csv.Error) as e:
            problems.append(name+" — "+str(e))
    # Inventory lists the claims register before the exported films.
    if claims is not None:
        problems.extend("shared/claims.csv — "+issue for issue in claim_issues(claims, mode, times))
    # Another editor can replace an already checked file during a long decode.
    for name, previous in states.items():
        try:
            if file_state(root/name) == previous:
                continue
        except OSError:
            pass
        problems.append(name+" — changed during the check. Recheck a stable copy")
    return problems,notes,times

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("plan","status","prepare","check"))
    p.add_argument("mode",choices=tuple(MODES))
    p.add_argument("--decode",action="store_true",help="Fully decode media in check mode")
    a=p.parse_args()
    if a.decode and a.action!="check":
        p.error("--decode requires check")
    if a.action=="plan":
        for film in MODES[a.mode]:
            print(film,OPENINGS[film[:2]],"+",STORIES[film[2:]],"• full film")
        print(len(MODES[a.mode])*len(PANEL), "independent full-film reviews per final round",
              "(3 science, 3 clarity and 3 craft per film).")
        print("Optional whole-film comparison under P2:",", ".join(TRIO))
        print(len(MODES[a.mode])*3,"possible film–package pairs. No upload or test started.")
        return 0
    if a.action=="prepare":
        problems = prepare(a.mode)
        for error in problems: print("PENDING", error)
        return int(bool(problems))
    if a.action=="status":
        paths=list(inventory(a.mode))
        missing=[x for x in paths if not (ROOT/x).is_file() or not (ROOT/x).stat().st_size]
        print(f"{len(paths)-len(missing)} of {len(paths)} delivery files present. Presence is not review.")
        for x in missing: print("MISSING",x)
        return 0
    failures,notes,minutes=audit(a.mode,a.decode)
    for tag,d in minutes.items(): print(tag,round(d/60,2),"min")
    for x in notes: print("REVIEW",x)
    for x in failures: print("FAIL",x)
    if failures: return 1
    print("Files and review records passed. Independent judgments and recovery still require evidence. See support/DELIVERY.md.")
    return 0

if __name__=="__main__":
    sys.exit(main())
