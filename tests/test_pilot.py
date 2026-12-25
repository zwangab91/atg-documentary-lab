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

    def test_release_needs_science_and_clarity_for_film_and_packaging(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("deliver/HANDOFF.md", "deliver/O1N1/review.md"):
                f = root/name
                f.parent.mkdir(parents=True, exist_ok=True)
                with patch.object(p, "inventory", return_value=[name]):
                    for gate,other in (("SCIENCE","CLARITY"),("CLARITY","SCIENCE")):
                        for status in ("", "OPEN", "BLOCKED", "PASS\n"+gate+"=BLOCKED"):
                            with self.subTest(name=name, gate=gate, status=status):
                                f.write_text(other+"=PASS\n"+(gate+"="+status if status else ""))
                                self.assertTrue(p.audit("FULL3",root=root)[0])
                    f.write_text("Independent review fixture\nSCIENCE=PASS\nCLARITY=PASS\n")
                    self.assertFalse(p.audit("FULL3",root=root)[0])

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
