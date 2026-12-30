# Proof Map Graph Interactive — Entropy/Huffman & Fourier/FFT (Python 3 + Tkinter)

A native Python 3 **Tkinter** desktop application (zero HTML, zero browser required) mapping all **theorems, lemmas, corollaries, and proofs** across **53 IEEE technical papers** in two switchable domains from [roblar658/competitionTasks](https://github.com/roblar658/competitionTasks):

- **Fourier & FFT (`36` IEEE Papers)** — `18` Fourier + `18` FFT + `10` shared Harmonic-Analysis & FFT Proof Pillars (`121` nodes, `200` directed edges, `4` guided tours, `477` guided proof steps)
- **Entropy & Huffman (`17` IEEE Papers)** — `7` Entropy + `10` Huffman + `10` shared Information-Theory Proof Pillars (`60` nodes, `91` directed edges, `4` guided tours, `254` guided proof steps)
- **Combined Totals**: **53 IEEE papers · 181 interactive nodes · 291 directed edges · 8 guided tours · 731 guided proof steps · 6,697 STIX TeX formulas**

![Fourier & FFT Dependency Map in Dark Theme with STIX TeX Parseval Math and Cozy Proof Chat](screenshots/07_fourier_fft_dependency_dark.png)

## Screenshots — Fourier & FFT Domain (36 IEEE Papers)

### NTT Modular Proofs & Live Talking Companion (`FM02 · T1`)
Step-by-step formal proofs rendered in publication-grade **STIX TeX**, paired with plain-English explanations and the bottom-corner **Cozy Proof Chat** featuring real-time 28 FPS PCM waveform lip-sync.

![FFT NTT Proof Steps with Claire Talking in Cozy Proof Chat](screenshots/08_fourier_fft_proof_steps_ntt.png)

### All 36 Fourier & FFT Paper Zones (Light Paper Theme)
Browse every Fourier and FFT IEEE paper grouped into clean swimlane cards, with the corner chat collapsed to a compact talking portrait.

![Fourier and FFT Paper Zones in Light Paper Theme](screenshots/09_fourier_fft_paper_zones_light.png)

### Bluestein Chirp Z-Transform Proof Focus (Ultra AAA 21:1 Theme)
Isolate any theorem's upstream proof pillars and downstream dependents (`Proves`, `Depends on`, `Contrasts`, `Generalizes`) in pure **21:1 Black/White/Gold** contrast.

![Bluestein Chirp Identity Proof Focus in Ultra AAA 21:1 Theme with Owen Talking](screenshots/10_fourier_fft_proof_focus_bluestein.png)

---

## Screenshots — Entropy & Huffman Domain (17 IEEE Papers)

### Dependency Map, STIX TeX Math & Warcraft 3–Style Proof Chat (`M17 · T1`)
![Dependency Map in Dark High-Contrast Theme with STIX TeX Math and Warcraft 3–Style Cozy Proof Chat](screenshots/01_dependency_map_dark.png)

### Step-by-Step Proof Walkthrough & Interactive Everyday Dialogues
![Proof Steps with STIX TeX and Claire Talking in Corner Chat](screenshots/02_proof_steps_claire_chat.png)

![Interactive Everyday Dialogue and Follow-Up Q&A](screenshots/03_interactive_dialogue_hannah.png)

### Light Paper Zones, Ultra AAA 21:1 Ego Tree & Colorblind-Safe Okabe–Ito Guided Tours
![Paper Zones Layout in Light Paper Contrast Theme](screenshots/04_paper_zones_light.png)

![Proof Focus Ego Tree in Ultra AAA 21:1 Theme with Owen Talking](screenshots/05_proof_focus_aaa_21_1.png)

![Colorblind-Safe Okabe-Ito Theme with Active Guided Tour](screenshots/06_colorblind_guided_tour.png)

---

## Features
- **Instant Multi-Domain Switching (`D` key or top Domain bar)**:
  - **Fourier & FFT (36 papers)**: Parseval AC/DC exact integer energy, Nyquist–Shannon modular aliasing, Hermitian conjugate symmetry, Goertzel IIR, Hann windowing, STFT spectrograms, bandpass projection, Wiener–Khinchin pitch detection, Makhoul–Bluestein DCT-II & DST-II, Bluestein Chirp-z arbitrary-length DFT, 2D circular registration, spectral deconvolution, 8×8 AAN DCT collapse, power cepstrum, sub-sample delay, Cooley–Tukey bit-reversal & butterfly scheduling, radix-2/radix-4 NTT mod `998244353`, FWHT XOR convolution, wildcard string matching, circular DNA alignment, ranked Zeta/Möbius disjoint subset convolution, Base-100 BigInt NTT multiplication, Newton–Raphson power series inversion, fast polynomial Euclidean division, and online CDQ self-convolution.
  - **Entropy & Huffman (17 papers)**: Kraft–McMillan, Shannon source coding lower bound, Gibbs' inequality, conditioning & Markov entropy rate, PPM-C, Context Tree Weighting, canonical Huffman (RFC 1951), zero-lookahead transducers, package-merge length-limited Huffman, Garsia–Wachs alphabetic trees, and adaptive FGK/Vitter coding.
- **Publication-grade STIX TeX Math**: All **6,697** unique LaTeX formulas rendered in crisp anti-aliased STIX typography matched to all 4 contrast themes.
- **Cozy Bottom-Corner Proof Chat Companion (Warcraft 3–Style Talking Portrait + Voice)**:
  - Animated illustrated character portraits (**Claire Bennett**, **Samir Patel**, **Hannah Brooks**, **Owen Morales**) driven by real-time 28 FPS PCM waveform lip-sync, natural eye blinking, and gentle head-bob.
  - Click **▶ Full Proof Chat**, step through **🪜 Step 1…K**, **🤔 Why?**, **☕ Analogy**, **🔗 Links**, or type your own free-text question for spoken back-and-forth conversations about the current proof.
- **Interactive Friendly Everyday Dialogues**:
  - **Explanation tab**: Playable American English everyday dialogue (`724` lines) + **3 clickable follow-up questions** per node (`543` interactive Q&As total).
  - **Proof Steps tab**: Big-picture proof roadmap, STIX-typeset formal steps (`731` steps total), thorough plain-English breakdowns, interactive **`💬 Everyday Chat`**, **`🤔 Why Needed?`**, **`🎙 Talk in Corner Chat`**, **`🧭 Step-by-Step Focus`**, and a **`✓ Understood`** progress bar.

## Accessibility & Contrast
- **4 WCAG 2.1 verified high-contrast themes**: Dark (min `6.96:1`), Light Paper (min `5.02:1`), Ultra AAA 21:1 Black/White/Gold (min `9.60:1`), and Colorblind-Safe Okabe–Ito (min `5.19:1`).
- **Shape + color + badge**: distinct geometric node silhouettes drawn on the Tkinter canvas (`THM`, `LEM`, `COR`, `PRF`) and distinct edge dash patterns.
- **Text scaling** (`90%–125%`), clickable **Minimap**, collapsible **Legend**, and full keyboard navigation (`/`, `Space`, `D`, `F`, `L`, `T`, `←/→`, `Esc`, `?`).

## Voice Synthesis
Supports three American English voice tiers with persistent local caching in `audio_cache/` and native `pygame.mixer` playback (plus Windows MCI / offline SAPI fallback):
1. **Studio Expressive Voices** (`studio_tts`) — 24 kHz studio voices (`Sulafat`, `Puck`, `Zephyr`, `Charon`) with per-turn delivery cues and cohesive multi-speaker WAV dialogue mode. Configure a key via **🎙 Voice Studio** inside the app or in `.env`.
2. **Cloud Neural Voices** (`cloud_tts`) — uses local cloud credentials if Text-to-Speech is enabled.
3. **Standard US Voices** (`standard_tts`) — works out-of-the-box with zero API key.

## Quick Start
```bash
pip install -r requirements.txt
python app.py                      # Launches GUI (remembers last domain)
python app.py --domain fourier_fft # Open directly on Fourier & FFT (36 papers)
python app.py --domain entropy_huffman
```

### Pre-generate Explanation Audio Cache (Optional)
```bash
python pregenerate_audio.py --domain all          # Flagship nodes across both domains
python pregenerate_audio.py --domain fourier_fft  # Flagship Fourier & FFT nodes
python pregenerate_audio.py --domain all --all    # All 181 nodes
```
