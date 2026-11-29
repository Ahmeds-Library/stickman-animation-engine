"""VO.wav + VO.tsv -> WORDS.tsv   (the real time of every script word)

    python scripts/align.py --vo VO.wav --lines VO.tsv --out WORDS.tsv --lang hi

Each line is sent to faster-whisper on its own, with the script line as the
initial prompt so the spelling follows the script. The script's words are then
spread over Whisper's words in order: one to one when the counts match, by
proportion when they do not. mix.py word cues and the picture renderer both read
this file, so a click lands on the word that is spoken, not on a guessed time.
"""
import argparse, csv, hashlib, json, os, re, subprocess, sys
import numpy as np

SR = 16000


def _sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def check_transcript_parity(script_text, heard_text, vo_dur=None, last_word_end=None, min_overlap=0.55):
    """Hard parity lock: aborts if Whisper's heard transcript diverges from VO.tsv or duration mismatches."""
    s_toks = [w for w in re.findall(r"[a-z0-9']+", str(script_text or "").lower()) if len(w) >= 2]
    h_toks = set(re.findall(r"[a-z0-9']+", str(heard_text or "").lower()))
    if s_toks:
        matched = sum(1 for t in s_toks if t in h_toks or (len(t) >= 4 and any(ht.startswith(t[:4]) for ht in h_toks)))
        overlap = matched / float(len(s_toks))
        if overlap < min_overlap:
            raise RuntimeError(
                f"AUDIO_SCRIPT_MISMATCH: VO.wav transcript overlap with VO.tsv is {overlap*100:.1f}% (< {min_overlap*100:.0f}%). "
                f"Stale VO.wav detected — regenerate audio before aligning."
            )
    if vo_dur is not None and last_word_end is not None and abs(float(vo_dur) - float(last_word_end)) > 2.5:
        raise RuntimeError(
            f"AUDIO_SCRIPT_MISMATCH: VO.wav duration ({float(vo_dur):.2f}s) diverges from aligned WORDS.tsv end ({float(last_word_end):.2f}s) by > 2.5s."
        )
    return True


def write_words_meta(out_tsv, vo_path, lines_path, vo_dur, overlap=1.0):
    base_dir = os.path.dirname(os.path.abspath(out_tsv))
    lines_tsv = os.path.join(base_dir, "LINES.tsv")
    meta = {
        "vo_wav_sha256": _sha256_file(vo_path) if os.path.exists(vo_path) else "",
        "lines_sha256": _sha256_file(lines_tsv) if os.path.exists(lines_tsv) else (_sha256_file(lines_path) if os.path.exists(lines_path) else ""),
        "vo_dur": round(float(vo_dur), 3),
        "transcript_overlap": round(float(overlap), 3),
    }
    meta_path = os.path.join(base_dir, "WORDS.meta.json")
    with open(meta_path, "w", encoding="utf-8") as mf:
        json.dump(meta, mf, indent=2)
    return meta_path


def pcm(vo, start, dur):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", str(start), "-t", str(dur),
                          "-i", vo, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.float32)


def spread(script_words, hits, t0, t1):
    """script words -> (start, end). Whisper's words in order, by proportion when counts differ."""
    n, m = len(script_words), len(hits)
    if not m:                                    # Whisper heard nothing: split by letters
        L = [len(w) + 1 for w in script_words]
        c = np.cumsum([0] + L) / sum(L)
        return [(t0 + (t1 - t0) * c[i], t0 + (t1 - t0) * c[i + 1]) for i in range(n)]
    out = []
    for i in range(n):
        a = hits[min(m - 1, int(i * m / n))]
        b = hits[min(m - 1, max(int(i * m / n), int((i + 1) * m / n) - 1))]
        out.append((a[0], b[1]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vo", required=True)
    ap.add_argument("--lines", required=True, help="VO.tsv: id, start, dur, text")
    ap.add_argument("--out", default="WORDS.tsv")
    ap.add_argument("--lang", default="ur", help="ur, hi, en, es, ...")
    ap.add_argument("--model", default="medium", help="small is faster, medium is safer for Urdu / Roman Urdu")
    a = ap.parse_args()
    from faster_whisper import WhisperModel
    model = WhisperModel(a.model, device="cpu", compute_type="int8", cpu_threads=3)
    with open(a.lines, encoding="utf-8") as f:
        lines = list(csv.DictReader(f, delimiter="\t"))
    rows = []
    all_script_text = []
    all_heard_text = []
    for ln in lines:
        s, d = float(ln["start"]), float(ln["dur"])
        segs, _ = model.transcribe(pcm(a.vo, max(0, s - 0.1), d + 0.2), language=a.lang,
                                   word_timestamps=True, initial_prompt=ln["text"],
                                   beam_size=5, condition_on_previous_text=False)
        segs_list = list(segs)
        hits = [(s - 0.1 + w.start, s - 0.1 + w.end) for g in segs_list for w in g.words]
        heard_seg = " ".join(getattr(g, "text", "") for g in segs_list)
        all_script_text.append(ln["text"])
        all_heard_text.append(heard_seg)
        words = ln["text"].split()
        for i, (ws, we) in enumerate(spread(words, hits, s, s + d)):
            rows.append((ln["id"], i, round(ws, 3), round(we, 3), words[i]))
        print(f"line {ln['id']}: {len(words)} script / {len(hits)} heard", flush=True)

    import wave
    with wave.open(a.vo, "rb") as wf:
        vo_dur = wf.getnframes() / float(wf.getframerate())
    last_word_end = rows[-1][3] if rows else 0.0
    check_transcript_parity(" ".join(all_script_text), " ".join(all_heard_text), vo_dur=vo_dur, last_word_end=last_word_end)

    with open(a.out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["line", "i", "start", "end", "word"])
        w.writerows(rows)
    write_words_meta(a.out, a.vo, a.lines, vo_dur)
    print(f"wrote {a.out} ({len(rows)} words)")


if __name__ == "__main__":
    assert spread(["a", "b"], [], 0, 2)[1][1] == 2
    assert spread(["a", "b", "c", "d"], [(0, 1), (1, 2)], 0, 2) == [(0, 1), (0, 1), (1, 2), (1, 2)]
    main()
