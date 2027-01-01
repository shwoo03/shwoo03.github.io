"""Regression checks for export redaction, image permanence and fail-closed gates."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flag_redaction as flags

VALUE = "0123456789abcdef" * 2


class TextRedactionTests(unittest.TestCase):
    def test_answers_code_and_repeated_values(self):
        text = f"<code>{VALUE}</code>\n```\n{VALUE}\n```\nHTB{{example-secret}}"
        clean = flags.redact_text(text)
        self.assertNotIn(VALUE, clean)
        self.assertEqual(clean.count(flags.MASK), 3)
        self.assertEqual(flags.redact_text(clean), clean)

    def test_metadata_urls_and_format_examples_stay_intact(self):
        text = (f'---\nnotion_id: "{VALUE}"\n---\n'
                f'![image](/assets/img/notion/{VALUE}/image.png)\n'
                f'https://app.notion.com/p/Title-{VALUE}\nflag{{...}}')
        self.assertEqual(flags.redact_text(text), text)

    def test_encoded_answer_is_not_a_bypass(self):
        encoded = "".join(f"&#x{ord(c):x};" for c in VALUE)
        self.assertEqual(flags.redact_text(f"<code>{encoded}</code>"),
                         f"<code>{flags.MASK}</code>")
        self.assertEqual(flags.redact_text("&#48;" + VALUE[1:]), flags.MASK)

    def test_description_is_redacted_even_in_front_matter(self):
        text = f'---\ntitle: test\ndescription: "{VALUE}"\n---\nbody'
        self.assertNotIn(VALUE, flags.redact_text(text))

    def test_ocr_errors_and_split_hex_are_detected(self):
        self.assertTrue(flags.suspicious_line(VALUE.replace("0", "O")))
        self.assertTrue(flags.suspicious_line(VALUE[:16] + " " + VALUE[16:]))
        self.assertFalse(flags.suspicious_line("uid=0(root) gid=1000(robert)"))
        self.assertFalse(flags.suspicious_line("cat /root/flag.txt"))
        self.assertFalse(flags.suspicious_line("session=" + VALUE, ctf=False))
        self.assertTrue(flags.suspicious_line("HTB{example-secret}", ctf=False))


class ImageGateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=flags.ROOT / ".cache")
        self.root = Path(self.temp.name)
        self.root_patch = patch.object(flags, "ROOT", self.root)
        self.root_patch.start()
        (self.root / "tools").mkdir()
        self.manifest_patch = patch.object(flags, "MANIFEST", self.root / "tools/manifest.json")
        self.manifest_patch.start()

    def tearDown(self):
        self.manifest_patch.stop()
        self.root_patch.stop()
        self.temp.cleanup()

    def test_original_restoration_invalidates_gate(self):
        path = self.root / "assets/example.png"
        path.parent.mkdir()
        path.write_bytes(b"approved bytes")
        flags.save_manifest({"assets/example.png": {
            "sha256": flags.digest(path), "detector": flags.VERSION, "ctf": False}})
        self.assertEqual(flags.run(), 0)
        path.write_bytes(b"original image restored")
        self.assertEqual(flags.run(), 1)

    def test_unknown_image_and_unsupported_media_block_publication(self):
        (self.root / "assets").mkdir()
        (self.root / "assets/new.png").write_bytes(b"not reviewed")
        (self.root / "assets/new.pdf").write_bytes(b"not reviewed")
        self.assertEqual(flags.run(), 1)

    def test_remote_image_cannot_bypass_pixel_review(self):
        (self.root / "_posts").mkdir()
        (self.root / "_posts/test.md").write_text('![result](https://example.org/flag.png)')
        self.assertEqual(flags.run(), 1)

    def test_ctf_context_change_invalidates_image_approval(self):
        (self.root / "assets").mkdir()
        path = self.root / "assets/example.png"
        path.write_bytes(b"previously a non-CTF image")
        flags.save_manifest({"assets/example.png": {
            "sha256": flags.digest(path), "detector": flags.VERSION, "ctf": False}})
        (self.root / "_posts").mkdir()
        (self.root / "_posts/test.md").write_text('Hack The Box\n![result](/assets/example.png)')
        self.assertEqual(flags.run(), 1)

    def test_outside_symlink_is_rejected(self):
        link = self.root / "outside"
        link.symlink_to(self.root.parent, target_is_directory=True)
        with self.assertRaises(ValueError):
            flags.project_path(link / "forbidden.png")

    def test_pixels_are_opaque_and_metadata_is_removed(self):
        from PIL import Image
        from PIL.PngImagePlugin import PngInfo
        path = self.root / "example.png"
        source = Image.new("RGBA", (120, 60), (255, 0, 0, 120))
        info = PngInfo()
        info.add_text("Comment", VALUE)
        source.save(path, pnginfo=info)
        box = [[10, 10], [100, 10], [100, 40], [10, 40]]
        with patch.object(flags, "flag_boxes", side_effect=[[box], [], []]):
            record = flags.sanitize_image(path)
        with Image.open(path) as saved:
            self.assertEqual(saved.mode, "RGB")
            self.assertEqual(saved.getpixel((50, 25)), (0, 0, 0))
            self.assertNotIn("Comment", saved.info)
        self.assertNotIn(VALUE.encode(), path.read_bytes())
        self.assertEqual(record["sha256"], flags.digest(path))


if __name__ == "__main__":
    unittest.main()
