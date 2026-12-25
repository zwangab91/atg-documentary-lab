import csv
from contextlib import redirect_stdout
import io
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
        for f in [*p.ROOT.glob("*.md"), *(p.ROOT/"support").glob("*.md")]:
            txt=f.read_text(encoding="utf-8")
            self.assertNotIn(chr(167),txt)
            for link in re.findall(r'\]\(([^)]+)\)',txt):
                if not link.startswith('https://'):
                    self.assertTrue((f.parent/link).exists(), (f.name, link))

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

    def test_each_claim_location_must_be_valid_even_with_full_coverage(self):
        row = dict.fromkeys(p.CLAIMS, "fixture")
        row.update(review_status="PASS", cut_timecodes="O1N1@00:00 O2N3@01:00:00; O3N2@2:08")
        times = {"O1N1": 128, "O2N3": 3600.5, "O3N2": 129}
        extra = dict(row, claim_id="second", cut_timecodes=(
            "O1N1@description, O1N1@captions | P2@title P3@thumbnail, O1N1@00:02:07"))
        self.assertEqual(p.claim_issues([row, extra], "FULL3", times), [])
        for ref in ("O1N1@02:08", "O1N1@00:02:08", "O2N3@01:00:01", "O3N2@50:00",
                    "O4N1@00:10", "P1@02:08", "O3N2@00:60:00", "O1N1@02:08bad"):
            with self.subTest(ref=ref):
                bad = dict(extra, cut_timecodes=extra["cut_timecodes"]+", "+ref)
                errors = p.claim_issues([row, bad], "FULL3", times)
                self.assertEqual(len(errors), 1)
                self.assertIn(ref, errors[0])

    def test_audit_checks_claims_after_measuring_all_films(self):
        names = ["shared/claims.csv"] + [f"deliver/{film}/film.mp4" for film in p.ALL]
        with tempfile.TemporaryDirectory() as tmp, patch.object(p, "inventory", return_value=names), \
             patch.object(p, "read_media", return_value=1500):
            root = Path(tmp)
            for name in names:
                path = root/name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(name)
            row = dict.fromkeys(p.CLAIMS, "fixture")
            for stamp in ("24:59", "25:00", "50:00"):
                row.update(review_status="PASS", cut_timecodes=", ".join(f+"@"+stamp for f in p.ALL))
                self.write_rows(root/names[0], row)
                errors = p.audit("FULL9", root=root)[0]
                issues = [e for e in errors if "shared/claims.csv" in e]
                if stamp=="24:59":
                    self.assertEqual(issues, [])
                else:
                    for film in p.ALL:
                        self.assertTrue(any(f"{film}@{stamp} falls outside" in e for e in issues))

    def review_fixture(self, root, name):
        (root/"work").mkdir(exist_ok=True)
        (root/"work/edit.py").write_text("# Test project\n")
        f = root/name
        f.parent.mkdir(parents=True, exist_ok=True)
        extra = ("RECOVERY=VERIFIED" if f.name=="HANDOFF.md" else
                 "SOURCE=work/edit.py\nCOMPARE=QUANTA@00:01:00 CUT@00:02:08")
        if f.name == "review.md":
            extra += "".join(f"\n{slot}=agent-{i} | FULL_AV | PASS | Test report {i} at 02:08"
                             for i, slot in enumerate(p.PANEL, 1))
        f.write_text("Independent review fixture. The animation at 02:08 explains the shared idea.\n"
                     "SCIENCE=PASS\nCLARITY=PASS\nCRAFT=PASS\nVERDICT=READY\n"+extra+"\n")
        return f

    def test_independent_full_screenings_per_film(self):
        self.assertEqual(set(p.PANEL), {f"{dim}_{i}" for dim in ("SCIENCE", "CLARITY", "CRAFT")
                                       for i in range(1, 4)})
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data = self.review_fixture(root, "deliver/O1N1/review.md").read_text()
            for before, after in (("agent-9", "AGENT-1"), ("agent-7", " "), ("FULL_AV", "PARTIAL"),
                                  ("agent-8", "<reviewer ID>"), ("Test report 4 at 02:08", "<evidence>"),
                                  ("FULL_AV", "TRANSCRIPT"), ("PASS | Test report 1 at 02:08", "PASS | "),
                                  ("SCIENCE_1", "CRAFT_4"), ("CLARITY_2", "CLARITY_3")):
                with self.subTest(invalid=after), self.assertRaises(ValueError):
                    p.check_review(data.replace(before, after, 1), False, root)
            handoff = self.review_fixture(root, "deliver/HANDOFF.md").read_text()
            p.check_review(handoff, True, root)
            with self.assertRaises(ValueError):
                p.check_review(handoff+"SCIENCE_1=OPEN\n", True, root)

    def test_minority_concerns_require_evidence_even_with_aggregate_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data = self.review_fixture(root, "deliver/O1N1/review.md").read_text()
            for index, slot in enumerate(p.PANEL, 1):
                line = next(s for s in data.splitlines() if s.startswith(slot+"="))
                objection = data.replace(line, line.replace("PASS", "CONCERN"))
                recheck = f"RECHECK_{slot}=RESOLVED | independent-verifier | Test evidence\n"
                for note in ("", recheck.replace("RESOLVED", "OPEN"), recheck.replace("Test evidence", ""),
                             recheck.replace("independent-verifier", f"AGENT-{index}"),
                             recheck.replace("Test evidence", "<resolution and supporting evidence>"),
                             recheck.replace("independent-verifier", ""), recheck+recheck):
                    with self.subTest(slot=slot, note=note), self.assertRaises(ValueError):
                        p.check_review(objection+note, False, root)
                p.check_review(objection+recheck, False, root)
                other_member = f"agent-{index % 9 + 1}"
                p.check_review(objection+recheck.replace("independent-verifier", other_member), False, root)
            with self.assertRaises(ValueError):
                p.check_review(objection+recheck.replace("CRAFT_3", "CRAFT_2"), False, root)

    def test_release_needs_consistent_decisions_for_film_and_packaging(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("deliver/HANDOFF.md", "deliver/O1N1/review.md"):
                valid = self.review_fixture(root, name).read_text()
                def verify(text):
                    p.check_review(text, name.endswith("HANDOFF.md"), root)
                verify(valid)
                for line in valid.splitlines()[1:]:
                    key = line.split("=")[0]
                    for replacement in ("", key+"=OPEN", key+"=BLOCKED",
                                        line+"\n"+line, line+"\n"+key+"=BLOCKED"):
                        with self.subTest(name=name, key=key, replacement=replacement):
                            with self.assertRaises(ValueError):
                                verify(valid.replace(line, replacement))
                for contradiction in ("Blocked", "Needs revision", "Overall verdict: Blocked"):
                    with self.assertRaises(ValueError):
                        verify(contradiction+"\n"+valid)
                with self.assertRaises(ValueError):
                    verify(valid.replace("VERDICT=READY", "VERDICT=NEEDS_REVISION"))
                with self.assertRaises(ValueError):
                    verify(valid.split("\n", 1)[1])

    def test_cut_comparison_needs_known_reference_and_both_times(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            valid = self.review_fixture(root, "deliver/O1N1/review.md").read_text()
            for ref in p.reference_sources():
                with self.subTest(reference=ref):
                    p.check_review(valid.replace("QUANTA", ref), False, root)
            for comparison in ("3B1B@00:01:00 CUT@00:02:08", "OTHER@00:01:00 CUT@00:02:08",
                               "QUANTA@00:60:00 CUT@00:02:08", "QUANTA@00:01:00 CUT@00:02:99",
                               "QUANTA@00:01:00", "CUT@00:02:08"):
                with self.subTest(comparison=comparison), self.assertRaises(ValueError):
                    p.check_review(valid.replace("QUANTA@00:01:00 CUT@00:02:08", comparison), False, root)

    def test_source_must_be_a_private_editable_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            valid = self.review_fixture(root, "deliver/O1N1/review.md").read_text()
            (root/"work/empty.py").touch()
            (root/"work/render.mp4").write_bytes(b"export")
            (root/"elsewhere.py").write_text("# Untracked source outside work\n")
            for source in ("work/missing.py", "work/empty.py", "work/../elsewhere.py",
                           "work/render.mp4", "work/", str(root/"work/edit.py")):
                with self.subTest(source=source), self.assertRaises(ValueError):
                    p.check_review(valid.replace("work/edit.py", source), False, root)

    def write_rows(self, path, row, *others):
        with path.open("w", newline="", encoding="utf-8-sig") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(row))
            writer.writeheader()
            writer.writerows((row, *others))

    def test_reference_selection_matches_readme(self):
        sources = p.reference_sources()
        youtube = "https://www.youtube.com/watch?v="
        self.assertEqual(sources["QUANTA"], youtube+"_bJeKUosqoY")
        for prefix, videos in (
            ("QUANTA_", "zlm1aajH6gY PFJg8_-cTds 5J3tYU_-IZI fDAPJ7rvcUw"),
            ("3B1B_", "sD0NjbwqlYw EK32jo7i5LQ X8jsijhllIA aircAruvnKk wjZofJX0v4M bBC-nXj3Ng4"),
        ):
            self.assertCountEqual([url for ref, url in sources.items() if ref.startswith(prefix)],
                                  [youtube+video for video in videos.split()])
        self.assertEqual(len(sources), 11)
        readme = (p.ROOT/"README.md").read_text(encoding="utf-8")
        self.assertIn(f"all {len(sources)} films", readme)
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

    def production_fixture(self, root, mode):
        refs = ", ".join(f+"@02:08" for f in p.MODES[mode])
        for name in p.inventory(mode):
            f = root/name
            f.parent.mkdir(parents=True, exist_ok=True)
            if f.name in ("HANDOFF.md", "review.md"):
                continue
            if f.name=="rights.csv":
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
        with redirect_stdout(io.StringIO()):
            self.assertEqual(p.prepare(mode, root), [])
        self.assertTrue(p.audit(mode, root=root)[0])
        for name in p.inventory(mode):
            f = root/name
            if f.name in ("HANDOFF.md", "review.md"):
                version = f.read_text().split("SCIENCE=")[0]
                self.review_fixture(root, name)
                f.write_text(version+f.read_text())
        self.assertEqual(p.audit(mode, root=root)[0], [])

    @staticmethod
    def simulated_media(path, decode):
        return 1500 if path.suffix==".mp4" else None

    def test_shared_edit_is_valid_for_both_modes_until_removed(self):
        for mode, cuts in p.MODES.items():
            with self.subTest(mode=mode), tempfile.TemporaryDirectory() as tmp, \
                 patch.object(p, "read_media", self.simulated_media):
                root = Path(tmp)
                self.production_fixture(root, mode)
                (root/"work/edit.py").unlink()
                errors = p.audit(mode, root=root)[0]
                for cut in cuts:
                    self.assertTrue(any("deliver/"+cut+"/review.md" in s for s in errors), errors)

    def test_changes_invalidate_only_affected_approvals(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(p, "read_media", self.simulated_media):
            root = Path(tmp)
            self.production_fixture(root, "FULL9")
            for name in (*p.film_files("O1N1"), *(f for pkg in p.PACKAGES for f in p.package_files(pkg))):
                with self.subTest(file=name):
                    f = root/name
                    original = f.read_bytes()
                    f.write_bytes(original[:-1]+b"X")
                    issues = p.audit("FULL9", root=root)[0]
                    self.assertTrue(any("HANDOFF.md" in e and "stale" in e for e in issues), issues)
                    affected = [s.split("/")[1] for s in issues if "/review.md" in s and "stale" in s]
                    self.assertEqual(affected, ["O1N1"] if "/O1N1/" in name else [])
                    f.write_bytes(original)
            self.assertEqual(p.audit("FULL9", root=root)[0], [])
            for name in ("deliver/O1N1/review.md", "deliver/HANDOFF.md"):
                f = root/name
                original = f.read_text()
                version = original.splitlines()[0]
                for bad in ("", version+"\n"+version):
                    f.write_text(original.replace(version, bad))
                    self.assertTrue(p.audit("FULL9", root=root)[0])
                f.write_text(original)

    def test_prepare_preserves_unchanged_work_and_archives_superseded_review(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(p, "read_media", self.simulated_media), \
             redirect_stdout(io.StringIO()):
            root = Path(tmp)
            self.production_fixture(root, "FULL3")
            cut = root/"deliver/O1N1/review.md"
            other = root/"deliver/O2N3/review.md"
            prior, untouched = cut.read_bytes(), other.read_bytes()
            self.assertEqual(p.prepare("FULL3", root), [])
            self.assertEqual(p.audit("FULL3", root=root)[0], [])
            self.assertFalse(list(root.rglob("*-previous-*.md")))
            (cut.parent/"film.mp4").write_bytes(b"new master")
            self.assertEqual(p.prepare("FULL3", root), [])
            self.assertIn("VERDICT=OPEN", cut.read_text())
            for slot in p.PANEL:
                self.assertIn(slot+"=OPEN", cut.read_text().splitlines())
            self.assertIn("VERDICT=OPEN", (root/"deliver/HANDOFF.md").read_text())
            self.assertEqual(other.read_bytes(), untouched)
            self.assertIn(prior, [f.read_bytes() for f in root.rglob("*-previous-*.md")])
            self.assertTrue(p.audit("FULL3", root=root)[0])

    def test_prepare_archives_legacy_approvals_and_opens_only_film_panels(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(p, "read_media", self.simulated_media), \
             redirect_stdout(io.StringIO()):
            root = Path(tmp)
            self.production_fixture(root, "FULL3")
            film, handoff = root/"deliver/O1N1/review.md", root/"deliver/HANDOFF.md"
            for path in (film, handoff):
                lines = [line for line in path.read_text().splitlines()
                         if not line.startswith("REVIEW_FORMAT=") and line.partition("=")[0] not in p.PANEL]
                path.write_text("\n".join(lines)+"\n")
            previous = {path.read_bytes() for path in (film, handoff)}
            self.assertTrue(p.audit("FULL3", root=root)[0])
            self.assertEqual(p.prepare("FULL3", root), [])
            self.assertEqual(previous, {f.read_bytes() for f in root.rglob("*-previous-*.md")})
            self.assertIn("VERDICT=OPEN", handoff.read_text())
            for slot in p.PANEL:
                self.assertIn(slot+"=OPEN", film.read_text().splitlines())
                self.assertNotIn(slot+"=", handoff.read_text())

    def test_prepare_reuses_exact_cuts_across_modes_and_blocks_redirected_writes(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(p, "read_media", self.simulated_media), \
             redirect_stdout(io.StringIO()):
            root = Path(tmp)
            self.production_fixture(root, "FULL9")
            film = root/"deliver/O1N1/review.md"
            prior = film.read_bytes()
            self.assertEqual(p.prepare("FULL3", root), [])
            self.assertEqual(film.read_bytes(), prior)
            self.assertIn("VERDICT=OPEN", (root/"deliver/HANDOFF.md").read_text())
            external = root/"elsewhere.md"
            external.write_bytes(prior)
            film.unlink()
            film.symlink_to(external)
            self.assertTrue(p.prepare("FULL9", root))
            self.assertEqual(external.read_bytes(), prior)

    def test_edit_during_decode_invalidates_the_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with patch.object(p, "read_media", self.simulated_media):
                self.production_fixture(root, "FULL9")
            def concurrent_edit(path, decode):
                if path.parent.name == p.ALL[-1] and decode:
                    (root/"deliver/packages/P1/title.txt").write_text("Changed while decoding")
                return self.simulated_media(path, decode)
            with patch.object(p, "read_media", concurrent_edit):
                errors = p.audit("FULL9", decode=True, root=root)[0]
                self.assertTrue(any("P1/title.txt" in e and "changed during" in e for e in errors), errors)

    def test_missing_input_never_grants_or_erases_approval(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(p, "read_media", self.simulated_media), \
             redirect_stdout(io.StringIO()):
            root = Path(tmp)
            self.production_fixture(root, "FULL3")
            handoff = root/"deliver/HANDOFF.md"
            before = handoff.read_bytes()
            (root/"deliver/packages/P3/title.txt").unlink()
            self.assertIn("P3/title.txt", p.prepare("FULL3", root)[0])
            self.assertEqual(handoff.read_bytes(), before)
            self.assertTrue(p.audit("FULL3", root=root)[0])

    def test_no_runtime_target_or_spread_warning(self):
        names = ["deliver/"+film+"/film.mp4" for film in p.TRIO]
        seconds = [14*60, 25*60, 38*60]
        with tempfile.TemporaryDirectory() as tmp, patch.object(p, "inventory", return_value=names), \
             patch.object(p, "read_media", side_effect=seconds):
            root = Path(tmp)
            for name in names:
                path=root/name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(name)
            self.assertEqual(p.audit("FULL3", root=root), ([], [], dict(zip(p.TRIO, seconds))))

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
