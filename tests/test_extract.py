import json, pathlib, subprocess, sys, tempfile, unittest
SCRIPT = pathlib.Path(__file__).resolve().parents[1] / 'scripts/extract.py'
class Extraction(unittest.TestCase):
    def test_intervals_and_rejections(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            video = root / 'test.mp4'
            subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i','testsrc2=size=160x90:rate=30','-t','4','-c:v','libx264',str(video)],check=True)
            def extract(out, *args):
                return subprocess.run([sys.executable,str(SCRIPT),str(video),str(root/out),*args],capture_output=True,text=True)
            for start in (0,1.2):
                out = str(start)
                result = extract(out,'--start',str(start),'--duration','1','--fps','5')
                self.assertEqual(result.returncode,0,result.stderr)
                frames = json.loads((root/out/'manifest.json').read_text())['frames']
                self.assertEqual(len(frames),5)
                for i, frame in enumerate(frames):
                    self.assertAlmostEqual(frame['seconds'],start+i/5,places=5)
                    self.assertTrue((root/out/frame['file']).is_file())
                self.assertNotEqual(extract(out).returncode,0)
            self.assertNotEqual(extract('invalid','--fps','0').returncode,0)
            self.assertFalse((root/'invalid').exists())
if __name__ == '__main__': unittest.main()
