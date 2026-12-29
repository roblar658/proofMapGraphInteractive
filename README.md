# Entropy & Huffman — Interactive Theorem, Lemma & Proof Map (Python 3 + Tkinter)

A native Python 3 **Tkinter** desktop application (zero HTML, zero browser required) mapping all **theorems, lemmas, corollaries, and proofs** across the **17 IEEE technical papers** in the Entropy (7 papers) and Huffman (10 papers) series from [roblar658/competitionTasks](https://github.com/roblar658/competitionTasks).

![Dependency Map in Dark High-Contrast Theme with STIX TeX Math and Warcraft 3–Style Cozy Proof Chat](screenshots/01_dependency_map_dark.png)

## Screenshots

### Step-by-Step Proof Walkthrough & Animated Talking Companion
Publication-grade **STIX TeX** math typesetting for every theorem and proof step, paired with plain-English breakdowns and the bottom-corner **Cozy Proof Chat** featuring real-time 28 FPS PCM waveform lip-sync.

![Proof Steps with STIX TeX and Claire Talking in Corner Chat](screenshots/02_proof_steps_claire_chat.png)

### Interactive Everyday Dialogues & Follow-Up Q&A
Warm, relatable everyday characters (**Claire Bennett**, **Samir Patel**, **Hannah Brooks**, **Owen Morales**) explaining ideas in plain non-math English with clickable follow-up questions and natural American English voices.

![Interactive Everyday Dialogue and Follow-Up Q&A](screenshots/03_interactive_dialogue_hannah.png)

### All 17 IEEE Paper Zones (Light Paper Theme)
Switch seamlessly to **Paper Zones** to see every theorem, lemma, and corollary grouped inside its IEEE paper card, and minimize the corner chat to a compact talking portrait.

![Paper Zones Layout in Light Paper Contrast Theme](screenshots/04_paper_zones_light.png)

### Proof Focus Ego Tree (Ultra AAA 21:1 Theme)
Isolate any result's exact upstream proof pillars and downstream consequences with labeled dependency arrows (`Proves`, `Depends on`, `Contrasts`, `Generalizes`) in pure **21:1 Black/White/Gold** contrast.

![Proof Focus Ego Tree in Ultra AAA 21:1 Theme with Owen Talking](screenshots/05_proof_focus_aaa_21_1.png)

### Colorblind-Safe Okabe–Ito Palette & Guided Learning Tours
Every node kind is encoded redundantly by color, distinct geometric silhouette, and text badge (`THM`, `LEM`, `COR`, `PRF`), paired with 4 step-by-step guided tours across the map.

![Colorblind-Safe Okabe-Ito Theme with Active Guided Tour](screenshots/06_colorblind_guided_tour.png)

---

## Features
- **60 interactive nodes**: 40 Theorems (`THM`), 4 Lemmas (`LEM`), 6 Corollaries (`COR`), and 10 shared Proof Pillars (`PRF`).
- **91 typed directed edges**: *Proves*, *Depends on*, *Yields Corollary*, *Generalizes*, and *Contrasts*.
- **Publication-grade STIX TeX Math**: All **1,418** unique LaTeX formulas (stacked fractions, summations, ceilings/floors, subscripts/superscripts) rendered directly in crisp anti-aliased STIX typography matched to all 4 contrast themes.
- **3 map layouts**:
  1. **Dependency Map** — layered left-to-right flow separating Entropy and Huffman bands
  2. **Paper Zones** — grouped inside all 17 IEEE paper cards
  3. **Proof Focus** — centered ego proof tree around the selected result
- **4 guided learning tours** (*Kraft → Shannon → Huffman*, *Silent IEEE 754 Hazards*, *RFC 1951 Decoders*, *Context & Universal Adaptive Coding*).
- **Cozy Bottom-Corner Proof Chat Companion (Warcraft 3–Style Talking Portrait + Voice)**:
  - Illustrated animated character portrait (**Claire Bennett**, **Samir Patel**, **Hannah Brooks**, **Owen Morales**) sitting in the bottom-right corner with real-time 28 FPS PCM waveform lip-sync, blinking eyes, and gentle head-bob.
  - Click **▶ Full Proof Chat**, step through **🪜 Step 1…K**, **🤔 Why?**, **☕ Analogy**, **🔗 Links**, or type your own question into the chat box for spoken back-and-forth conversations about the current proof.
- **Interactive Friendly Everyday Dialogues**:
  - **Explanation tab**: Playable American English everyday dialogue + **3 clickable interactive follow-up questions** per node (`180` Q&As total) that live-expand the conversation.
  - **Proof Steps tab**: Big-picture proof roadmap, STIX-typeset formal steps (`254` steps total), thorough plain-English breakdown per step, interactive **`💬 Everyday Chat`**, **`🤔 Why Needed?`**, **`🎙 Talk in Corner Chat`**, **`🧭 Step-by-Step Focus`**, and a **`✓ Understood`** progress bar.

## Accessibility & Contrast
- **4 WCAG 2.1 verified high-contrast themes**:
  - **Dark** (min audited ratio `6.96:1`)
  - **Light Paper** (min audited ratio `5.02:1`)
  - **Ultra AAA 21:1** Black/White/Gold (min audited ratio `9.60:1`)
  - **Colorblind-Safe Okabe–Ito** (min audited ratio `5.19:1`)
- **Shape + color + badge**: distinct geometric node silhouettes drawn on the Tkinter canvas (`THM`, `LEM`, `COR`, `PRF`) and distinct edge dash patterns.
- **Text scaling** (`90%–125%`), clickable **Minimap**, collapsible **Legend**, and full keyboard navigation (`/`, `Space`, `F`, `L`, `T`, `←/→`, `Esc`, `?`).

## Voice Synthesis
Supports three American English voice tiers with persistent local caching in `audio_cache/` and native `pygame.mixer` playback (plus Windows MCI / offline SAPI fallback):
1. **Studio Expressive Voices** (`studio_tts`) — 24 kHz studio voices (`Sulafat`, `Puck`, `Zephyr`, `Charon`) with per-turn delivery cues and cohesive multi-speaker WAV dialogue mode. Configure a key via **🎙 Voice Studio** inside the app or in `.env`.
2. **Cloud Neural Voices** (`cloud_tts`) — uses local cloud credentials if Text-to-Speech is enabled.
3. **Standard US Voices** (`standard_tts`) — works out-of-the-box with zero API key.

## Quick Start
```bash
pip install -r requirements.txt
python app.py
```

### Pre-generate Explanation Audio Cache (Optional)
```bash
python pregenerate_audio.py        # 14 flagship nodes
python pregenerate_audio.py --all  # All 60 nodes
```
