# 🎬 Stickman Hybrid — Machine-First 2D Documentary & Explainer Studio (`v4.4`)

[![Version](https://img.shields.io/badge/Release-v4.4%20Era--Locked-blue.svg)](#old-version-vs-v44-comparison)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![FFmpeg](https://img.shields.io/badge/FFmpeg-libass%20%2B%20VA--API-green.svg)](https://ffmpeg.org/)
[![Google Flow](https://img.shields.io/badge/Google%20Flow-Chrome%20Bridge-orange.svg)](https://labs.google/flow)
[![Master Loudness](https://img.shields.io/badge/Audio--14.0%20LUFS-De--Rumbled%20VO-purple.svg)](#audio-storytelling--voiceover)
[![License & Assets](https://img.shields.io/badge/Assets-100%25%20CC0%20%2F%20MIT-brightgreen.svg)](#youtube-monetization--copyright-purity-guarantee)

> **A 100% free, local, Machine-First 2D stickman documentary production engine (`9:16` Shorts + `16:9` Long)** featuring upfront Master Storyboard planning, distinct Short (`50–58s`) vs Long (`4m30s–5m30s`) narrative depth rules, `PRONUNCIATION.json` proper-noun phonetic overrides, `LINES.tsv` $\leftrightarrow$ `VO.wav` $\leftrightarrow$ `WORDS.tsv` hash & Whisper parity locks, a `104`-asset alpha-verified bespoke Flow sticker vault, `ANCIENT_ERA_PAT` anachronism/silhouette purity guards, `16:9` `--no-captions` + `1.00s` outro lock, 7 Pre-Render Quality Gates, and a `14/14` offline `python3 studio.py test` anti-regression suite.

---

## 🌟 Overview

**Stickman Hybrid (`v4.4`)** turns an approved documentary script into independent, zero-crop **`9:16` Vertical Shorts (`1080×1920`, `50–58s`, kinetic captions)** and **`16:9` Widescreen Master Documentaries (`1920×1080`, `4m30s–5m30s`, clean `--no-captions` + `1.00s` outro buffer)** with expressive 2D white-headed stickman art (`look: bright`), slow choreographed data graphics, curated bespoke Flow props, tactile Foley sound design, and automated signal QA.

### Machine-First Split (`~88% Local Engine / ~12% LLM`)

Every mechanical, mathematical, DSP, CV, validation, rendering, and QA step executes **100% locally in Python, NumPy, SciPy, Pillow, Kokoro-82M, Faster-Whisper, Tesseract OCR, and FFmpeg**, while the LLM focuses strictly on creative narrative ideation, factual accuracy, and scene prompts:

```mermaid
flowchart LR
    A["💡 LLM Narrative Blueprint<br/>(~12% Creative Direction)"] --> B["📝 Conjunction & Script Compiler<br/>(script_architect.py)"]
    B --> C["📋 Upfront Master Storyboard<br/>(storyboard_planner.py + Gate 0)"]
    C --> D["🎙️ Kokoro-82M (EN/UR) + VO<br/>(kokoro_vo.py / urdu_vo.py)"]
    D --> E["⏱️ Faster-Whisper Word Sync<br/>(align.py -> WORDS.tsv)"]
    C & E --> F["🎬 Director Supervisor & Era Gate<br/>(director_supervisor.py)"]
    F --> G["🎨 Flow Vault Reuse + Cutouts<br/>(asset_registry.py + key.py)"]
    F & E --> H["🔊 SFX & -14 LUFS Mastering<br/>(sfx_smart_designer.py + mix.py)"]
    G & H --> I["🛡️ 6-Gate Pre-Render Shield<br/>(validate_pipeline.py)"]
    I --> J["🎥 Staged Motion Renderer<br/>(render_pro.py)"]
    J --> K["📊 Full-MP4 Signal QA & RL Memory<br/>(studio.py sheets + evaluate_rl.py)"]
```

| Stage | Owner | Modules & Deterministic Capabilities |
| :--- | :--- | :--- |
| **Story, 6-Act Retention & Prompts** | **LLM** + Local Audit | Authored blueprint audited locally by `narrative_intelligence.py` (`BANNED_CLICHE_CLOSINGS`, Short `50–58s` vs Long `4m30s–5m30s` Problem $\to$ Failed Naive Assumption $\to$ Genius Solution depth), `curiosity_engine.py`, `viral_hook_engine.py`, and `viral_seo_intelligence.py`. |
| **Text Normalization & Phonetics** | **100% Local** | `script_architect.py` normalizes telegraphic comma lists, sets twist/punctuation pauses, and emits `PRONUNCIATION.json` for foreign proper nouns (`Derinkuyu` $\to$ `Deh-reen-koo-yoo`) while preserving caption spelling. |
| **Master Storyboard Pre-Flight Lock** | **100% Local** | `storyboard_planner.py` compiles `STORYBOARD.md` & `STORYBOARD.json`, enforcing Gate 0 pre-spend validation (auditing card triggers, hold floors, unique shot budgets) before asset spend. |
| **TTS & Enumerated List Prosody** | **100% Local** | `kokoro_vo.py` (English + `PRONUNCIATION.json` synthesis override) and `urdu_vo.py` (Urdu, Kokoro-82M + EspeakG2P) synthesize multi-item lists with natural `0.28s–0.40s` breathing rhythm, DC removal, and `12ms` fades; levels to `-14 LUFS`. |
| **Forced Word Alignment** | **100% Local** | `align.py` (`Faster-Whisper int8`) locks word timestamps (`WORDS.tsv`) for subtitles, spoken-word card triggers, sticker onsets, and cadence checks. |
| **Asset Search & Flow Keying** | **100% Local** (+ Flow) | `asset_registry.py` + `index_stickers.py` search `104` clean alpha-verified bespoke Flow cutouts (`MODIFIER_ONLY_TOKENS` & `ban_modern` era filtering); `flow_prompt_auditor.py` enforces `ANCIENT_ERA_PAT` + crisp white-headed stickmen; `key.py` + `cutout.py` key magenta backgrounds. |
| **Director Choreography** | **100% Local** | `director_supervisor.py` enforces **Exact Literal Noun Matching** (`w_raw == slug`), card-to-sticker semantic verification, shot-size alternation, and `DIRECTOR_PLAN.json` staging. |
| **VFX & Audio Mastering** | **100% Local** | `vfx_smart_designer.py`, `sfx_smart_designer.py`, and `mix.py` apply `zoom_dissolve` / `slide_push` / `paper_crossfade`, trim silent music intros, duck beds, lock `1.00s` post-VO outro buffer, and master to `-14.0 LUFS`. |
| **Validation, Render & Signal QA** | **100% Local** | `validate_pipeline.py` runs 7 Pre-Render Gates (card voice-sync check, card-sticker mismatch check, OCR leak `conf >= 65.0`, banned SFX block, Fact-Number Parity, Gate 7 semantic integrity); `render_pro.py` & `evaluate_rl.py` verify MP4 signals; `studio.py test` runs `14/14` offline tests. |

---

## 🔄 Old Version vs. `v4.4` Comparison

| Pillar | Previous Release (`v4.0–v4.3`) | `v4.4` Machine-First Documentary Engine |
| :--- | :--- | :--- |
| **Narrative Depth & Length** | Shorts could drift to `80s+`, Long stretched Short beats (`3m02s`) with AI-cliché endings | **Distinct Short (`50–58s`, ~130–150w) vs Long (`4m30s–5m30s`, ~680–850w)** Problem $\to$ Failed Naive Assumption $\to$ Genius Real Solution chains; cliché closings banned in `narrative_intelligence.py` |
| **Foreign Proper-Noun TTS** | Kokoro English G2P mispronounced foreign names (`Derinkuyu` $\to$ *"during Kuyu"*) | **Optional `PRONUNCIATION.json`** generated at Checkpoint 1 and applied during `kokoro_vo.py` synthesis ONLY while keeping original spelling in `LINES.tsv` / `WORDS.tsv` |
| **Editorial Timeline & Cards** | Hardcoded `"THE COLLAPSE TIMELINE"` inside `draw_data_timeline()`; bare `card_stat` frames; cross-domain card/sticker mismatches | **Dynamic timeline title** (zero hardcoded collapse string), geometric scale-tick accents on `card_stat`, `head_box` clearance (`0.0005–0.24`), `+24px` halo padding, and strict **card-to-sticker semantic verification** |
| **Sticker Quality & Vault** | 119–125 cutouts including promo badges (`10 MIN DOC`, `5 MIN DOC`), baked-text charts, and mislabeled props | **20 junk/promo/mislabeled cutouts purged → `104` clean `flow_vault` stickers (`104/104 alpha_ok=True`)**, `BANNED_BRAND_ASSETS` expanded, `MODIFIER_ONLY_TOKENS` guard in `asset_registry.py` |
| **Ancient-Era & Character Purity** | Modern office monitors, hard hats, `O2` blueprints, fairies, faceless colored figures, and black silhouettes leaked into ancient scenes | **`ANCIENT_ERA_PAT` auto-injects anti-modern negatives** (`no modern office`, `no computer monitors`, `no hard hats`, `no modern blueprints with O2 text`) + strict crisp white round-head stickman lock |
| **16:9 Captions & Outro Lock** | 16:9 rendered with Shorts captions when `--captions=yes` was set globally; `0.60s` outro gap occasionally tripped `F_OUTRO_OVERLAPS_VO` | **`16:9` strictly enforces `--no-captions`** unless `--force-captions` is explicitly passed + **`1.00s` post-VO outro buffer** (`max(final_word_end, vo_len) + 1.00`) in `mix.py` & `render_pro.py` |
| **Offline Regression Shield** | 9 tests | **`14/14` offline `python3 studio.py test` anti-regression suite** covering timeline titles, `ANCIENT_ERA_PAT`, `16:9` no-captions + `1.00s` outro, `PRONUNCIATION.json`, and promo-clean `CATALOG.tsv` |

---

## 📦 Verified Asset Vault & 9 Synced Skills

All asset manifests are 100% reconciled (`0` missing files, `0` orphan files) and all **9 skills** are mirror-synced (`0 diff` across `skills/`, `~/.gemini/config/skills/`, and `~/.claude/skills/`):

* **Stickers ([stickman-stickers/CATALOG.tsv](skills/stickman-stickers/CATALOG.tsv)):** **`104`** clean transparent bespoke Flow cutouts (`104/104 alpha_ok=True`, promo/meta badges purged, clean literal metadata).
* **SFX & Music ([vox-doc-sound/CATALOG.tsv](skills/vox-doc-sound/CATALOG.tsv)):** **`1,654`** tracks (`1,582` CC0 Foley/Impacts/Tactile UI SFX + `72` music beds with non-silent `0.00s` onsets).
* **Backgrounds ([backgrounds/CATALOG.tsv](skills/stickman-hybrid/backgrounds/CATALOG.tsv)):** **`8`** editorial parchment, vintage grain, kraft, blueprint, and dark-outro textures.
* **VFX Overlays ([vfx_assets/CATALOG.tsv](skills/stickman-hybrid/vfx_assets/CATALOG.tsv)):** **`12`** CC0/MIT lighting, ink-arrow, ban-stamp, and animated paper-grain / sunlit-dust `.webp` layers.
* **Look Presets (`skills/stickman-hybrid/looks/`):** `bright` (canonical warm parchment), `warm`, `night`, `ink`, `oversimplified`, `cgp_grey`, `casually_explained`, `minute_physics`, `painted`.
* **9 Modular Skills (`skills/`):** `stickman-hybrid`, `stickman-stickers`, `vox-doc-sound`, `data-storytelling`, `emotional-arc-designer`, `headline-psychologist`, `loss-aversion-designer`, `visual-emotion-engineer`, `youtube-seo-optimizer`.

---

## 🚀 Quickstart & CLI Reference (`studio.py`)

### 1. Prerequisites & Setup
```bash
# Ubuntu / Debian FFmpeg (with libass + VA-API support)
sudo apt update && sudo apt install -y ffmpeg tesseract-ocr

# Python dependencies (Python 3.11+)
python3 -m pip install -r requirements.txt

# Verify zero-setup environment & catalogs
python3 studio.py doctor
```

### 2. `studio.py` Control Plane Commands

| Command | Purpose |
| :--- | :--- |
| `python3 studio.py doctor` | Audits Python packages, FFmpeg/VA-API, Kokoro (EN & UR), Whisper, fonts, catalogs, RL policy, and 6-Gate shield. |
| `python3 studio.py storyboard <dir> [--strict]` | Compiles `STORYBOARD.md` & `STORYBOARD.json` and runs Gate 0 pre-flight validation before asset spend. |
| `python3 studio.py create "<Topic>" --look bright` | Runs dual-pipeline project generation (`9:16` Short + `16:9` Master Documentary) in `~/StickmanHybrid/`. |
| `python3 studio.py voice --text "<Text>" --lang ur` | Generates 100% local commercial-safe neural voiceover for English or Urdu via Kokoro-82M on CPU. |
| `python3 studio.py director <project_dir>` | Runs Gate 0 choreography, literal/era sticker filtering, and outputs `DIRECTOR_PLAN.json`. |
| `python3 studio.py gate <project_dir> --format 9:16` | Enforces all 6 Pre-Render Quality Gates (`--format` accepts `9:16` or `16:9`). |
| `python3 studio.py test` | Runs the `14/14` offline anti-regression test suite (`tests/test_engine_regression.py`). |
| `python3 studio.py stickers --search "bronze sword"` | Searches the `104`-asset bespoke Flow sticker vault (or rebuilds `CATALOG.tsv` cleanly). |
| `python3 studio.py hook "<Topic>" --archetype modern_inversion` | Generates a standalone 3-second high-retention A-E-T hook test. |
| `python3 studio.py heading "Chapter 1" --subtitle "14,000 BP"` | Renders an animated chapter title card with Ken Burns drift. |
| `python3 studio.py page "50,000 MILES OF STONE" --pose think` | Generates a signature Ink Explainer plain-paper palate cleanser page. |
| `python3 studio.py sheets <video.mp4> --out qa/` | Extracts `hook_sheet.jpg`, `phone_sheet.jpg`, `beats_sheet.jpg` & signal scan (`blank_frame0`, `flash`, `freeze_2.5s`). |
| `python3 studio.py qc <project_dir>` | Runs post-render multi-rule Quality & RL Memory evaluation (`evaluate_rl.py`). |
| `python3 studio.py trends --niche ancient_engineering` | Researches high-RPM YouTube documentary topics and SEO clusters. |
| `python3 studio.py vfx input.mp4 --effect shake_impact` | Applies standalone signal/camera VFX filters to rendered video. |

---

## 📝 `v4.4` Release Highlights

* **Distinct Short vs. Long Narrative Architecture & Cliché Ban:** Enforced Short (`50–58s`, ~130–150 words) vs Long (`4m30s–5m30s`, ~680–850 words) Problem $\to$ Failed Naive Assumption $\to$ Genius Real Solution chains in `script_architect.py`, `narrative_intelligence.py`, `SKILL.md`, and `AGENT_START_GUIDE.md`, with `BANNED_CLICHE_CLOSINGS` blocking generic AI endings.
* **Foreign Proper-Noun Phonetic Override (`PRONUNCIATION.json`):** `script_architect.py` generates optional `PRONUNCIATION.json` at Checkpoint 1 (e.g., `{"Derinkuyu": "Deh-reen-koo-yoo"}`) and `kokoro_vo.py` applies it during synthesis ONLY while preserving original caption spelling in `LINES.tsv` and `WORDS.tsv`.
* **Timeline Title Fix, 20-Sticker Vault Purge & Card-Sticker Semantic Guard:** Removed hardcoded `"THE COLLAPSE TIMELINE"` from `render_pro.py`, purged 20 junk/promo/baked-text/mislabeled cutouts from `flow_vault/` (leaving `104` clean `alpha_ok=True` cutouts), added `MODIFIER_ONLY_TOKENS` & card-to-sticker semantic verification, expanded `head_box` clearance (`0.0005–0.24`), and added `+24px` halo padding to prevent overlapping stickers.
* **Ancient-Era Purity & White-Headed Stickman Lock (`ANCIENT_ERA_PAT`):** `flow_prompt_auditor.py` locks stickmen to pure crisp white round heads with black ink eyes/eyebrows/mouth and auto-injects anti-modern/anti-silhouette negatives (`no modern office`, `no computer monitors`, `no hard hats`, `no modern blueprints with O2 text`, `no black silhouette heads`, `no faceless mannequins`, `no wings or fairies`).
* **`16:9` Clean Cinema (`--no-captions`) & `1.00s` Outro Lock:** `pipeline_dual.py` and `render_pro.py` strictly disable captions on `16:9` unless `--force-captions` is passed, and `mix.py` + `render_pro.py` enforce a `1.00s` post-VO outro buffer (`max(final_word_end, vo_len) + 1.00`).
* **`14/14` Offline Anti-Regression Suite:** Expanded `tests/test_engine_regression.py` (`9` $\to$ `14` tests), verified via `python3 -B studio.py test` and `0 diff` across all 9 skill mirrors.

---

## 📁 Repository Layout (`48` Active Scripts)

```text
stickman-animation/
├── studio.py                           # Unified CLI studio orchestrator & signal QA
├── auto_bootstrap.py                   # Zero-setup package & model self-provisioner
├── requirements.txt                    # Python dependency spec
├── AGENT_START_GUIDE.md / CLAUDE.md    # Orchestration & quality-gate manuals
└── skills/
    ├── stickman-hybrid/                # Core rendering, Director, VFX/SFX, 6-Gate shield & RL engine
    │   ├── looks/                      # 9 editorial look presets (bright.md canonical)
    │   ├── backgrounds/                # 8 indexed CC0 parchment/canvas textures
    │   ├── vfx_assets/                 # 12 indexed CC0/MIT overlays (.png + animated .webp)
    │   └── scripts/                    # render_pro.py, director_supervisor.py, validate_pipeline.py, ...
    ├── stickman-stickers/              # 104 bespoke Flow cutouts (flow_vault, 100% alpha_ok=True)
    ├── vox-doc-sound/                  # 1,654-track CC0 SFX/music library, Kokoro EN & UR TTS, Whisper & -14 LUFS mix
    └── [6 companion writing/SEO skills]# data-storytelling, emotional-arc-designer, headline-psychologist,
                                        # loss-aversion-designer, visual-emotion-engineer, youtube-seo-optimizer
```

---

## 💰 YouTube Monetization & Copyright Purity Guarantee

* **Original Scene Art:** All primary 2D stickman scenes (`shots/`) and Tier-1 cutouts (`flow_vault/`) are original project-generated artwork.
* **CC0 / MIT Prop & VFX Vault:** External icons, animated `.webp` props, music beds, and SFX are strictly verified **CC0-1.0 / Public Domain / MIT** and logged with source URLs across all `CATALOG.tsv` manifests.
* **Open-Weights Voice & Fonts:** Uses Apache 2.0 `Kokoro-82M` (`Faster-Whisper` MIT) and SIL Open Font License fonts (`PermanentMarker`, `Bangers`, `Caveat`, `SedgwickAve`, `PatrickHand`, `Montserrat`, `LuckiestGuy`, `Kalam`).
