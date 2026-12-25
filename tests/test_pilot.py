import csv
import re
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
import pilot as p

class ProductionTests(unittest.TestCase):
    def read(self,name):
        with (p.ROOT/"tracking"/name).open(encoding="utf-8-sig",newline="") as s:
            return list(csv.reader(s))

    def test_matrix(self):
        lines=self.read("matrix.csv")
        self.assertEqual(lines[1:],[list(row) for row in p.matrix()])
        self.assertEqual(len({r[0] for r in lines[1:]}),27)
        self.assertEqual({r[7]:r[1] for r in lines[1:] if r[7]},dict(zip("ABC",p.TRIO)))
        self.assertTrue(all(r[4]=="P2" for r in lines[1:] if r[7]))
        self.assertEqual(len([r for r in lines[1:] if r[6]=="yes"]),9)
        for k in (0,2):
            self.assertEqual(len({f[k:k+2] for f in p.TRIO}),3)

    def test_registers(self):
        for f in (p.ROOT/"tracking").glob("*.csv"):
            data=self.read(f.name)
            self.assertTrue(all(len(row)==len(data[0]) for row in data),f.name)
        self.assertTrue(all(not any(r[5:]) for r in self.read('results.csv')[1:]))
        self.assertEqual(len(self.read("production.csv")),10)

    def test_links(self):
        for f in p.ROOT.glob("*.md"):
            txt=f.read_text(encoding="utf-8")
            self.assertNotIn(chr(167),txt)
            for link in re.findall(r'\]\(([^)]+)\)',txt):
                if not link.startswith('https://'):
                    self.assertTrue((p.ROOT/link).exists(),link)

    def test_modes(self):
        a,b = [set(p.inventory(mode)) for mode in p.MODES]
        self.assertTrue(a < b)
        self.assertIn("shared/references.csv", a)
        self.assertEqual(len(b)-len(a),24)
        with tempfile.TemporaryDirectory() as d:
            for mode in p.MODES:
                self.assertEqual(len(p.audit(mode,root=Path(d))[0]),len(list(p.inventory(mode))))

    def test_science_register(self):
        self.assertEqual(self.read("claims-template.csv")[0], list(p.CLAIMS))
        row = dict.fromkeys(p.CLAIMS, "test-only")
        row.update(status="reported result", review_status="PASS",
                   cut_timecodes=", ".join(f+"@02:08" for f in p.TRIO))
        self.assertEqual(p.claim_issues([row], "FULL3"), [])
        self.assertEqual(len(p.claim_issues([row], "FULL9")), 6)
        self.assertTrue(p.claim_issues([row, row], "FULL3"))
        for field in ("source_url", "review_evidence", "section_or_theorem", "limits"):
            with self.subTest(field=field):
                self.assertTrue(p.claim_issues([{**row, field:" "}], "FULL3"))
        for status in ("OPEN", "BLOCKED", "", "unreviewed"):
            with self.subTest(status=status):
                self.assertTrue(p.claim_issues([{**row, "review_status":status}], "FULL3"))
        for ref in ("O1N1@title", "O1N1@00:00:92", "P2@thumbnail"):
            bad = {**row, "cut_timecodes":row["cut_timecodes"].replace("O1N1@02:08", ref)}
            self.assertTrue(p.claim_issues([bad], "FULL3"))

    def review_fixture(self, root, name):
        (root/"work").mkdir(exist_ok=True)
        (root/"work/edit.py").write_text("# Test project\n")
        f = root/name
        f.parent.mkdir(parents=True, exist_ok=True)
        extra = ("RECOVERY=VERIFIED" if f.name=="HANDOFF.md" else
                 "SOURCE=work/edit.py\nCOMPARE=QUANTA@00:01:00 CUT@00:02:08")
        f.write_text("Independent review fixture. The animation at 02:08 explains the shared idea.\n"
                     "SCIENCE=PASS\nCLARITY=PASS\nCRAFT=PASS\nVERDICT=READY\n"+extra+"\n")
        return f

    def test_release_needs_consistent_decisions_for_film_and_packaging(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("deliver/HANDOFF.md", "deliver/O1N1/review.md"):
                f = self.review_fixture(root, name)
                valid = f.read_text()
                with patch.object(p, "inventory", return_value=[name]):
                    self.assertEqual(p.audit("FULL3", root=root)[0], [])
                    for line in valid.splitlines()[1:]:
                        key = line.split("=")[0]
                        for replacement in ("", key+"=OPEN", key+"=BLOCKED",
                                            line+"\n"+line, line+"\n"+key+"=BLOCKED"):
                            with self.subTest(name=name, key=key, replacement=replacement):
                                f.write_text(valid.replace(line, replacement))
                                self.assertTrue(p.audit("FULL3", root=root)[0])
                    for contradiction in ("Blocked", "Needs revision", "Overall verdict: Blocked"):
                        with self.subTest(name=name, contradiction=contradiction):
                            f.write_text(contradiction+"\n"+valid)
                            self.assertTrue(p.audit("FULL3", root=root)[0])
                    f.write_text(valid.replace("VERDICT=READY", "VERDICT=NEEDS_REVISION"))
                    self.assertTrue(p.audit("FULL3", root=root)[0])
                    f.write_text(valid.split("\n", 1)[1])
                    self.assertTrue(p.audit("FULL3", root=root)[0])

    def test_cut_comparison_needs_known_reference_and_both_times(self):
        name = "deliver/O1N1/review.md"
        with tempfile.TemporaryDirectory() as tmp, patch.object(p, "inventory", return_value=[name]):
            root = Path(tmp)
            f = self.review_fixture(root, name)
            valid = f.read_text()
            for ref in p.reference_sources():
                with self.subTest(reference=ref):
                    f.write_text(valid.replace("QUANTA", ref))
                    self.assertEqual(p.audit("FULL3", root=root)[0], [])
            for comparison in ("3B1B@00:01:00 CUT@00:02:08", "OTHER@00:01:00 CUT@00:02:08",
                               "QUANTA@00:60:00 CUT@00:02:08",
                               "QUANTA@00:01:00 CUT@00:02:99", "QUANTA@00:01:00", "CUT@00:02:08"):
                with self.subTest(comparison=comparison):
                    f.write_text(valid.replace("QUANTA@00:01:00 CUT@00:02:08", comparison))
                    self.assertTrue(p.audit("FULL3", root=root)[0])

    def test_source_must_be_a_private_editable_file(self):
        name = "deliver/O1N1/review.md"
        with tempfile.TemporaryDirectory() as tmp, patch.object(p, "inventory", return_value=[name]):
            root = Path(tmp)
            f = self.review_fixture(root, name)
            valid = f.read_text()
            (root/"work/empty.py").touch()
            (root/"work/render.mp4").write_bytes(b"export")
            (root/"elsewhere.py").write_text("# Untracked source outside work\n")
            for source in ("work/missing.py", "work/empty.py", "work/../elsewhere.py",
                           "work/render.mp4", "work/", str(root/"work/edit.py")):
                with self.subTest(source=source):
                    f.write_text(valid.replace("work/edit.py", source))
                    self.assertTrue(p.audit("FULL9", root=root)[0])

    def write_rows(self, path, row, *others):
        with path.open("w", newline="", encoding="utf-8-sig") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(row))
            writer.writeheader()
            writer.writerows((row, *others))

    def test_reference_selection_matches_readme(self):
        sources = p.reference_sources()
        youtube = "https://www.youtube.com/watch?v="
        self.assertEqual(sources["QUANTA"], youtube+"_bJeKUosqoY")
        self.assertEqual(sources["HORIZON"], "https://www.dailymotion.com/video/x223gx8")
        for prefix, videos in (
            ("QUANTA_", "zlm1aajH6gY PFJg8_-cTds 5J3tYU_-IZI fDAPJ7rvcUw"),
            ("3B1B_", "sD0NjbwqlYw EK32jo7i5LQ X8jsijhllIA aircAruvnKk wjZofJX0v4M bBC-nXj3Ng4"),
        ):
            self.assertCountEqual([url for ref, url in sources.items() if ref.startswith(prefix)],
                                  [youtube+video for video in videos.split()])
        self.assertEqual(len(sources), 12)
        readme = (p.ROOT/"README.md").read_text(encoding="utf-8")
        for ref, url in sources.items():
            self.assertRegex(readme, rf"(?m)^\|\s*`?{re.escape(ref)}`?\s*\|.*\]\({re.escape(url)}\)")

    def reference_fixture(self):
        fields, *rows = self.read("references-template.csv")
        notes = dict(viewer="test fixture", coverage="FULL_AV", timecode="00:01:00",
                     observation="A cue follows the picture.", effect="Attention shifts.",
                     lesson="Test the timing of the cue.")
        return [{**dict(zip(fields, row)), **notes} for row in rows]

    def test_reference_review_requires_complete_individual_viewing_records(self):
        name = "shared/references.csv"
        with tempfile.TemporaryDirectory() as tmp, patch.object(p, "inventory", return_value=[name]):
            root = Path(tmp)
            (root/"shared").mkdir()
            rows = self.reference_fixture()
            for i, row in enumerate(rows):
                with self.subTest(missing=row["reference_id"]):
                    self.write_rows(root/name, *(rows[:i]+rows[i+1:]))
                    self.assertTrue(p.audit("FULL9", root=root)[0])
            first, *others = rows
            self.write_rows(root/name, first, first, *others)
            self.assertTrue(p.audit("FULL9", root=root)[0])
            replacement = "https://example.org/test-video"
            cases = [(key, " ") for key in first if key != "substitution"]
            cases += [("coverage", "TRANSCRIPT"), ("coverage", "PARTIAL"), ("timecode", "00:61:00"),
                      ("source", replacement), ("reference_id", "UNKNOWN")]
            for key, value in cases:
                with self.subTest(key=key, value=value):
                    self.write_rows(root/name, {**first, key:value}, *others)
                    self.assertTrue(p.audit("FULL9", root=root)[0])
            for source, ok in ((others[0]["source"], False), (replacement, True)):
                self.write_rows(root/name, dict(first, source=source, substitution="Original unavailable"), *others)
                self.assertEqual(not p.audit("FULL9", root=root)[0], ok)

    def test_comparison_must_match_viewing_record_and_actual_cut_length(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            review = self.review_fixture(root, "deliver/O1N1/review.md").read_text()
            rows = self.reference_fixture()
            next(row for row in rows if row["reference_id"]=="QUANTA")["timecode"] = "00:00:25 00:01:00"
            study = p.reference_study(rows)
            p.check_review(review, False, root, study, 129)
            with self.assertRaisesRegex(ValueError, "absent"):
                p.check_review(review.replace("00:01:00", "00:01:01"), False, root, study, 129)
            with self.assertRaisesRegex(ValueError, "outside"):
                p.check_review(review, False, root, study, 128)

    def rights_fixture(self, root, references):
        (root/"private").mkdir(exist_ok=True)
        (root/"private/proof.md").write_text("Test proof of authorship")
        row = dict(asset="diagram", origin="original", source_url_or_path="work/edit.py",
                   permissions_or_license="owned", proof_path="private/proof.md",
                   credit="team", cut_timecodes=references, disclosure_decision="original art",
                   clearance="CLEARED")
        self.assertEqual(self.read("rights-template.csv")[0], list(row))
        return row

    def test_rights_need_clearance_and_accessible_proof(self):
        name = "shared/rights.csv"
        with tempfile.TemporaryDirectory() as tmp, patch.object(p, "inventory", return_value=[name]):
            root = Path(tmp)
            (root/"shared").mkdir()
            row = self.rights_fixture(root, ", ".join(f+"@02:08" for f in p.TRIO))
            (root/"private/empty.md").touch()
            (root/"public.md").write_text("Outside private storage")
            for folder in ("private", "shared", "work"):
                proof_path = folder+"/proof.md"
                (root/folder).mkdir(exist_ok=True)
                (root/proof_path).write_text("Test proof")
                self.write_rows(root/name, {**row, "proof_path":proof_path})
                self.assertEqual(p.audit("FULL3", root=root)[0], [])
            self.write_rows(root/name, {**row, "permissions_or_license":"Open Font License"})
            self.assertEqual(p.audit("FULL3", root=root)[0], [])
            self.write_rows(root/name, {k:v for k,v in row.items() if k!="clearance"})
            self.assertTrue(p.audit("FULL3", root=root)[0])
            cases = [(field, " ") for field in row]
            cases.extend([("clearance", "OPEN"), ("clearance", "BLOCKED"),
                          ("permissions_or_license", "open"),
                          ("permissions_or_license", "unresolved"),
                          ("proof_path", "private/missing.md"), ("proof_path", "private/empty.md"),
                          ("proof_path", "private/../public.md"),
                          ("proof_path", str(root/"private/proof.md"))])
            for field, value in cases:
                with self.subTest(field=field, value=value):
                    self.write_rows(root/name, {**row, field:value})
                    self.assertTrue(p.audit("FULL3", root=root)[0])

    def test_private_references_cannot_point_outside_their_folders(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/"work").mkdir()
            (root/"public.py").write_text("outside")
            (root/"work/link.py").symlink_to(root/"public.py")
            with self.assertRaises(ValueError):
                p.private_file(root, "work/link.py", ("work",))

    def test_shared_edit_is_valid_for_both_modes_until_removed(self):
        for mode, cuts in p.MODES.items():
            with self.subTest(mode=mode), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                refs = ", ".join(f+"@02:08" for f in cuts)
                for name in p.inventory(mode):
                    f = root/name
                    f.parent.mkdir(parents=True, exist_ok=True)
                    if f.name in ("HANDOFF.md", "review.md"):
                        self.review_fixture(root, name)
                    elif f.name=="rights.csv":
                        self.write_rows(f, self.rights_fixture(root, refs))
                    elif f.name=="references.csv":
                        self.write_rows(f, *self.reference_fixture())
                    elif f.name=="claims.csv":
                        row = dict.fromkeys(p.CLAIMS, "fixture")
                        row.update(review_status="PASS", cut_timecodes=refs)
                        self.write_rows(f, row)
                    elif f.suffix==".srt":
                        f.write_text("1\n00:00:00,000 --> 00:00:02,010\nThe two rulers.\n")
                    else:
                        f.write_text("Fixture for "+name)
                with patch.object(p, "read_media", side_effect=lambda f, _: 1500 if f.suffix==".mp4" else None):
                    self.assertEqual(p.audit(mode, root=root)[0], [])
                    (root/"work/edit.py").unlink()
                    errors = p.audit(mode, root=root)[0]
                    for cut in cuts:
                        self.assertTrue(any("deliver/"+cut+"/review.md" in s for s in errors), errors)

    def test_runtime_is_advisory(self):
        with tempfile.TemporaryDirectory() as tmp:
            name = "deliver/O2N3/film.mp4"
            path = Path(tmp)/name
            path.parent.mkdir(parents=True)
            path.write_bytes(b"test fixture")
            for minutes in (14, 15, 25, 32):
                with patch.object(p, "inventory", return_value=[name]), \
                     patch.object(p, "read_media", return_value=minutes*60):
                    errors, notes, times = p.audit("FULL3", root=Path(tmp))
                self.assertFalse(errors)
                self.assertEqual(bool(notes), minutes != 25)
                self.assertEqual(times["O2N3"], minutes*60)

    def test_production_labels(self):
        prod = self.read("production.csv")[1:]
        self.assertEqual({r[0] for r in prod}, set(p.ALL))
        for row in prod:
            self.assertEqual(row[3], p.OPENINGS[row[0][:2]])
            self.assertEqual(row[4], p.STORIES[row[0][2:]])

    def test_captions(self):
        s="1\n00:00:00,000 --> 00:00:02,010\nThe two rulers.\n"
        self.assertAlmostEqual(p.timing(s)[1],2.01)
        for bad in ("",s+"\n"+s,s.replace("00:00:00,000","00:01:00,000"),s.replace("The two rulers."," ")):
            with self.assertRaises(ValueError):
                p.timing(bad)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "media tools unavailable")
    def test_probe_and_decode(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"fixture.mp4"
            cmd=["ffmpeg","-nostdin","-v","error","-f","lavfi","-i","color=c=black:s=1920x1080:r=24:d=0.25",
                 "-f","lavfi","-i","anullsrc=channel_layout=stereo:sample_rate=48000","-t","0.25",
                 "-c:v","libx264","-preset","ultrafast","-c:a","aac",str(path)]
            subprocess.run(cmd,check=True)
            self.assertGreater(p.read_media(path,True),0)
            image=Path(d)/"fixture.jpg"
            subprocess.run(["ffmpeg","-v","error","-i",str(path),"-frames:v","1",str(image)],check=True)
            self.assertIsNone(p.read_media(image,True))
            broken=Path(d)/"broken.mp4"
            broken.write_bytes(path.read_bytes()[:12])
            with self.assertRaises(ValueError):
                p.read_media(broken,False)
