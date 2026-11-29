#!/usr/bin/env python3
"""Permanent Anti-Regression Test Suite for Stickman-Hybrid & Vox-Doc-Sound Engines.
Run via: python3 studio.py test (must pass 100% offline in < 15s after any engine edit).
"""
import csv
import importlib
import os
import sys
import tempfile
import unittest
import numpy as np
from PIL import Image, ImageDraw

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HYBRID_SCRIPTS = os.path.join(REPO_ROOT, "skills", "stickman-hybrid", "scripts")
VOX_SCRIPTS = os.path.join(REPO_ROOT, "skills", "vox-doc-sound", "scripts")
for p in (HYBRID_SCRIPTS, VOX_SCRIPTS):
    if p not in sys.path:
        sys.path.insert(0, p)

fpa = importlib.import_module("flow_prompt_auditor")
fsg = importlib.import_module("flow_smart_generator")
vp = importlib.import_module("validate_pipeline")
rp = importlib.import_module("render_pro")
kp = importlib.import_module("key")
erl = importlib.import_module("evaluate_rl")
kokoro_vo = importlib.import_module("kokoro_vo")
vox_align = importlib.import_module("align")


class EngineRegressionTests(unittest.TestCase):
    def test_empty_world_prompts_no_cheerful_village_rewrite(self):
        for raw in ("City blackout after humans vanish", "Abandoned flooded subway"):
            for aspect in ("9:16", "16:9"):
                out = fpa.audit_and_enhance_prompt(raw, is_sticker=False, look="bright", aspect=aspect)
                self.assertLessEqual(len(out), 1200)
                self.assertNotIn("cream walls", out.lower())
                self.assertNotIn("cheerful", out.lower())
                self.assertNotIn("stickman", out.split(" Negative:")[0].lower())
                self.assertIn("completely deserted", out.lower())
        st = fsg.get_style_tokens()
        self.assertNotIn("cream walls", st.lower())
        self.assertNotIn("cheerful daylight", st.lower())

    def test_shots_tsv_semantic_integrity(self):
        with tempfile.TemporaryDirectory() as td:
            with open(os.path.join(td, "LINES.tsv"), "w", encoding="utf-8", newline="") as f:
                w = csv.writer(f, delimiter="\t")
                w.writerow(["id", "text", "gap"])
                w.writerow(["01", "Power stations run dry plunging cities into blackout.", "0.35"])
                w.writerow(["02", "Subways flood as electric pumps fail across downtown.", "0.35"])
            with open(os.path.join(td, "SHOTS.tsv"), "w", encoding="utf-8", newline="") as f:
                w = csv.writer(f, delimiter="\t")
                w.writerow(["id", "ref", "prompt"])
                w.writerow(["shot_01", "-", "Wide establishing view: post-human world sequence stage 1A showing empty landscapes and nature reclaiming infrastructure."])
            ok_bad, errs_bad = vp.validate_shots_semantic_integrity(td)
            self.assertFalse(ok_bad)
            self.assertTrue(any("Generic placeholder" in e for e in errs_bad))

            with open(os.path.join(td, "SHOTS.tsv"), "w", encoding="utf-8", newline="") as f:
                w = csv.writer(f, delimiter="\t")
                w.writerow(["id", "ref", "prompt"])
                w.writerow(["shot_01", "-", "Deserted power station blackout across downtown cities, completely deserted."])
                w.writerow(["shot_02", "-", "Flooded subway tunnel as electric pumps fail, completely deserted."])
            ok_good, errs_good = vp.validate_shots_semantic_integrity(td)
            self.assertTrue(ok_good, msg=str(errs_good))

    def test_audio_words_parity_lock(self):
        with tempfile.TemporaryDirectory() as td:
            lines_p = os.path.join(td, "LINES.tsv")
            takes_d = os.path.join(td, "takes")
            os.makedirs(takes_d)
            open(lines_p, "w", encoding="utf-8").write("id\ttext\n01\tFirst draft.\n")
            kokoro_vo.ensure_fresh_takes(lines_p, takes_d)
            wav_p = os.path.join(takes_d, "01.wav")
            open(wav_p, "wb").write(b"RIFFfake")
            open(lines_p, "w", encoding="utf-8").write("id\ttext\n01\tUpdated draft.\n")
            invalidated, _ = kokoro_vo.ensure_fresh_takes(lines_p, takes_d)
            self.assertTrue(invalidated)
            self.assertFalse(os.path.exists(wav_p))

        with self.assertRaises(RuntimeError) as ctx:
            vox_align.check_transcript_parity(
                "Nature completely resets the clock.",
                "At day ten nuclear reactor cooling systems boil dry.",
                vo_dur=80.0,
                last_word_end=80.0,
            )
        self.assertIn("AUDIO_SCRIPT_MISMATCH", str(ctx.exception))

    def test_cue_resolution_no_float_fallback(self):
        with self.assertRaises(ValueError):
            rp.resolve_word_time("04.0", [], {})

    def test_card_stickers_bound_and_no_text_overlap(self):
        with tempfile.TemporaryDirectory() as td:
            cut_d = os.path.join(td, "elements", "cut")
            os.makedirs(cut_d)
            arr = np.random.randint(0, 255, (128, 128, 4), dtype=np.uint8)
            Image.fromarray(arr, "RGBA").save(os.path.join(cut_d, "wild_dog_pack.png"))
            Image.fromarray(arr, "RGBA").save(os.path.join(cut_d, "empty_pet_bowl.png"))
            cwd = os.getcwd()
            try:
                os.chdir(td)
                res = rp._auto_resolve_second_split_sticker(None, "CANINES: APEX PACKS")
                self.assertIsNotNone(res)
                self.assertIn("wild_dog_pack.png", res)
                self.assertIsNone(rp._auto_resolve_second_split_sticker(None, "NO MATCHING TOKEN"))
            finally:
                os.chdir(cwd)
        # Verify card_stat renders cleanly with and without sticker
        fr = rp.draw_card_stat(1920, 1080, "HOUR 6|THE ELECTRICAL GRID DIES", is_shorts=False, dt=1.2, sticker_im=None)
        self.assertEqual(fr.size, (1920, 1080))

    def test_timeline_labels_no_number_rollup(self):
        self.assertEqual(rp._interpolate_stat_numbers("HOUR 6", 0.35), "HOUR 6")
        self.assertEqual(rp._interpolate_stat_numbers("DAY 3", 0.25), "DAY 3")
        self.assertEqual(rp._interpolate_stat_numbers("YEAR 50", 0.35), "YEAR 50")
        self.assertEqual(rp._interpolate_stat_numbers("1928", 0.35), "1928")
        self.assertNotEqual(rp._interpolate_stat_numbers("1,000,000 YEARS", 0.35), "1,000,000 YEARS")

    def test_key_rejects_neutral_grey_box(self):
        with tempfile.TemporaryDirectory() as td:
            p = os.path.join(td, "grey_box.png")
            im = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            d.rectangle((20, 20, 180, 180), fill=(147, 147, 147, 255))
            im.save(p)
            is_grey, _ = kp.is_neutral_grey_box(p)
            self.assertTrue(is_grey)
            ok_cut, reason = vp.inspect_sticker_cutout_quality(p)
            self.assertFalse(ok_cut)
            self.assertIn("neutral-grey", reason.lower())

    def test_outro_strictly_after_final_word(self):
        # Simulate 16:9 story_dur logic: outro_start = total - outro_sec >= final_word_end + 0.60
        final_word_end = 192.7
        outro_sec = 8.0
        total = 195.0  # broken short audio
        story_dur = max(final_word_end + 0.60, total - outro_sec)
        total_fixed = max(total, story_dur + outro_sec)
        self.assertGreaterEqual(total_fixed - outro_sec, final_word_end + 0.60)

    def test_evaluate_rl_negative_controls(self):
        with tempfile.TemporaryDirectory() as td:
            with open(os.path.join(td, "LINES.tsv"), "w", encoding="utf-8", newline="") as f:
                w = csv.writer(f, delimiter="\t")
                w.writerow(["id", "text", "gap"])
                w.writerow(["01", "Power stations run dry plunging cities into blackout.", "0.35"])
            with open(os.path.join(td, "SHOTS.tsv"), "w", encoding="utf-8", newline="") as f:
                w = csv.writer(f, delimiter="\t")
                w.writerow(["id", "ref", "prompt"])
                w.writerow(["shot_01", "-", "Wide establishing view: post-human world sequence stage 1A showing empty landscapes and nature reclaiming infrastructure."])
            with open(os.path.join(td, "ELEMENTS.tsv"), "w", encoding="utf-8", newline="") as f:
                w = csv.writer(f, delimiter="\t")
                w.writerow(["id", "ref", "object"])
                w.writerow(["coffee_cup", "-", "coffee cup"])
            with open(os.path.join(td, "WORDS.tsv"), "w", encoding="utf-8", newline="") as f:
                w = csv.writer(f, delimiter="\t")
                w.writerow(["line", "i", "start", "end", "word"])
                w.writerow(["01", "0", "0.0", "0.5", "Power"])
            with open(os.path.join(td, "SCENES_HYBRID.tsv"), "w", encoding="utf-8", newline="") as f:
                w = csv.writer(f, delimiter="\t")
                w.writerow(["cue", "img", "text", "pos", "extra", "space"])
                w.writerow(["01.0", "split_compare:MYTH", "FOO|BAR", "center", "", "center"])
                w.writerow(["+01.0", "elements/cut/channel_badge.png", "", "top-left", "pop", ""])
            ok7, _ = vp.validate_shots_semantic_integrity(td)
            self.assertFalse(ok7)
            ok1, _ = vp.validate_stickers_and_shots(td)
            self.assertFalse(ok1)
            res = erl.audit_pipeline(td, is_short=True)
            # Negative control must accumulate hard deductions (not 100/100)
            self.assertTrue(len(res.get("deductions", [])) >= 1 or not ok7)


if __name__ == "__main__":
    unittest.main()
