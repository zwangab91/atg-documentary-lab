"""Read-only production inventory. Run in the project with Python 3.9+."""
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

ROOT = Path(__file__).resolve().parent
OPENINGS = {"O1": "Reported discovery", "O2": "Viewer participation", "O3": "Investigation"}
STORIES = {"N1": "News", "N2": "Mystery", "N3": "Framework"}
PACKAGES = {"P1": "Familiar mystery", "P2": "Unexpected connection", "P3": "Unified framework"}
TRIO = ("O1N1", "O2N3", "O3N2")
ALL = tuple(a+b for a in OPENINGS for b in STORIES)
MODES = {"FULL3": TRIO, "FULL9": ALL}
CLAIMS = ("claim_id", "wording", "source_url", "section_or_theorem", "version_or_date",
          "verified_on", "status", "limits", "cut_timecodes", "review_status", "review_evidence")

def matrix():
    for film in ALL:
        for p in PACKAGES:
            yield (film+"-"+p, film, OPENINGS[film[:2]], STORIES[film[2:]], p, PACKAGES[p],
                   "yes" if film in TRIO else "no",
                   "ABC"[TRIO.index(film)] if film in TRIO and p=="P2" else "",
                   "deliver/"+film+"/film.mp4", "deliver/packages/"+p)

def inventory(mode):
    yield from ("shared/brief.md", "shared/claims.csv", "shared/rights.csv",
                "deliver/HANDOFF.md", "PROGRESS.md")
    for name in PACKAGES:
        for suffix in ("title.txt", "thumbnail.jpg"):
            yield "deliver/packages/"+name+"/"+suffix
    for name in MODES[mode]:
        for suffix in ("film.mp4", "en.srt", "description.md", "review.md"):
            yield "deliver/"+name+"/"+suffix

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

def claim_issues(rows, mode):
    """Check review records, not the truth of the claims."""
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
        covered.update(re.findall(
            r"\b(O[1-3]N[1-3])@(?:\d{1,2}:)?[0-5]?\d:[0-5]\d\b(?!:\d)",
            fields["cut_timecodes"]))
    for film in MODES[mode]:
        if film not in covered:
            issues.append(f"no timestamped claim for {film}")
    return issues

def duration_notes(name, seconds):
    """Runtime is a planning aid. A reviewer assesses whether the film is complete."""
    if 22*60 <= seconds <= 28*60:
        return []
    return [f"{name} outside the usual 22–28 min. Review completeness and pacing."]

def audit(mode, decode=False, root=ROOT):
    problems, notes, times, seen = [], [], {}, {}
    for name in inventory(mode):
        f = root/name
        try:
            if not f.is_file() or f.stat().st_size==0:
                raise ValueError("missing or empty")
            if f.suffix in (".jpg",".mp4"):
                d = read_media(f,decode)
                digest = hash_file(f)
                if digest in seen:
                    raise ValueError("byte-identical to "+seen[digest])
                seen[digest]=name
                if d is not None:
                    times[f.parent.name]=d
                    notes.extend(duration_notes(name, d))
            elif f.suffix == ".srt":
                count, stop = timing(f.read_text(encoding="utf-8-sig"))
                runtime = times.get(f.parent.name)
                if runtime and stop>runtime+0.5:
                    raise ValueError("captions run beyond movie")
                if runtime and (stop < runtime-60 or count<30):
                    notes.append(name+" review caption coverage")
            elif f.suffix == ".csv":
                with f.open(encoding="utf-8-sig",newline="") as stream:
                    rows = list(csv.DictReader(stream))
                if not rows or not any(any((v or "").strip() for v in r.values() if isinstance(v,str)) for r in rows):
                    raise ValueError("empty register")
                if f.name=="claims.csv":
                    problems.extend(name+" — "+issue for issue in claim_issues(rows, mode))
            else:
                data = f.read_text(encoding="utf-8-sig").strip()
                if not data:
                    raise ValueError("empty text")
                if f.name in ("review.md", "HANDOFF.md"):
                    for gate in ("SCIENCE", "CLARITY"):
                        verdicts = [line.strip() for line in data.splitlines()
                                    if line.strip().startswith(gate+"=")]
                        if verdicts != [gate+"=PASS"]:
                            raise ValueError(f"expected one {gate}=PASS after independent review")
                if f.name=="title.txt":
                    if len(data)>100 or "\n" in data:
                        raise ValueError("expected one title up to 100 characters")
                    key = "title_"+data.casefold()
                    if key in seen:
                        raise ValueError("same title as "+seen[key])
                    seen[key]=name
        except (OSError,ValueError,TypeError,KeyError,csv.Error) as e:
            problems.append(name+" — "+str(e))
    if times and max(times.values())-min(times.values())>120:
        notes.append("Duration spread exceeds two minutes. Document comparability.")
    return problems,notes,times

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("plan","status","check"))
    p.add_argument("mode",choices=tuple(MODES))
    p.add_argument("--decode",action="store_true",help="Fully decode media in check mode")
    a=p.parse_args()
    if a.decode and a.action!="check":
        p.error("--decode requires check")
    if a.action=="plan":
        for film in MODES[a.mode]:
            print(film,OPENINGS[film[:2]],"+",STORIES[film[2:]],"• full film")
        print("Initial comparison uses P2 with",", ".join(TRIO))
        print(len(MODES[a.mode])*3,"possible film–package pairs. No upload or test started.")
        return 0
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
    print("File and review-record checks passed. Scientific accuracy, clarity and completeness still require independent review. See ACCEPTANCE.md.")
    return 0

if __name__=="__main__":
    sys.exit(main())
