"""Metadata for all 36 Fourier (18) and FFT (18) IEEE technical papers."""

from __future__ import annotations

FOURIER_FFT_PAPERS: dict[str, dict] = {'FE01': {'id': 'FE01',
          'series': 'Fourier',
          'difficulty': 'Easy',
          'title': 'Exact Integer Parseval AC Energy and DC Decomposition for Real-Time Power-Grid Signals',
          'pdf_rel': 'solution/Fourier/FE01_IEEE.pdf',
          'scale_constraint': '1 <= N <= 32,768 (2^15), -32,768 <= x_n <= 32,767 (-2^15 <= x_n <= 2^15 - 1); 1,000 ms, '
                              '128 MB',
          'py_peak_ms': 43.16,
          'rs_peak_ms': 14.94,
          'speedup': '2.89x',
          'definitions': ['Definition 1 (Unnormalized DFT, DC Sum, and Total Energy): For $x = (x_0, \\dots, x_{N-1}) '
                          '\\in \\mathbb{Z}^N$, the unnormalized $N$-point DFT $X = \\mathcal{F}_N(x) \\in '
                          '\\mathbb{C}^N$ is $X[k] = \\sum_{n=0}^{N-1} x_n W_N^{kn}$ for $k \\in \\{0, \\dots, N-1\\}$ '
                          'with $W_N = e^{-i 2\\pi / N}$; its DC bin is $S = X[0] = \\sum_{n=0}^{N-1} x_n$ and total '
                          'time-domain energy is $E = \\sum_{n=0}^{N-1} x_n^2$.',
                          'Definition 2 (Scaled Parseval AC Energy): Given $S$ and $E$, the scaled Parseval AC '
                          'spectral energy is the exact integer $A = NE - S^2 = N \\sum_{n=0}^{N-1} x_n^2 - '
                          '\\left(\\sum_{n=0}^{N-1} x_n\\right)^2$.'],
          'applications': ['Hydroelectric and Smart-Grid Power Quality: Substation meters under IEEE Std 1459 monitor '
                           '$A/(NE) = 1 - S^2/(NE)$ to detect transformer DC saturation, rectifier ripple, or inverter '
                           'DC injection in microseconds prior to full FFT harmonic metering.',
                           'Embedded ADC Front-End Diagnostics: On 16-bit data-acquisition boards, computing exact '
                           'integer $(S, E, A)$ on raw DMA buffers yields AC-coupled RMS power ($\\sqrt{A}/N$) and DC '
                           'rail drift without FPU instructions.',
                           'Rotating-Machinery Vibration Screening and Biomedical Baseline-Wander Separation: Turbine '
                           'accelerometers trigger full spectral envelope capture when $A$ crosses fault thresholds, '
                           'while wearable ECG/EEG monitors separate slow electrode offset ($S^2$) from physiological '
                           'oscillations ($A$).']},
 'FE05': {'id': 'FE05',
          'series': 'Fourier',
          'difficulty': 'Easy',
          'title': 'Nyquist–Shannon Frequency Folding and Exact Modular Aliasing in Uniformly Sampled Signals',
          'pdf_rel': 'solution/Fourier/FE05_IEEE.pdf',
          'scale_constraint': '2 <= f_s <= 10^9 (even), 1 <= Q <= 20,000, 0 <= f_i <= 10^12; 1,000 ms, 128 MB',
          'py_peak_ms': 44.64,
          'rs_peak_ms': 16.51,
          'speedup': '2.70x',
          'definitions': ['Definition 1 (Uniformly Sampled Real Sinusoid): Sampling $x_f(t) = \\cos(2\\pi f t)$ at '
                          'instants $t_n = n / f_s$ ($n \\in \\mathbb{Z}$) yields $x_f[n] = \\cos(2\\pi f n / f_s)$; '
                          'frequencies $f, g \\geq 0$ are alias-equivalent modulo $f_s$ if $x_f[n] = x_g[n]$ for all '
                          '$n \\in \\mathbb{Z}$.',
                          'Definition 2 (Modular Folding Map): For even $f_s \\geq 2$ with $f_N = f_s / 2$ and $r = f '
                          '\\ \\mathrm{mod}\\ f_s \\in \\{0, \\dots, f_s - 1\\}$, the aliasing map $\\mathcal{A}_{f_s} '
                          ': \\mathbb{Z}_{\\geq 0} \\to \\{0, \\dots, f_N\\}$ is $\\mathcal{A}_{f_s}(f) = \\min(r, f_s '
                          '- r)$.'],
          'applications': ['Audio ADCs and Oversampling Converters: Mastering converters at 44.1/48 kHz apply the '
                           'modular aliasing law to size analog anti-aliasing roll-off and sigma-delta oversampling so '
                           'ultrasonic harmonics fold below the quantization floor.',
                           'RF Bandpass Subsampling and SDR: Direct-IF receivers intentionally sample carriers in '
                           'higher Nyquist zones ($m \\geq 1$) for mixer-free downconversion, using Nyquist-zone '
                           'folding to select $f_s$ and undo odd-zone spectral inversion digitally.',
                           'Pulse-Doppler Radar Unfolding and Optical Moiré Prevention: Staggered-PRF radar solvers '
                           'invert modular folding congruences to recover true Doppler velocities beyond '
                           '$\\mathrm{PRF}/2$, while 2D pixel grids exhibit moiré aliasing governed by separable '
                           'triangle folding.']},
 'FE11': {'id': 'FE11',
          'series': 'Fourier',
          'difficulty': 'Easy',
          'title': 'Hermitian Conjugate Symmetry and Exact Spectrum Reconstruction for Real-Valued DFTs',
          'pdf_rel': 'solution/Fourier/FE11_IEEE.pdf',
          'scale_constraint': '2 <= N <= 32,768 (test cases N <= 8,192), H = floor(N/2) + 1 bins, |re_k|, |im_k| <= '
                              '10^9; 1,000 ms, 128 MB',
          'py_peak_ms': 36.68,
          'rs_peak_ms': 15.24,
          'speedup': '2.41x',
          'definitions': ['Definition 1 (Hermitian-Symmetric Spectral Subspace $\\mathcal{H}_N$): A vector $X \\in '
                          '\\mathbb{C}^N$ belongs to $\\mathcal{H}_N \\subset \\mathbb{C}^N$ iff $X[(N - k) \\ '
                          '\\mathrm{mod}\\ N] = \\overline{X[k]}$ for all $k \\in \\mathbb{Z}_N = \\{0, \\dots, '
                          'N-1\\}$, where $\\overline{a + ib} = a - ib$.',
                          'Definition 2 (Half-to-Full Unpacking Operator $\\mathcal{U}_N$): Given $H = \\lfloor N/2 '
                          '\\rfloor + 1$ integer pairs $\\{(\\mathrm{re}_k, \\mathrm{im}_k)\\}_{k=0}^{H-1}$ with '
                          '$\\mathrm{im}_0 = 0$ (and $\\mathrm{im}_{N/2} = 0$ when $N$ is even), $\\mathcal{U}_N$ '
                          'preserves $k \\in \\{0, \\dots, H-1\\}$ and sets $X[m] = (\\mathrm{re}_{N-m}, '
                          '-\\mathrm{im}_{N-m})$ for $m = H, \\dots, N - 1$.'],
          'applications': ['Spaceborne Spectral Telemetry: Satellites compute onboard rfft spectra and downlink '
                           'strictly $\\lfloor N/2 \\rfloor + 1$ bins, halving RF link power while ground receivers '
                           'apply $\\mathcal{U}_N$ for cross-spectral analysis.',
                           'Real-to-Complex FFT Libraries: FFTW, Intel MKL, and cuFFT store native r2c/c2r arrays of '
                           'length $H$, halving RAM bandwidth and arithmetic in PDE solvers and audio convolution.',
                           'DMT/ADSL, Optical IM/DD OFDM, and Half-Fourier MRI: Transmitters enforce Hermitian '
                           'symmetry via $\\mathcal{U}_N$ prior to IFFT so baseband drive signals remain strictly '
                           'real, while MRI and radio interferometry halve scan times using 2D/3D Hermitian k-space '
                           'symmetry.']},
 'FE14': {'id': 'FE14',
          'series': 'Fourier',
          'difficulty': 'Easy',
          'title': 'Dominant Non-DC Carrier Localization via Half-Size Real Pease FFT and Bluestein Chirp-z Transform',
          'pdf_rel': 'solution/Fourier/FE14_IEEE.pdf',
          'scale_constraint': '4 <= N <= 1,024, |x_n| <= 10^6, P[k*] > 2 * max_{k != k*} P[k] over 1 <= k <= '
                              'floor(N/2); 1,500 ms, 128 MB',
          'py_peak_ms': 44.99,
          'rs_peak_ms': 14.69,
          'speedup': '3.06x',
          'definitions': ['Definition 1 (Non-DC Periodogram and Dominant Frequency Bin): For $X[k] = \\sum_{n=0}^{N-1} '
                          'x_n W_N^{kn}$ ($W_N = e^{-i 2\\pi / N}$) and $H = \\lfloor N/2 \\rfloor$, define $P[k] = '
                          '|X[k]|^2 = \\mathrm{Re}(X[k])^2 + \\mathrm{Im}(X[k])^2$ and dominant non-DC bin $k^* = '
                          '\\mathrm{arg\\,max}_{1 \\leq k \\leq H} P[k]$ subject to $P[k^*] > 2 \\max_{k \\neq k^*} '
                          'P[k]$ over $k \\in \\{1, \\dots, H\\}$.',
                          'Definition 2 (Mean-Centered Hybrid $O(N \\log N)$ Pipeline): Center $\\tilde{x}_n = x_n - '
                          '\\bar{x}$ with $\\bar{x} = \\frac{1}{N} \\sum_{n=0}^{N-1} x_n$; if $N = 2^m$, pack $z_j = '
                          '\\tilde{x}_{2j} + i\\tilde{x}_{2j+1}$ ($0 \\leq j < M = N/2$), run an $M$-point radix-2 '
                          'Pease FFT $Z = \\mathcal{F}_M(z)$ and unpack $2X[k]$; otherwise compute length-$M = '
                          '2^{\\lceil \\log_2(2N-1) \\rceil}$ Bluestein Chirp-z convolution via $c = '
                          '\\mathcal{F}_M(\\mathcal{F}_M(a) \\odot \\mathcal{F}_M(b))$ and maximize $|c[k]|^2$ over $1 '
                          '\\leq k \\leq H$.'],
          'applications': ['Maritime Distress Carrier Acquisition: COSPAS-SARSAT satellite receivers apply '
                           'mean-centered periodogram maximization to isolate weak 406 MHz emergency beacon carriers '
                           'buried in noise and receiver DC drift.',
                           'Radio Astronomy and Pulsar Detection: Observatories run real-packed FFT peak searches over '
                           'de-dispersed time series to extract periodic pulsar harmonics and spectral lines.',
                           'Arbitrary-Length Synchronous Frames and SIMD/FPGA Pipelines: Grid synchrophasors and '
                           "rotating-shaft tachometers use Bluestein's transform to retain $O(N \\log N)$ speed on "
                           "non-power-of-two cycle-aligned windows without zero-padding leakage, while Pease's "
                           'constant-geometry schedule unifies inter-stage strides for SIMD lanes and systolic '
                           'arrays.']},
 'FE18': {'id': 'FE18',
          'series': 'Fourier',
          'difficulty': 'Easy',
          'title': 'Single-Bin Spectral Power Evaluation via Period-Folded Goertzel Second-Order IIR Filtering',
          'pdf_rel': 'solution/Fourier/FE18_IEEE.pdf',
          'scale_constraint': '4 <= N <= 4,096, 0 <= k <= floor(N/2), |x_n| <= 1,000, |X[k]|^2 >= 0.15 away from '
                              'half-integers; 1,000 ms, 128 MB',
          'py_peak_ms': 36.63,
          'rs_peak_ms': 15.53,
          'speedup': '2.36x',
          'definitions': ['Definition 1 (Single-Bin DFT Power and Reduced Period): For $X[k] = \\sum_{n=0}^{N-1} x_n '
                          "e^{-i 2\\pi k n / N}$, let $g = \\mathrm{gcd}(N, k)$, $m = N/g$, $k' = k/g$ (with $m = 1, "
                          "k' = 0$ if $k = 0$), output $\\mathrm{round}(|X[k]|^2) \\in \\mathbb{Z}_{\\geq 0}$, and "
                          'define the period-folded integer sequence $y_j = \\sum_{q=0}^{g-1} x_{qm + j}$ for $j = 0, '
                          '\\dots, m - 1$.',
                          'Definition 2 (Goertzel Second-Order IIR Filter): Given $(y_0, \\dots, y_{m-1})$, $\\omega = '
                          "2\\pi k' / m$, and $c = 2\\cos(\\omega)$, initialize $s[-1] = s[-2] = 0$, iterate $s[n] = "
                          'y_n + c s[n-1] - s[n-2]$ for $n = 0, \\dots, m - 1$, and compute squared magnitude $P = '
                          's_1^2 + s_2^2 - c s_1 s_2$ from $s_1 = s[m-1]$ and $s_2 = s[m-2]$.'],
          'applications': ['DTMF Telephony Decoders: Touch-tone receivers run 8 parallel Goertzel resonators (697-1633 '
                           'Hz) on low-cost DSPs using only 16 state registers and half the multiplications of complex '
                           'DFTs.',
                           'Grid-Tie Inverter Islanding Relays: Power controllers track 50/60 Hz fundamentals and odd '
                           'harmonics (3rd, 5th, 7th) via folded Goertzel bins to trip breakers within one mains '
                           'cycle.',
                           'SSVEP Brain-Computer Interfaces and Automotive Knock Sensing: EEG headsets monitor 4-8 '
                           'visual flicker bins per electrode in real time, while engine control units track a single '
                           'resonant knock frequency (5-15 kHz) inside microsecond interrupt routines.']},
 'XE17': {'id': 'XE17',
          'series': 'Fourier',
          'difficulty': 'Easy',
          'title': 'Exact Rational Spectral Centroid Computation via Arbitrary-Precision and 128-Bit Euclidean '
                   'Reduction',
          'pdf_rel': 'solution/Fourier/XE17_IEEE.pdf',
          'scale_constraint': '1 <= N <= 32,768 (2^15), 0 <= P_k <= 10^9, sum_{k=0}^{N-1} P_k > 0; 1,000 ms, 128 MB',
          'py_peak_ms': 40.76,
          'rs_peak_ms': 14.86,
          'speedup': '2.74x',
          'definitions': ['Definition 1 (Discrete Spectral Centroid): Define zeroth and first spectral moments $D = '
                          '\\sum_{k=0}^{N-1} P_k \\in \\mathbb{Z}_{>0}$ and $U = \\sum_{k=0}^{N-1} k P_k \\in '
                          '\\mathbb{Z}_{\\geq 0}$; the exact spectral centroid is $C(P) = U / D \\in '
                          '\\mathbb{Q}_{\\geq 0}$ (physical center frequency $f_c = (f_s / N) C(P)$ at sampling rate '
                          '$f_s$).',
                          'Definition 2 (Canonical Coprime Normal Form): With $g = \\mathrm{gcd}(U, D) \\geq 1$, the '
                          'canonical reduced representation of $C(P)$ is the coprime pair $(p, q) = (U/g, D/g)$ with '
                          '$\\mathrm{gcd}(p, q) = 1$ and $q \\geq 1$, printed as `p/q` (automatically yielding `0/1` '
                          'whenever $U = 0$).'],
          'applications': ['Music Information Retrieval (MIR): Genre and instrument classifiers pair frame-wise '
                           'spectral centroids with MFCCs to separate bright percussive or brass textures from '
                           'low-frequency passages.',
                           'Psychoacoustic Timbre Control and Speech Segmentation: Synthesizers modulate filter '
                           'cutoffs using scale-invariant centroids for loudness-independent brightness, while '
                           'voice-activity detectors separate voiced vowels ($< 1$ kHz) from unvoiced fricatives '
                           '($3$-$5$ kHz).',
                           'Industrial Acoustic Condition Monitoring and Deterministic DSP Conformance: Early bearing '
                           'spalling raises $C(P)$ well before broadband RMS alarms trigger, and canonical reduced '
                           'fractions enable bit-exact hardware-in-the-loop spectral regression suites.']},
 'FM03': {'id': 'FM03',
          'series': 'Fourier',
          'difficulty': 'Medium',
          'title': 'Hann Windowing, Dirichlet Kernel Cancellation, and Peak-to-Sidelobe Ratio via Half-Size Real FFTs',
          'pdf_rel': 'solution/Fourier/FM03_IEEE.pdf',
          'scale_constraint': '16 <= N <= 8,192 (N = 2^k, 4 <= k <= 13), |x_n| <= 10,000; 2,000 ms, 256 MB',
          'py_peak_ms': 48.29,
          'rs_peak_ms': 16.02,
          'speedup': '3.01x',
          'definitions': ['Definition 1 (Periodic Hann Window and Windowed DFT): For $N = 2^k$, $M = N/2$, and $W_N = '
                          'e^{-i 2\\pi / N}$, the $N$-point periodic Hann window is $w[n] = \\frac{1}{2}(1 - '
                          '\\cos(2\\pi n / N))$ and the windowed DFT is $Y[k] = \\sum_{n=0}^{N-1} x_n w[n] W_N^{kn}$.',
                          'Definition 2 (Dominant Bin and Scaled PSLR): Over the non-DC half-spectrum $\\mathcal{K} = '
                          '\\{1, \\dots, M\\}$, the unique peak bin is $k^* = \\mathrm{arg\\,max}_{k \\in '
                          '\\mathcal{K}} |Y[k]|$, the strongest sidelobe outside the main lobe is $S_{\\max} = '
                          '\\max\\{|Y[k]| : k \\in \\mathcal{K}, |k - k^*| > 2\\}$, and the scaled integer PSLR is $R '
                          '= \\mathrm{round}(100 \\cdot |Y[k^*]| / S_{\\max})$.'],
          'applications': ['Maritime and Airborne Pulse-Doppler Radar: Slow-time CPI processors apply Hann and Nuttall '
                           'tapers to suppress coastal clutter sidelobes and preserve small-target PSLR.',
                           'Spectrum Analyzers and Audio Instrumentation: Dynamic analyzers evaluate harmonic '
                           'distortion and spurious-free dynamic range via three-point spectral convolution without '
                           'trigonometric window tables.',
                           'Synthetic Aperture Radar (SAR) and Rotating-Machinery Diagnostics: Range-Doppler '
                           'processors monitor impulse-response PSLR and ISLR to validate image focusing, while '
                           'bearing monitors prevent off-bin shaft harmonics from masking weak fault impact '
                           'sidebands.']},
 'FM09': {'id': 'FM09',
          'series': 'Fourier',
          'difficulty': 'Medium',
          'title': 'Short-Time Fourier Transform Spectrogram Peak Tracking via Vectorized Half-Size Real FFTs',
          'pdf_rel': 'solution/Fourier/FM09_IEEE.pdf',
          'scale_constraint': '16 <= N <= 8,192, |x_n| <= 10,000, W = 2^p in [8, 256] (W <= N), hop H in [4, W], F = '
                              'floor((N - W)/H) + 1, 1.8x peak margin; 2,000 ms, 256 MB',
          'py_peak_ms': 51.45,
          'rs_peak_ms': 16.29,
          'speedup': '3.16x',
          'definitions': ['Definition 1 (Discrete Hann-Windowed STFT): For frame $f \\in \\{0, \\dots, F - 1\\}$ ($F = '
                          '\\lfloor (N - W)/H \\rfloor + 1$) and bin $k \\in \\{0, \\dots, W - 1\\}$, with $w[n] = '
                          '\\frac{1}{2}(1 - \\cos(2\\pi n / W))$ and $W_W = e^{-i 2\\pi / W}$, define $Y_f[k] = '
                          '\\sum_{n=0}^{W-1} x[fH + n] w[n] W_W^{kn}$ and spectrogram power $P_f[k] = |Y_f[k]|^2$.',
                          'Definition 2 (Dominant Spectral Ridge): Over the non-DC Nyquist range $\\mathcal{K}_W = '
                          '\\{1, \\dots, M\\}$ ($M = W/2$), the dominant frequency trajectory $(k_0^*, \\dots, '
                          'k_{F-1}^*)$ satisfies $k_f^* = \\mathrm{arg\\,max}_{k \\in \\mathcal{K}_W} P_f[k]$ with '
                          'guaranteed margin $P_f[k_f^*] > 1.8 \\max_{k \\in \\mathcal{K}_W \\setminus \\{k_f^*\\}} '
                          'P_f[k]$.'],
          'applications': ['Bioacoustic Monitoring: Field recorders track birdsong spectrogram ridges to classify '
                           'vocalizations and migration timing automatically.',
                           'Speech Recognition and Enhancement: Acoustic front ends compute 20-32 ms Hann STFT frames '
                           'at 10 ms hops for Mel features, formant tracking, and Wiener masking.',
                           'Biomedical EEG/ECG Spectrograms and Audio Fingerprinting: Clinical monitors isolate '
                           'transient sleep spindles and epileptic chirps over sliding windows, while music '
                           'identification engines hash local STFT ridge peaks across frames for noise-tolerant '
                           'retrieval.']},
 'FM12': {'id': 'FM12',
          'series': 'Fourier',
          'difficulty': 'Medium',
          'title': 'Ideal Spectral Bandpass Projection via Half-Size Real FFT/IRFFT and Exact Integer Recovery',
          'pdf_rel': 'solution/Fourier/FM12_IEEE.pdf',
          'scale_constraint': '8 <= N <= 8,192 (N = 2^k, 3 <= k <= 13), |x_n| <= 10,000, 1 <= k_lo <= k_hi <= N/2, '
                              '10^-4 integrality guarantee; 2,000 ms, 256 MB',
          'py_peak_ms': 51.98,
          'rs_peak_ms': 15.61,
          'speedup': '3.33x',
          'definitions': ['Definition 1 (Folded Frequency and Ideal Bandpass Mask): For $N = 2^k$, $M = N/2$, $k \\in '
                          '\\{0, \\dots, N - 1\\}$, and $1 \\leq k_{\\mathrm{lo}} \\leq k_{\\mathrm{hi}} \\leq M$, '
                          'define folded frequency $f(k) = \\min(k, N - k)$ and binary mask $m_k = '
                          '\\mathbf{1}_{[k_{\\mathrm{lo}}, k_{\\mathrm{hi}}]}(f(k))$.',
                          'Definition 2 (Ideal Spectral Bandpass Operator): With unitary DFT matrix $(F_N)_{kn} = '
                          'N^{-1/2} W_N^{kn}$ ($F_N^* F_N = I_N$, $X = \\sqrt{N} F_N x$) and $D_m = '
                          '\\mathrm{diag}(m_0, \\dots, m_{N-1})$, the ideal bandpass operator $P = F_N^* D_m F_N$ maps '
                          '$x$ to $y = Px$ via $\\tilde{X}[k] = m_k X[k]$ and $y[n] = \\frac{1}{N} \\sum_{k=0}^{N-1} '
                          '\\tilde{X}[k] W_N^{-kn}$, with integer output $\\hat{y}_n = '
                          '\\mathrm{round}(\\mathrm{Re}(y[n]))$.'],
          'applications': ['Broadband Seismology: Observatories apply zero-phase bandpass masks (0.5-10 Hz) to isolate '
                           'earthquake P/S arrivals without timing shift while rejecting ocean swell and 50/60 Hz hum.',
                           'EEG/ECG Band Isolation: Clinical analyzers separate $\\delta, \\theta, \\alpha, \\beta, '
                           '\\gamma$ neural bands via Hermitian masks while removing DC drift and mains interference.',
                           'Linear-Phase Audio Equalizers and Software-Defined Radio Channelizers: Mastering '
                           'processors execute overlap-save FFT filtering without transient phase smearing, while '
                           'wideband SDR receivers isolate subchannels via Parseval-norm-bounded projections.']},
 'FM16': {'id': 'FM16',
          'series': 'Fourier',
          'difficulty': 'Medium',
          'title': 'Pitch Detection via Zero-Padded Wiener–Khinchin Autocorrelation and Kronecker Substitution',
          'pdf_rel': 'solution/Fourier/FM16_IEEE.pdf',
          'scale_constraint': '$N = 2^k$ ($32 \\leq N \\leq 16{,}384$, $5 \\leq k \\leq 14$), $x \\in \\mathbb{Z}^N$ '
                              '($|x_n| \\leq 1{,}000$), $2 \\leq P_{\\min} \\leq P_{\\max} < N/2$; unique maximizer '
                              '$P^* \\in [P_{\\min}, P_{\\max}]$; 2,000 ms, 256 MB',
          'py_peak_ms': 91.67,
          'rs_peak_ms': 15.92,
          'speedup': '5.76x',
          'definitions': ['Definition 1 (Linear Autocorrelation and Pitch Lag): For lag $d \\in \\{0, \\ldots, N - '
                          '1\\}$, the exact linear (non-circular) autocorrelation $R[d] \\in \\mathbb{Z}$ and optimal '
                          'pitch period $P^* = \\mathrm{arg\\,max}_{P_{\\min} \\leq d \\leq P_{\\max}} R[d]$ are '
                          'defined by $R[d] = \\sum_{n=0}^{N-1-d} x_n x_{n+d}$.',
                          'Definition 2 (Zero-Padded Power Spectral Density): Define $z \\in \\mathbb{R}^{2N}$ by $z_n '
                          '= x_n$ ($0 \\leq n < N$) and $z_n = 0$ ($N \\leq n < 2N$), with $2N$-point DFT $Z[k] = '
                          '\\sum_{n=0}^{2N-1} z_n W_{2N}^{kn}$ ($W_{2N} = e^{-i 2\\pi / (2N)}$) and power spectrum '
                          '$S[k] = |Z[k]|^2$.'],
          'applications': ['VoIP and Speech Codecs (CELP, AMR, Opus): Adaptive long-term predictors estimate voiced '
                           'pitch lags via linear autocorrelation before algebraic excitation coding.',
                           'Musical Tuners and Pitch Tracking: Real-time guitar tuners and YIN estimators compute '
                           'squared-difference functions via zero-padded FFT autocorrelation.',
                           'Radar, Spread-Spectrum Sync, and Astrophysics: Matched-filter receivers and '
                           'pulsar/exoplanet light-curve pipelines run Wiener–Khinchin FFT correlation across '
                           'thousands of lags.']},
 'FM20': {'id': 'FM20',
          'series': 'Fourier',
          'difficulty': 'Medium',
          'title': 'Orthonormal 1D DCT-II via Makhoul–Bluestein FFT and Asymptotic Karhunen–Loève Optimality',
          'pdf_rel': 'solution/Fourier/FM20_IEEE.pdf',
          'scale_constraint': 'Arbitrary integer $4 \\leq N \\leq 512$, $x \\in \\mathbb{Z}^N$ ($|x_n| \\leq '
                              '10{,}000$), $1 \\leq K \\leq N$ with strict top-$K$ magnitude separation; 2,000 ms, 256 '
                              'MB',
          'py_peak_ms': 48.98,
          'rs_peak_ms': 16.92,
          'speedup': '2.90x',
          'definitions': ['Definition 1 (Orthonormal 1D DCT-II Matrix): The orthonormal DCT-II matrix $C \\in '
                          '\\mathbb{R}^{N \\times N}$ has entries $C_{k,n} = \\alpha_k \\cos\\left(\\frac{\\pi(2n + '
                          '1)k}{2N}\\right)$ ($0 \\leq k, n < N$), where $\\alpha_0 = \\sqrt{1/N}$ and $\\alpha_k = '
                          '\\sqrt{2/N}$ ($1 \\leq k < N$), giving $X = C x$.',
                          'Definition 2 (Top-$K$ Energy-Compaction Selector): Under strict magnitude separation, the '
                          'ordered top-$K$ index list $I_K = \\{k_0, \\ldots, k_{K-1}\\}$ uniquely satisfies $|X[k_0]| '
                          '> |X[k_1]| > \\cdots > |X[k_{K-1}]| > \\max_{k \\notin I_K} |X[k]|$.'],
          'applications': ['JPEG Still-Image and Video Coding (H.264/AVC, HEVC, AV1, VVC): Separable 2D DCT-II blocks '
                           '($4 \\times 4$ to $64 \\times 64$) compact smooth image and residual energy prior to '
                           'quantization and entropy coding.',
                           'Perceptual Audio (MP3, AAC, Opus/CELT) and MFCC Speech Front Ends: Lapped MDCT filterbanks '
                           'inherit DCT-II cosine kernels, while automatic speech recognizers decorrelate log-Mel '
                           'energies via 1D DCT-II.',
                           'Fast Neumann Poisson Solvers: Elliptic PDEs with zero-flux boundaries invert the discrete '
                           'Neumann Laplacian $L_N$ in $O(N^d \\log N)$ flops via separable DCT-II.']},
 'XM17': {'id': 'XM17',
          'series': 'Fourier',
          'difficulty': 'Medium',
          'title': 'Orthonormal 1D DST-II via Makhoul–Bluestein Reduction and Dirichlet Eigenstructure',
          'pdf_rel': 'solution/Fourier/XM17_IEEE.pdf',
          'scale_constraint': 'Arbitrary integer $4 \\leq N \\leq 512$, $x \\in \\mathbb{Z}^N$ ($|x_n| \\leq '
                              '10{,}000$), $1 \\leq K \\leq N$ with strict top-$K$ magnitude separation; 2,000 ms, 256 '
                              'MB',
          'py_peak_ms': 30.42,
          'rs_peak_ms': 15.41,
          'speedup': '1.97x',
          'definitions': ['Definition 1 (Orthonormal 1D DST-II Matrix): The orthonormal DST-II matrix $S \\in '
                          '\\mathbb{R}^{N \\times N}$ has entries $S_{k,n} = \\beta_k \\sin\\left(\\frac{\\pi(2n + '
                          '1)(k + 1)}{2N}\\right)$ ($0 \\leq k, n < N$), with $\\beta_k = \\sqrt{2/N}$ ($0 \\leq k < N '
                          '- 1$) and $\\beta_{N-1} = \\sqrt{1/N}$, yielding $S[k] = (Sx)_k$.',
                          'Definition 2 (Top-$K$ DST-II Spectral Ranking): Under strict magnitude separation, the '
                          'ordered top-$K$ set $I_K = \\{k_0, \\ldots, k_{K-1}\\}$ uniquely satisfies $|S[k_0]| > '
                          '|S[k_1]| > \\cdots > |S[k_{K-1}]| > \\max_{k \\notin I_K} |S[k]|$.'],
          'applications': ['HEVC/H.265, AV1, and VVC Intra Coding: Adaptive transform sets pair DCT-II with DST '
                           'kernels for intra-predicted residuals anchored near zero at block edges.',
                           'Cell-Centered Poisson/Helmholtz PDE Solvers: Finite-volume fluid and electrostatics '
                           'solvers with homogeneous Dirichlet walls invert $L_{\\mathrm{D}}$ in $O(N^d \\log N)$ '
                           'flops via separable DST-II/DST-III.',
                           'Pinned Markov Estimation, Inpainting, and Audio Filterbanks: Boundary-conditioned Markov '
                           'covariances and odd-symmetric lapped audio filterbanks utilize DST eigenbases.']},
 'FH01': {'id': 'FH01',
          'series': 'Fourier',
          'difficulty': 'Hard',
          'title': "Arbitrary-Length Discrete Fourier Transforms via Bluestein's Chirp Z-Transform and Half-Spectrum "
                   'Convolution',
          'pdf_rel': 'solution/Fourier/FH01_IEEE.pdf',
          'scale_constraint': 'Arbitrary integer $5 \\leq N \\leq 16{,}383$ (including primes e.g. $9{,}973$ and '
                              'Mersenne $16{,}383$), $x \\in \\mathbb{Z}^N$ ($|x_n| \\leq 10{,}000$), $H = \\lfloor '
                              'N/2 \\rfloor$; $|X[k^*]| > 2 \\max_{k \\in [1, H] \\setminus \\{k^*\\}} |X[k]|$ at '
                              'least $0.15$ from half-integers; 2,500 ms limit',
          'py_peak_ms': 131.04,
          'rs_peak_ms': 18.64,
          'speedup': '7.03x',
          'definitions': ['Definition 1 (Arbitrary-Length DFT and Dominant Bin): For $x \\in \\mathbb{Z}^N$, the '
                          '$N$-point DFT is $X[k] = \\sum_{n=0}^{N-1} x_n e^{-i 2\\pi k n / N}$ ($k = 0, \\ldots, N - '
                          '1$). Problem FH01 outputs $k^* = \\mathrm{arg\\,max}_{1 \\leq k \\leq H} |X[k]|$ ($H = '
                          '\\lfloor N/2 \\rfloor$) and $\\mathrm{round}(|X[k^*]|)$.',
                          'Definition 2 (Bluestein Chirp Sequences): Set $w_m = e^{+i\\pi m^2 / N}$ ($m \\in '
                          '\\mathbb{Z}$). For any power of two $M \\geq N + H$, define $a, b \\in \\mathbb{C}^M$ by '
                          '$a[n] = x_n \\overline{w_n}$ ($0 \\leq n < N$), $a[n] = 0$ ($n \\geq N$), and $b[j] = w_j$ '
                          '($0 \\leq j \\leq H$), $b[j] = w_{M-j}$ ($M - N + 1 \\leq j < M$), $b[j] = 0$ ($H < j < M - '
                          'N + 1$).'],
          'applications': ['5G NR and LTE Wireless Systems: SC-FDMA uplink precoding and non-dyadic OFDM '
                           'resource-block grids require DFT sizes divisible by 2, 3, 5 or prime pilot counts handled '
                           "uniformly by Bluestein's kernel.",
                           'Radar and Sonar Zoom-FFT: Generalizing $e^{-i 2\\pi k n / N}$ to $A^{-n} W^{kn}$ along '
                           'spiral $z$-plane arcs magnifies narrow Doppler bands without massive zero-padding.',
                           'Radio Astronomy, Audio, and Biomedical Telemetry: De-dispersing prime-bin pulsar profiles '
                           '(e.g., $N = 9{,}973$) and exact hardware-locked 44.1 kHz audio or ECG windows avoids '
                           'spectral leakage and truncation distortion.']},
 'FH02': {'id': 'FH02',
          'series': 'Fourier',
          'difficulty': 'Hard',
          'title': 'Two-Dimensional Circular Image Registration via Separable FFT and Complex-Packed Cross-Correlation',
          'pdf_rel': 'solution/Fourier/FH02_IEEE.pdf',
          'scale_constraint': '$R = 2^p$, $C = 2^q$ ($4 \\leq R, C \\leq 128$), $A, B \\in \\mathbb{Z}^{R \\times C}$ '
                              '($|A[r, c]|, |B[r, c]| \\leq 1{,}000$); unique circular shift maximizer $(\\Delta r^*, '
                              '\\Delta c^*)$; 2,500 ms limit',
          'py_peak_ms': 66.64,
          'rs_peak_ms': 16.64,
          'speedup': '4.01x',
          'definitions': ['Definition 1 (2D Circular Cross-Correlation): For $A, B \\in \\mathbb{Z}^{R \\times C}$, '
                          'the 2D circular cross-correlation is $C(\\Delta r, \\Delta c) = \\sum_{r=0}^{R-1} '
                          '\\sum_{c=0}^{C-1} A[r, c] B[(r + \\Delta r)\\;\\mathrm{mod}\\; R, (c + \\Delta '
                          'c)\\;\\mathrm{mod}\\; C]$. Problem FH02 outputs the unique maximizer $(\\Delta r^*, \\Delta '
                          'c^*)$ and exact integer $C(\\Delta r^*, \\Delta c^*)$.',
                          'Definition 2 (Separable 2D DFT and Complex Packing): Let $(F_N)_{u,r} = e^{-i 2\\pi u r / '
                          'N}$. The 2D DFT of $X \\in \\mathbb{C}^{R \\times C}$ is $\\hat{X} = F_R X F_C^\\top$, '
                          'i.e., $\\hat{X}[u, v] = \\sum_{r=0}^{R-1} \\sum_{c=0}^{C-1} X[r, c] e^{-i 2\\pi(ur/R + '
                          'vc/C)}$. Packing $Z = A + iB$ produces a single spectrum $\\hat{Z} = \\hat{A} + '
                          'i\\hat{B}$.'],
          'applications': ['Satellite Remote Sensing: Multi-temporal optical and SAR tiles suffer orbital shifts '
                           'globally registered via 2D FFT correlation and phase correlation before change detection '
                           'and mosaicking.',
                           'Cryo-Electron Microscopy and Astronomical Lucky Imaging: Frame-to-frame 2D FFT alignment '
                           'removes beam-induced specimen drift and atmospheric tip-tilt jitter prior to coherent '
                           'averaging.',
                           'Particle Image Velocimetry (PIV): Fluid-dynamics PIV extracts velocity fields from 2D FFT '
                           'cross-correlation peaks across tracer-particle interrogation windows.']},
 'FH07': {'id': 'FH07',
          'series': 'Fourier',
          'difficulty': 'Hard',
          'title': 'Exact Spectral Circular Deconvolution via Circulant Diagonalization and Packed Real FFTs',
          'pdf_rel': 'solution/Fourier/FH07_IEEE.pdf',
          'scale_constraint': '$N = 2^k$ ($8 \\leq N \\leq 8{,}192$), $y = C_h x \\in \\mathbb{Z}^N$ and $h \\in '
                              '\\mathbb{Z}^N$ ($|x_n| \\leq 1{,}000$, $|y_n| \\leq 4 \\times 10^8$), with spectral '
                              'invertibility guarantee $|H[k]| > 0.5$ for all $k$; 2,500 ms limit',
          'py_peak_ms': 48.0,
          'rs_peak_ms': 15.88,
          'speedup': '3.02x',
          'definitions': ['Definition 1 (Circulant Convolution Operator): Given $h \\in \\mathbb{Z}^N$, the circulant '
                          'matrix $C_h \\in \\mathbb{Z}^{N \\times N}$ has entries $(C_h)_{n,m} = h[(n - '
                          'm)\\;\\mathrm{mod}\\; N]$, so $y = C_h x$ satisfies $y[n] = \\sum_{m=0}^{N-1} x[m] h[(n - '
                          'm)\\;\\mathrm{mod}\\; N]$ ($0 \\leq n < N$). Problem FH07 reconstructs $x \\in '
                          '\\mathbb{Z}^N$ given $|H[k]| > 0.5$ for all $k$, where $H = \\mathcal{F}_N\\{h\\}$.',
                          'Definition 2 (Dual-Real Forward and Half-Size Inverse Packing): With $M = N/2$ and '
                          '$\\omega_N = e^{-i 2\\pi / N}$, pack $z[n] = y[n] + i h[n]$ with $Z = '
                          '\\mathcal{F}_N\\{z\\}$; set $X[0] = \\mathrm{Re}\\, Z[0] / \\mathrm{Im}\\, Z[0]$, $X[M] = '
                          '\\mathrm{Re}\\, Z[M] / \\mathrm{Im}\\, Z[M]$, and $X[k] = i \\frac{Z[k] + '
                          '\\overline{Z[N-k]}}{Z[k] - \\overline{Z[N-k]}}$ ($1 \\leq k < M$). Form $W[k] = (X[k] + '
                          '\\overline{X[M-k]}) + i\\omega_N^{-k}(X[k] - \\overline{X[M-k]})$ ($0 \\leq k < M$) and '
                          '$p[n] = \\frac{1}{N} \\sum_{k=0}^{M-1} W[k] \\omega_M^{-nk}$.'],
          'applications': ['Astronomical and Microscopy Deblurring: Optical telescopes and confocal microscopes '
                           'restore point-spread-blurred scenes via $O(N \\log N)$ spectral inverse and Wiener '
                           'deconvolution.',
                           'OFDM Channel Equalization: Cyclic prefixes turn multipath wireless channels into circular '
                           'convolutions, enabling single-tap frequency-domain division $X[k] = Y[k] / H[k]$.',
                           'Exploration Seismology and Acoustic Dereverberation: Spectral spiking deconvolution '
                           'sharpens stratigraphic reflectors, while regularized inverse filtering compensates room '
                           'impulse responses.']},
 'FH11': {'id': 'FH11',
          'series': 'Fourier',
          'difficulty': 'Hard',
          'title': 'Blockwise 8 × 8 2D DCT-II Energy via AAN Factorization and Gram-Matrix Collapse',
          'pdf_rel': 'solution/Fourier/FH11_IEEE.pdf',
          'scale_constraint': '$8 \\leq R, C \\leq 128$ with $8 \\mid R, C$, $B \\in \\mathbb{Z}^{R \\times C}$ '
                              '($|B[r, c]| \\leq 1{,}000$, no $-128$ shift), partitioned into $K = RC/64$ disjoint $8 '
                              '\\times 8$ blocks; 2,500 ms limit',
          'py_peak_ms': 46.18,
          'rs_peak_ms': 15.2,
          'speedup': '3.04x',
          'definitions': ['Definition 1 (Orthonormal 2D DCT-II and Zigzag Energies): Define $C \\in \\mathbb{R}^{8 '
                          '\\times 8}$ by $C_{u,r} = \\alpha(u)\\cos\\left(\\frac{\\pi(2r + 1)u}{16}\\right)$ ($0 '
                          '\\leq u, r \\leq 7$) with $\\alpha(0) = 1/\\sqrt{8}$ and $\\alpha(u) = 1/2$ ($u \\geq 1$). '
                          'Each block transforms as $D^{(b)} = C B^{(b)} C^\\top$, and under JPEG zigzag bijection '
                          '$\\zeta(z) = (u_z, v_z)$ ($z = 0, \\ldots, 63$, $\\zeta(0) = (0, 0)$), $E[z] = '
                          '\\sum_{b=1}^K (D^{(b)}_{u_z, v_z})^2$, $E_{\\mathrm{DC}} = E[0]$, and $E_{\\mathrm{AC}} = '
                          '\\sum_{z=1}^{63} E[z]$.',
                          'Definition 2 (AAN Factorization and Block Gram Matrices): Let $A \\in \\mathbb{R}^{8 '
                          '\\times 8}$ be the 5-multiplication AAN butterfly matrix using $C_2 = \\cos(\\pi/8)$, $C_4 '
                          '= \\cos(\\pi/4)$, $C_6 = \\cos(3\\pi/8)$, $M_2 = C_2 - C_6$, $M_4 = C_2 + C_6$, and let $S '
                          '= \\mathrm{diag}(s_0, \\ldots, s_7)$ with $s_0 = \\frac{1}{2\\sqrt{2}}$ and $s_v = '
                          '\\frac{1}{4\\cos(v\\pi/16)}$ ($v = 1, \\ldots, 7$). For $Y^{(b)} = B^{(b)} A^\\top$, define '
                          "eight $8 \\times 8$ symmetric Gram matrices $G^{(v)}_{r,r'} = \\sum_{b=1}^K Y^{(b)}_{r,v} "
                          "Y^{(b)}_{r',v}$."],
          'applications': ['JPEG Image Compression: Baseline JPEG folds AAN post-scaling into quantization tables and '
                           'scans AC coefficients in zigzag order so trailing zeros compress via run-length Huffman '
                           'coding.',
                           'Video Coding (MPEG/HEVC/AV1): Prediction residuals undergo blockwise integer DCT-II '
                           'transforms whose zigzag AC energy distributions guide rate-distortion block partitioning.',
                           'Watermarking, Forensics, and Compressed-Domain Retrieval: Mid-frequency zigzag bands host '
                           'watermarks, AC histograms expose double-JPEG forgery, and $E[1 \\ldots 63]$ classifies '
                           'textures directly from bitstreams.']},
 'FH15': {'id': 'FH15',
          'series': 'Fourier',
          'difficulty': 'Hard',
          'title': 'Homomorphic Echo Delay Detection via Real Power Cepstrum and Half-Size Real FFTs',
          'pdf_rel': 'solution/Fourier/FH15_IEEE.pdf',
          'scale_constraint': '$N = 2^k$ ($64 \\leq N \\leq 8{,}192$), $x \\in \\mathbb{Z}^N$ ($|x_n| \\leq 2{,}000$), '
                              '$4 \\leq Q_{\\min} \\leq Q_{\\max} < N/2$; promise $c[\\tau^*] > 0$ and $c[\\tau^*] > '
                              '1.5 \\max_{q \\neq \\tau^*} c[q]$ on $[Q_{\\min}, Q_{\\max}]$; 2,500 ms limit',
          'py_peak_ms': 45.64,
          'rs_peak_ms': 15.25,
          'speedup': '2.99x',
          'definitions': ['Definition 1 (Regularized Real Power Cepstrum): Given $x \\in \\mathbb{Z}^N$ with DFT $X = '
                          '\\mathcal{F}_N\\{x\\}$, define the regularized log power spectrum $L[k] = \\ln(|X[k]|^2 + '
                          '1)$ ($0 \\leq k < N$) and real power cepstrum $c[q] = \\mathrm{Re}\\left(\\frac{1}{N} '
                          '\\sum_{k=0}^{N-1} L[k] e^{+i 2\\pi k q / N}\\right)$ ($0 \\leq q < N$). Problem FH15 '
                          'outputs $\\tau^* = \\mathrm{arg\\,max}_{q \\in [Q_{\\min}, Q_{\\max}]} c[q]$.',
                          'Definition 2 (Dual Half-Size Real FFT Packing): With $M = N/2$ and $\\omega_N = e^{-i 2\\pi '
                          '/ N}$, pack $z[n] = x[2n] + i x[2n + 1]$ ($0 \\leq n < M$) with $Z = '
                          '\\mathcal{F}_M\\{z\\}$; set $X[0] = \\mathrm{Re}\\, Z[0] + \\mathrm{Im}\\, Z[0]$, $X[M] = '
                          '\\mathrm{Re}\\, Z[0] - \\mathrm{Im}\\, Z[0]$, and $X[k] = \\frac{Z[k] + '
                          '\\overline{Z[M-k]}}{2} - \\frac{i}{2}\\omega_N^k (Z[k] - \\overline{Z[M-k]})$ ($1 \\leq k < '
                          'M$). Pack real even $L$ into $W[k] = (L[k] + L[M - k]) + i\\omega_N^{-k}(L[k] - L[M - k])$ '
                          'and compute $\\tilde{c}[n] = \\sum_{k=0}^{M-1} W[k] \\omega_M^{-nk}$.'],
          'applications': ['Seismology and Nuclear Monitoring: Surface-reflected $pP$ depth phases generate echo '
                           'trains in teleseismic body waves whose source depth is directly isolated by the power '
                           'cepstrum.',
                           'Speech Pitch Tracking and MFCCs: Cepstral processing homomorphically separates '
                           'low-quefrency vocal-tract spectral envelopes from the high-quefrency voiced pitch spike.',
                           'Acoustic Echo Cancellation, Sonar, and Gearbox Diagnostics: Cepstral delay estimation '
                           'initializes multipath acoustic/sonar cancellers and collapses periodic gear-fault spectral '
                           'sidebands onto diagnostic rahmonics.']},
 'XH17': {'id': 'XH17',
          'series': 'Fourier',
          'difficulty': 'Hard',
          'title': 'Sub-Sample Circular Time Delay Estimation via Fourier Phase and Two-FFT Secant Refinement',
          'pdf_rel': 'solution/Fourier/XH17_IEEE.pdf',
          'scale_constraint': '$N = 2^k$ ($32 \\leq N \\leq 4{,}096$), $x, y \\in \\mathbb{Z}^N$ ($|x_n|, |y_n| \\leq '
                              '10^5$), $y$ is a bandlimited circular right shift of $x$ by $\\delta \\in [0, N)$ '
                              '(multiple of $0.01$); output $\\mathrm{round}(100\\delta)\\;\\mathrm{mod}\\;(100N)$; '
                              '2,000 ms limit',
          'py_peak_ms': 34.62,
          'rs_peak_ms': 7.27,
          'speedup': '4.76x',
          'definitions': ['Definition 1 (Continuous Trigonometric Cross-Correlation): Let $C[k] = \\overline{X[k]} '
                          'Y[k]$ ($M = N/2$). The continuous $N$-periodic real trigonometric cross-correlation $R : '
                          '\\mathbb{R} \\to \\mathbb{R}$ is $R(\\tau) = \\mathrm{Re}\\, C[0] + 2\\sum_{k=1}^{M-1} '
                          '\\mathrm{Re}\\left(C[k] e^{i 2\\pi k \\tau / N}\\right) + \\mathrm{Re}\\, C[M] '
                          '\\cos(\\pi\\tau)$. Problem XH17 finds $\\delta = \\mathrm{arg\\,max}_{\\tau \\in [0, N)} '
                          'R(\\tau)$ and outputs $\\mathrm{round}(100\\delta)\\;\\mathrm{mod}\\;(100N)$.',
                          'Definition 2 (Two-FFT Half-Sample Packing and Scaled Derivative): Pack $z[n] = x[n] + i '
                          'y[n]$ with $Z = \\mathcal{F}_N\\{z\\}$, set $c_{\\mathrm{nyq}} = 4\\,\\mathrm{Re}\\, '
                          'Z[M]\\,\\mathrm{Im}\\, Z[M]$, and for $1 \\leq k < M$ set $U[k] = (\\overline{Z[k]} + Z[N - '
                          'k])(Z[k] - \\overline{Z[N - k]})$ and $V[k] = U[k] \\cdot (\\sin(\\pi k / N) - i\\cos(\\pi '
                          'k / N))$. Define $H[0] = 0$, $H[M] = i c_{\\mathrm{nyq}}$, $H[N - k] = V[k] + U[k]$, $H[k] '
                          "= \\overline{V[k] - U[k]}$, $h = \\mathcal{F}_N\\{H\\}$, and $\\tilde{R}'(\\tau) = "
                          '2\\sum_{k=1}^{M-1} k\\,\\mathrm{Re}\\left(U[k] e^{i 2\\pi k \\tau / N}\\right) - M '
                          'c_{\\mathrm{nyq}} \\sin(\\pi\\tau)$.'],
          'applications': ['GNSS Tracking and Radar Ranging: At 100 MHz sampling, a 0.01-sample delay corresponds to 3 '
                           'cm range, achieved via Fourier-phase correlation without extreme ADC oversampling.',
                           'Ultrasound Elastography and Beamforming: Phased-array delay-and-sum beamforming and '
                           'tissue-strain tracking resolve sub-sample echoes via continuous trigonometric correlation.',
                           'Microphone-Array Localization and Seismic Interferometry: Acoustic GCC-PHAT arrays and '
                           'ambient-noise seismic monitors achieve sub-degree bearings and subsurface velocity '
                           'tracking via sub-sample phase delays.']},
 'FE02': {'id': 'FE02',
          'series': 'FFT',
          'difficulty': 'Easy',
          'title': 'Bit-Reversal Permutation for Iterative Radix-2 Cooley–Tukey Fast Fourier Transforms',
          'pdf_rel': 'solution/FFT/FE02_IEEE.pdf',
          'scale_constraint': 'N = 2^k (0 ≤ k ≤ 15, 1 ≤ N ≤ 32,768), |x_i| ≤ 10^9; 1,000 ms, 128 MB',
          'py_peak_ms': 46.26,
          'rs_peak_ms': 15.9,
          'speedup': '2.91x',
          'definitions': ['Definition 1 ($k$-Bit Reversal Map): For $k \\geq 1$ and $i = \\sum_{j=0}^{k-1} b_j 2^j '
                          '\\in \\mathbb{Z}_N$ ($b_j \\in \\{0, 1\\}$), $\\mathrm{rev}_k : \\mathbb{Z}_N \\to '
                          '\\mathbb{Z}_N$ is $\\mathrm{rev}_k(i) = \\sum_{j=0}^{k-1} b_j 2^{k-1-j}$, with '
                          '$\\mathrm{rev}_0(0) = 0$ for $N = 1$.',
                          'Definition 2 (Bit-Reversal Permutation): For $x = (x_0, \\dots, x_{N-1}) \\in '
                          '\\mathbb{Z}^N$ ($|x_i| \\leq 10^9$), the bit-reversed sequence $y = \\Pi_k(x) \\in '
                          '\\mathbb{Z}^N$ satisfies $y_i = x_{\\mathrm{rev}_k(i)}$ for all $i \\in \\mathbb{Z}_N$, or '
                          '$y = P_k x$ with permutation matrix $(P_k)_{i,m} = \\delta_{m, \\mathrm{rev}_k(i)}$.'],
          'applications': ['Marine Sonar and Acoustic Beamforming: Towed-array sonar processors run continuous '
                           '2^10–2^15-point FFTs for Doppler matched filtering using hardware bit-reversed DMA with '
                           'zero CPU copy latency.',
                           '4G LTE and 5G NR OFDM Baseband Engines: OFDM transceivers execute 2048- and 4096-point '
                           'IFFT/FFT pipelines at microsecond symbol rates with zero-cycle wire-reversed FPGA address '
                           'generators for conflict-free dual-port BRAM access.',
                           'Cache-Oblivious FFT Libraries (FFTW) and Quantum Circuits: Blocked recursive parity-split '
                           'permutations eliminate power-of-two L1/TLB set-associativity conflicts, while Quantum '
                           'Fourier Transform (QFT) circuits append a k-qubit SWAP reversal layer isomorphic to P_k.']},
 'FE06': {'id': 'FE06',
          'series': 'FFT',
          'difficulty': 'Easy',
          'title': 'Minimal Power-of-Two Zero-Padding and Aliasing Prevention in Radix-2 FFT Linear Convolution',
          'pdf_rel': 'solution/FFT/FE06_IEEE.pdf',
          'scale_constraint': 'Q ≤ 20,000 queries, 1 ≤ L_1, L_2 ≤ 10^9; 1,000 ms, 128 MB',
          'py_peak_ms': 43.28,
          'rs_peak_ms': 17.07,
          'speedup': '2.54x',
          'definitions': ['Definition 1 (Linear and $M$-Point Circular Convolution): For $x \\in \\mathbb{C}^{L_1}$ '
                          'and $h \\in \\mathbb{C}^{L_2}$, linear convolution $y_{\\mathrm{lin}} = x * h$ has length '
                          '$L_{\\mathrm{lin}} = L_1 + L_2 - 1$ with $y_{\\mathrm{lin}}[n] = \\sum_{k=0}^{L_1-1} x_k '
                          'h_{n-k}$ ($0 \\leq n \\leq L_1 + L_2 - 2$). For $M \\geq \\max(L_1, L_2)$ with zero-padded '
                          '$\\tilde{x}, \\tilde{h} \\in \\mathbb{C}^M$, $y_{\\mathrm{cyc}}^{(M)}[n] = '
                          '\\sum_{k=0}^{M-1} \\tilde{x}_k \\tilde{h}_{(n-k)\\ \\mathrm{mod}\\ M}$ for $0 \\leq n < M$.',
                          'Definition 2 (Minimal Radix-2 Zero-Padding Query): Given $(L_1, L_2)$ with $1 \\leq L_1, '
                          'L_2 \\leq 10^9$ and $S = L_1 + L_2$, find the smallest power of two $N = 2^k$ ($k \\geq 0$) '
                          'with $N \\geq S - 1$, and total padded zeros $Z = (N - L_1) + (N - L_2) = 2N - S$.'],
          'applications': ['Real-Time Partitioned Audio Reverb: Overlap-add and overlap-save engines filter 48–192 kHz '
                           'audio against 10^5-tap room impulse responses; minimal power-of-two N prevents cyclic '
                           'pre-ringing while minimizing latency.',
                           'Arbitrary-Precision Arithmetic and NTTs: GMP and FLINT multiply large integers and '
                           'polynomials via Schönhage–Strassen or radix-2 NTTs, zero-padding limb vectors to minimal '
                           'powers of two to avoid modular wrap-around.',
                           'SAR Pulse Compression and GPU FFT Autotuning: Synthetic Aperture Radar matched filters '
                           'eliminate cyclic range-ambiguity artifacts, while cuFFT autotuners use the padding ratio '
                           'Z/(L_1+L_2) in [1, 3) to choose between direct, Winograd, and FFT convolution.']},
 'FE09': {'id': 'FE09',
          'series': 'FFT',
          'difficulty': 'Easy',
          'title': 'Exact Linear FIR Convolution: Algebraic Foundations, Overflow Bounds, and Complexity Crossover',
          'pdf_rel': 'solution/FFT/FE09_IEEE.pdf',
          'scale_constraint': '1 ≤ N, M ≤ 800, |x_i|, |h_j| ≤ 10^5; 1,000 ms, 128 MB',
          'py_peak_ms': 39.15,
          'rs_peak_ms': 15.93,
          'speedup': '2.46x',
          'definitions': ['Definition 1 (Linear FIR Convolution): For $x \\in \\mathbb{Z}^N$ and $h \\in '
                          '\\mathbb{Z}^M$ with $|x_i|, |h_j| \\leq A = 10^5$, the linear convolution $y = x * h \\in '
                          '\\mathbb{Z}^L$ of length $L = N + M - 1$ is $y_n = \\sum_{k=k_{\\min}(n)}^{k_{\\max}(n)} '
                          'x_k h_{n-k}$ ($0 \\leq n \\leq L - 1$), with $k_{\\min}(n) = \\max(0, n - M + 1)$ and '
                          '$k_{\\max}(n) = \\min(N - 1, n)$.',
                          'Definition 2 (Generating Polynomial Representation): Map any $u \\in \\mathbb{Z}^r$ to '
                          '$U(z) = \\sum_{k=0}^{r-1} u_k z^k \\in \\mathbb{Z}[z]$; under linear convolution, $y = x * '
                          'h$ maps to $Y(z) = \\sum_{n=0}^{L-1} y_n z^n \\in \\mathbb{Z}[z]$.'],
          'applications': ['Room Acoustics and Ultrasonic Characterization: Acoustic labs convolve probe pulses with '
                           'measured FIR impulse responses to build distortion-free ground truth for calibrating FFT '
                           'overlap-add filters.',
                           'Fixed-Point Embedded MAC Pipelines: Hearing aids, ECG notch filters, and wireless '
                           'equalizers execute 16–512-tap FIR filters on DSP MAC units whose exact accumulator '
                           'guard-bit widths are certified by overflow bounds.',
                           'Differential Verification of FFT/NTT Kernels and Exact Discrete Probability: '
                           'High-assurance radar, seismic, and lattice-cryptography libraries verify SIMD FFT/NTT code '
                           'against exact Karatsuba/Kronecker convolution, while combinatorics computes sums of '
                           'integer random variables without floating-point tail loss.']},
 'FE10': {'id': 'FE10',
          'series': 'FFT',
          'difficulty': 'Easy',
          'title': 'Address Generation and Stage Scheduling for Iterative Radix-2 Cooley–Tukey FFT Butterflies',
          'pdf_rel': 'solution/FFT/FE10_IEEE.pdf',
          'scale_constraint': 'N = 2^k (1 ≤ k ≤ 16, 2 ≤ N ≤ 65,536), s ∈ {1,…,k}, 1 ≤ M ≤ min(200, N/2); 1,000 ms, 128 '
                              'MB',
          'py_peak_ms': 42.75,
          'rs_peak_ms': 14.8,
          'speedup': '2.89x',
          'definitions': ['Definition 1 (Stage-$s$ Geometry Parameters): At stage $s \\in \\{1, \\dots, k\\}$ of an '
                          'iterative $N$-point radix-2 FFT ($N = 2^k$), define block length $L = 2^s$, half-span '
                          '(butterfly stride) $H = 2^{s-1}$, and group count $G = N/L = 2^{k-s}$, satisfying $L = 2H$ '
                          'and $G \\cdot H = N/2$.',
                          'Definition 2 (Canonical Cooley–Tukey Stage Schedule): In lexicographic order over group $g '
                          '\\in \\{0, \\dots, G-1\\}$ and offset $r \\in \\{0, \\dots, H-1\\}$ with linear butterfly '
                          'rank $t = gH + r \\in \\{0, \\dots, N/2 - 1\\}$, the $t$-th butterfly pair is $i(t) = gL + '
                          'r$ and $j(t) = i(t) + H = gL + r + H$.'],
          'applications': ['FPGA Conflict-Free Dual-Bank Memory: Partitioning SRAM into two banks by address '
                           'bit-parity guarantees i(t) and j(t) (differing only in bit s - 1) hit opposite banks, '
                           'sustaining one butterfly per cycle via wire-multiplexed bit insertion.',
                           '5G NR and Wi-Fi 7 Channelizers: Pipelined Radix-2 Multi-path Delay Commutator (R2MDC) '
                           'receivers map stage strides H = 2^(s-1) directly to hardware shift-register delay lengths.',
                           'GPU Warp/SIMD Vectorization and RTL Verification: cuFFT and FFTW use unit-stride vector '
                           'loads when H >= W and stage-mask shuffles when H < W; pre-silicon RTL address-generation '
                           'unit (AGU) traces are checked against canonical schedules to prove zero operand '
                           'aliasing.']},
 'FE16': {'id': 'FE16',
          'series': 'FFT',
          'difficulty': 'Easy',
          'title': 'Circular Time-Shift Operators, Autocorrelation Symmetry, and Wiener–Khinchin Duality in Finite '
                   'Sequences',
          'pdf_rel': 'solution/FFT/FE16_IEEE.pdf',
          'scale_constraint': '1 ≤ N ≤ 16,384, |x_i| ≤ 10^6, 0 ≤ d < N; 1,000 ms, 128 MB',
          'py_peak_ms': 46.93,
          'rs_peak_ms': 15.12,
          'speedup': '3.10x',
          'definitions': ['Definition 1 (Circular Right-Shift Operator): For $d \\in \\mathbb{Z}_N$, the circular '
                          'right-shift operator $S_d : \\mathbb{C}^N \\to \\mathbb{C}^N$ maps $x$ to $y = S_d x$ with '
                          '$y_i = (S_d x)_i = x_{(i-d)\\ \\mathrm{mod}\\ N}$ for $i \\in \\mathbb{Z}_N$.',
                          'Definition 2 (Circular Autocorrelation at Lag $d$): The circular autocorrelation $R : '
                          '\\mathbb{Z}_N \\to \\mathbb{Z}$ of real sequence $x \\in \\mathbb{Z}^N$ at lag $d \\in '
                          '\\mathbb{Z}_N$ is $R(d) = \\sum_{i=0}^{N-1} x_i x_{(i+d)\\ \\mathrm{mod}\\ N}$.'],
          'applications': ['Pulse-Doppler Radar and Sonar Echo Detection: Surveillance radars correlate echo frames '
                           'against circularly delayed replicas to find coherent pulse-repetition intervals even under '
                           'strong additive noise.',
                           'OFDM Cyclic-Prefix Frame Synchronization: 4G LTE, 5G NR, and IEEE 802.11 receivers '
                           'evaluate lag-N autocorrelation over the cyclic prefix to lock onto symbol boundaries and '
                           'estimate carrier frequency offset.',
                           'CDMA/GPS Acquisition and Speech/Pulsar Periodicity: Spread-spectrum Gold and Zadoff–Chu '
                           'codes engineer near-zero off-peak circular autocorrelation for multi-user timing, while '
                           'vocoders and radio-astronomy pipelines detect pitch and pulsar periods.']},
 'XE18': {'id': 'XE18',
          'series': 'FFT',
          'difficulty': 'Easy',
          'title': 'Exact Pointwise Spectrum Multiplication and Energy Conservation in the Gaussian Integer Ring',
          'pdf_rel': 'solution/FFT/XE18_IEEE.pdf',
          'scale_constraint': '1 ≤ N ≤ 4,096, |a_k|, |b_k|, |c_k|, |d_k| ≤ 3,000; 1,000 ms, 128 MB',
          'py_peak_ms': 38.78,
          'rs_peak_ms': 15.95,
          'speedup': '2.43x',
          'definitions': ['Definition 1 (Pointwise Gaussian Spectrum Product): Given two spectra $u, v \\in '
                          '\\mathbb{Z}[i]^N$ with $u_k = a_k + i b_k$, $v_k = c_k + i d_k$, and $|a_k|, |b_k|, |c_k|, '
                          '|d_k| \\leq M = 3{,}000$, their pointwise (Hadamard) product $z = u \\odot v \\in '
                          '\\mathbb{Z}[i]^N$ has $z_k = \\mathrm{re}_k + i\\,\\mathrm{im}_k$ with $\\mathrm{re}_k = '
                          'a_k c_k - b_k d_k$ and $\\mathrm{im}_k = a_k d_k + b_k c_k$ ($0 \\leq k < N$).',
                          'Definition 2 (Exact Total Spectral Energy): With Gaussian integer norm $\\mathcal{N}(x + i '
                          'y) = x^2 + y^2$, the exact total spectral energy of $z = u \\odot v$ is $E = '
                          '\\sum_{k=0}^{N-1} \\mathcal{N}(z_k) = \\sum_{k=0}^{N-1} (\\mathrm{re}_k^2 + '
                          '\\mathrm{im}_k^2) \\in \\mathbb{Z}_{\\geq 0}$.'],
          'applications': ['Frequency-Domain Wireless Equalization (OFDM/SC-FDE): 5G NR and broadband receivers invert '
                           'multipath fading via pointwise complex subcarrier multiplication while tracking total '
                           'subband energy E for automatic gain control.',
                           'Fast Acoustic and Image Matched Filtering: FFT template matching, convolution reverb, and '
                           'optical phase correlation spend their filtering pass in pointwise Hadamard products where '
                           'spectral energy verifies lossless gain normalization.',
                           'FPGA DSP-Slice Optimization and Number-Theoretic Signal Processing: Radar and SDR FPGAs '
                           "use Gauss's 3-multiplication trick to cut DSP48 multiplier usage by 25%, while lattice "
                           'cryptography over Z[i]/(p) requires exact norm-preserving multiplication without '
                           'floating-point drift.']},
 'FM01': {'id': 'FM01',
          'series': 'FFT',
          'difficulty': 'Medium',
          'title': 'Fast Polynomial Multiplication via Complex FFT Squaring and Signed Kronecker Substitution',
          'pdf_rel': 'solution/FFT/FM01_IEEE.pdf',
          'scale_constraint': '1 ≤ N, M ≤ 16,384, -1,000 ≤ a_i, b_j ≤ 1,000; 2,000 ms, 256 MB',
          'py_peak_ms': 92.29,
          'rs_peak_ms': 21.11,
          'speedup': '4.37x',
          'definitions': ['Definition 1 (Exact Linear Polynomial Convolution): Given $a \\in \\mathbb{Z}^N$ and $b '
                          '\\in \\mathbb{Z}^M$ with $|a_i|, |b_j| \\leq V = 1{,}000$, associate $A(x) = '
                          '\\sum_{i=0}^{N-1} a_i x^i$ and $B(x) = \\sum_{j=0}^{M-1} b_j x^j$; the product $C(x) = '
                          'A(x)B(x) = \\sum_{k=0}^{N+M-2} c_k x^k$ has coefficients $c_k = \\sum_{i+j=k} a_i b_j$ ($0 '
                          '\\leq i < N, 0 \\leq j < M$).',
                          'Definition 2 (Zero-Padded Length-$L$ DFT): Set $L = 2^{\\lceil \\log_2(N+M-1) \\rceil} '
                          '\\leq 32{,}768$ and $\\omega_L = e^{-2\\pi i/L}$. For $z \\in \\mathbb{C}^L$, $Z_r = '
                          '\\mathcal{F}_L\\{z\\}_r = \\sum_{n=0}^{L-1} z_n \\omega_L^{nr}$ and $z_n = L^{-1} '
                          '\\sum_{r=0}^{L-1} Z_r \\omega_L^{-nr}$, with cyclic convolution $(u \\circledast_L v)_k = '
                          '\\sum_{m=0}^{L-1} u_m v_{(k-m)\\ \\mathrm{mod}\\ L}$ obeying $\\mathcal{F}_L\\{u '
                          '\\circledast_L v\\} = \\mathcal{F}_L\\{u\\} \\odot \\mathcal{F}_L\\{v\\}$.'],
          'applications': ['Real-Time Acoustic Convolution Reverb: Architectural acoustics and spatial audio engines '
                           'convolve dry audio with >10^4-tap room impulse responses at 48 kHz via partitioned '
                           'overlap-add FFT blocks for sub-10 ms latency.',
                           'Arbitrary-Precision Arithmetic and Computer Algebra: Production libraries (GMP, FLINT) '
                           'combine Kronecker substitution with Schönhage–Strassen FFT multiplication for '
                           'multi-million-bit integers and high-degree exact polynomials.',
                           'Radar/Seismic Matched Filtering and Discrete Probability: Pulse-compression radar and '
                           'reflection seismology correlate chirps in O(L log L) time, while risk models multiply '
                           'probability generating polynomials without tail-cancellation error.']},
 'FM02': {'id': 'FM02',
          'series': 'FFT',
          'difficulty': 'Medium',
          'title': 'Exact Number Theoretic Transform and Inverse Transform Modulo 998244353',
          'pdf_rel': 'solution/FFT/FM02_IEEE.pdf',
          'scale_constraint': 'p = 998,244,353 = 119·2^23 + 1, g = 3, N = 2^k (1 ≤ N ≤ 32,768), FWD/INV; 2,000 ms, 256 '
                              'MB',
          'py_peak_ms': 122.21,
          'rs_peak_ms': 17.51,
          'speedup': '6.98x',
          'definitions': ['Definition 1 (NTT-Friendly Prime Field $\\mathbb{F}_p$): Let $p = 998{,}244{,}353 = 119 '
                          '\\cdot 2^{23} + 1$ and $g = 3$. For any $N = 2^k$ ($0 \\leq k \\leq 23$; in FM02, $0 \\leq '
                          'k \\leq 15$), define the $N$-th root of unity $\\omega_N \\equiv g^{(p-1)/N}\\ '
                          '(\\mathrm{mod}\\ p)$.',
                          'Definition 2 (Forward and Inverse NTT): For $a \\in \\mathbb{F}_p^N$, the forward NTT $A = '
                          '\\mathcal{T}_N(a)$ and inverse NTT $\\tilde{a} = \\mathcal{T}_N^{-1}(A)$ are $A_k \\equiv '
                          '\\sum_{j=0}^{N-1} a_j \\omega_N^{jk}\\ (\\mathrm{mod}\\ p)$ and $\\tilde{a}_j \\equiv '
                          'N^{-1} \\sum_{k=0}^{N-1} A_k \\omega_N^{-jk}\\ (\\mathrm{mod}\\ p)$ for $0 \\leq k, j < N$, '
                          'with $N^{-1} \\equiv N^{p-2}\\ (\\mathrm{mod}\\ p)$ and $\\omega_N^{-1} \\equiv '
                          '\\omega_N^{p-2}\\ (\\mathrm{mod}\\ p)$.'],
          'applications': ['Post-Quantum Lattice Cryptography: NIST standards ML-KEM (Kyber) and ML-DSA (Dilithium) '
                           'accelerate constant-time ideal-lattice polynomial arithmetic using NTTs over primes q = '
                           '3329 and q = 8380417.',
                           'Zero-Knowledge Proofs (ZK-STARKs / PLONK): Transparent proof systems encode degree-2^20+ '
                           'execution traces over high 2-adicity fields (including p = 998,244,353 and Goldilocks 2^64 '
                           '- 2^32 + 1) using NTT/INTT for Reed–Solomon low-degree testing.',
                           'Fully Homomorphic Encryption (FHE) and CRT Convolution: BGV, BFV, and CKKS ciphertexts run '
                           'radix-4 GPU/FPGA NTT pipelines across RNS prime chains, while multi-prime CRT convolution '
                           'delivers error-free Reed–Solomon decoding and integer multiplication.']},
 'FM06': {'id': 'FM06',
          'series': 'FFT',
          'difficulty': 'Medium',
          'title': 'Fast Circular Cross-Correlation for Exact Time-Delay Estimation via FFT',
          'pdf_rel': 'solution/FFT/FM06_IEEE.pdf',
          'scale_constraint': 'N = 2^k (8 ≤ N ≤ 16,384, 3 ≤ k ≤ 14), |x_n|, |y_n| ≤ 1,000, unique argmax d*; 2,000 ms, '
                              '256 MB',
          'py_peak_ms': 97.18,
          'rs_peak_ms': 14.8,
          'speedup': '6.56x',
          'definitions': ['Definition 1 (Circular Cross-Correlation and TDE): For $x, y \\in \\mathbb{Z}^N$ ($N = 2^k, '
                          '3 \\leq k \\leq 14$) with $|x_n|, |y_n| \\leq V = 1{,}000$, the circular cross-correlation '
                          '$C = (x \\star y) \\in \\mathbb{Z}^N$ is $C[d] = \\sum_{n=0}^{N-1} x_n y_{(n+d)\\ '
                          '\\mathrm{mod}\\ N}$ ($0 \\leq d < N$); TDE seeks $(d^*, C[d^*])$ with unique $d^* = '
                          '\\arg\\max_{0 \\leq d < N} C[d]$.',
                          'Definition 2 (Length-$N$ DFT and Modular Time Reversal): With $\\omega_N = e^{-2\\pi i/N}$, '
                          '$U_r = \\mathcal{F}_N\\{u\\}_r = \\sum_{n=0}^{N-1} u_n \\omega_N^{nr}$ and $u_n = N^{-1} '
                          '\\sum_{r=0}^{N-1} U_r \\omega_N^{-nr}$. The circularly time-reversed sequence $\\tilde{x} '
                          '\\in \\mathbb{Z}^N$ is defined by $\\tilde{x}_m = x_{(-m)\\ \\mathrm{mod}\\ N}$ for $0 '
                          '\\leq m < N$.'],
          'applications': ['Passive Sonar and Marine Bioacoustic TDOA: Seafloor hydrophone arrays triangulate whale '
                           'vocalizations and maritime emitters by computing pairwise FFT cross-correlations to form '
                           'Time Difference of Arrival hyperbolas.',
                           'GNSS / GPS Parallel Code-Phase Acquisition: Satellite navigation receivers circularly '
                           'correlate baseband frames with periodic 1023-chip Gold PRN codes in the frequency domain, '
                           'accelerating satellite lock by orders of magnitude.',
                           'Phase-Correlation Image Registration (PIV) and VLBI Radio Interferometry: Satellite '
                           'imagery alignment (GCC-PHAT) estimates illumination-invariant shifts, while continental '
                           'VLBI radio-telescope arrays measure wavefront arrival delays to sub-nanosecond '
                           'precision.']},
 'FM08': {'id': 'FM08',
          'series': 'FFT',
          'difficulty': 'Medium',
          'title': 'Fast Walsh–Hadamard Transform for Exact Bitwise XOR Convolution',
          'pdf_rel': 'solution/FFT/FM08_IEEE.pdf',
          'scale_constraint': 'N = 2^k <= 32,768 (1 <= k <= 15), -1000 <= a_i, b_i <= 1000; 2000 ms, 256 MB',
          'py_peak_ms': 146.11,
          'rs_peak_ms': 16.42,
          'speedup': '8.90x',
          'definitions': ['Definition 1 (Boolean Group and Exact XOR Convolution): Identify each index $x \\in \\{0, '
                          '\\ldots, N-1\\}$ ($N = 2^k$, $1 \\leq k \\leq 15$) with its $k$-bit vector $(x_0, \\ldots, '
                          'x_{k-1}) \\in \\mathbb{Z}_2^k$ under bitwise XOR $\\oplus$. Given $a, b \\in \\mathbb{Z}^N$ '
                          'with $|a_i|, |b_i| \\leq V = 1000$, the exact XOR convolution $c = a *_{\\oplus} b \\in '
                          '\\mathbb{Z}^N$ is $c_m = \\sum_{i \\oplus j = m} a_i b_j = \\sum_{i=0}^{N-1} a_i b_{i '
                          '\\oplus m}$ for $0 \\leq m < N$.',
                          'Definition 2 (Boolean Characters and Sylvester–Hadamard Matrix): For $u, x \\in '
                          '\\mathbb{Z}_2^k$, define the mod-2 dot product $\\langle u, x \\rangle = \\sum_{r=0}^{k-1} '
                          'u_r x_r\\ \\mathrm{mod}\\ 2$ and character $\\chi_u(x) = (-1)^{\\langle u, x \\rangle}$. '
                          'The Sylvester–Hadamard matrix $H_k \\in \\{-1, +1\\}^{2^k \\times 2^k}$ is defined '
                          'recursively by $H_0 = [1]$ and $H_k = H_1 \\otimes H_{k-1} = H_1^{\\otimes k}$ where $H_1 = '
                          '[[1, 1], [1, -1]]$, and the unnormalized WHT of $a \\in \\mathbb{Z}^N$ is $\\hat{a} = H_k '
                          'a$.'],
          'applications': ['Video Transform Coding (H.264/HEVC/AV1): Evaluates 4x4 and 8x8 SATD via multiplier-free '
                           'WHT blocks for fast motion estimation and mode selection.',
                           'CDMA Spread Spectrum: Standards such as IS-95 and cdma2000 assign orthogonal H_6 Walsh '
                           'codes to separate concurrent users via rapid FWHT despreading.',
                           'Cryptanalysis of Boolean S-Boxes & Reed–Muller Codes: Computes Walsh spectra via FWHT to '
                           'measure cipher nonlinearity/bentness and performs O(N log N) soft-decision decoding of '
                           'first-order Reed–Muller codes in deep-space telemetry and 5G.']},
 'FM14': {'id': 'FM14',
          'series': 'FFT',
          'difficulty': 'Medium',
          'title': 'Wildcard String Matching via Weighted Polynomial Convolution and Bit-Parallel Filtering',
          'pdf_rel': 'solution/FFT/FM14_IEEE.pdf',
          'scale_constraint': '1 <= m = |P| <= n = |T| <= 32,768, Sigma = {a,...,z} (|Sigma| = 26), P in (Sigma U '
                              '{?})^m; 2500 ms, 256 MB',
          'py_peak_ms': 44.19,
          'rs_peak_ms': 15.29,
          'speedup': '2.89x',
          'definitions': ['Definition 1 (Wildcard Pattern Matching): Let $\\Sigma = \\{\\mathrm{a}, \\ldots, '
                          '\\mathrm{z}\\}$ ($|\\Sigma| = 26$), $T = T_0 \\cdots T_{n-1} \\in \\Sigma^n$, and $P = P_0 '
                          '\\cdots P_{m-1} \\in (\\Sigma \\cup \\{?\\})^m$ with $1 \\leq m \\leq n \\leq 32{,}768$. '
                          'Position $i \\in \\{0, \\ldots, n-m\\}$ is a valid match iff for every $j \\in \\{0, '
                          '\\ldots, m-1\\}$, either $P_j = ?$ or $P_j = T_{i+j}$.',
                          'Definition 2 (Integer Encoding and Weighted Mismatch Polynomials): Define $\\phi(?) = 0$ '
                          'and $\\phi(c) \\in \\{1, \\ldots, 26\\}$ bijectively for $c \\in \\Sigma$, setting $t_k = '
                          '\\phi(T_k)$ and $p_j = \\phi(P_j)$. For each alignment $0 \\leq i \\leq n-m$, define the '
                          'symmetric Clifford–Clifford mismatch score $S_{\\mathrm{sym}}(i) = \\sum_{j=0}^{m-1} p_j '
                          't_{i+j} (t_{i+j} - p_j)^2$ and one-sided reduced score $S(i) = \\sum_{j=0}^{m-1} p_j '
                          '(t_{i+j} - p_j)^2$.'],
          'applications': ['Bioinformatics Conserved Motif Discovery: Scans chromosomes for transcription-factor '
                           'binding sites and degenerated PROSITE protein motifs with wildcards (N/X) without '
                           'quadratic blowup.',
                           'Network Intrusion Detection (NIDS): Packet-inspection engines (Snort/Suricata) match '
                           "masked byte signatures with don't-care offsets via bit-parallel shift-AND filters.",
                           'Malware Binary Forensics & YARA Scanning: Detects obfuscated x86/ARM instruction sequences '
                           'using wildcard opcode masks (e.g., 48 8B ?? ?? 89) at memory-bandwidth speeds.']},
 'XM18': {'id': 'XM18',
          'series': 'FFT',
          'difficulty': 'Medium',
          'title': 'Exact Circular Convolution Modulo 998244353 via Bit-Reversal-Free Radix-4 NTT',
          'pdf_rel': 'solution/FFT/XM18_IEEE.pdf',
          'scale_constraint': 'p = 998,244,353 = 119*2^23 + 1 (g = 3), N = 2^k <= 32,768 (1 <= k <= 15), a, b in '
                              'F_p^N; 1500 ms, 256 MB',
          'py_peak_ms': 167.31,
          'rs_peak_ms': 19.99,
          'speedup': '8.37x',
          'definitions': ['Definition 1 (Modular Circular Convolution and Quotient Ring): Let $p = 998{,}244{,}353$, '
                          '$g = 3$, and $N = 2^k$ ($1 \\leq k \\leq 15$). Given $a, b \\in \\mathbb{F}_p^N$, define '
                          '$A(x) = \\sum_{i=0}^{N-1} a_i x^i$ and $B(x) = \\sum_{j=0}^{N-1} b_j x^j$ in $R_N = '
                          '\\mathbb{F}_p[x]/(x^N - 1)$. The exact circular convolution $c = a \\circledast_N b \\in '
                          '\\mathbb{F}_p^N$ is the coefficient vector of $C(x) \\equiv A(x)B(x)\\ (\\mathrm{mod}\\ x^N '
                          '- 1)$, i.e., $c_k \\equiv \\sum_{(i+j)\\ \\mathrm{mod}\\ N = k} a_i b_j\\ (\\mathrm{mod}\\ '
                          'p)$ for $0 \\leq k < N$.',
                          'Definition 2 (Spectral Evaluation Map and Quarter-Turn Constants): Let $\\omega_N \\equiv '
                          'g^{(p-1)/N}\\ (\\mathrm{mod}\\ p)$ be the principal primitive $N$-th root of unity in '
                          '$\\mathbb{F}_p^{\\times}$, and define $\\iota = \\omega_4 \\equiv g^{(p-1)/4} \\equiv '
                          '911{,}660{,}635\\ (\\mathrm{mod}\\ p)$ and $\\iota^{-1} \\equiv p - \\iota \\equiv '
                          '86{,}583{,}718\\ (\\mathrm{mod}\\ p)$ satisfying $\\iota^2 \\equiv -1\\ (\\mathrm{mod}\\ '
                          'p)$. Define $\\Phi: R_N \\to \\mathbb{F}_p^N$ by $\\Phi(f) = (f(1), f(\\omega_N), \\ldots, '
                          'f(\\omega_N^{N-1}))$.'],
          'applications': ['Post-Quantum Lattice Cryptography (ML-KEM / ML-DSA): NIST-standardized CRYSTALS-Kyber and '
                           'Dilithium multiply ring polynomials modulo x^256 + 1 via bit-reversal-free DIF/DIT NTTs '
                           'for constant-time key encapsulation and signing.',
                           'Homomorphic Encryption: BFV, BGV, and CKKS evaluate encrypted circuits via '
                           'zero-padding-free cyclic/negacyclic NTTs over Z_q[x]/(x^N +/- 1) for N in [2^12, 2^16].',
                           'Cyclic Algebraic Codes & ZK-STARKs: Accelerates Reed–Solomon/BCH cyclic syndromes over '
                           'F_q[x]/(x^N - 1) and evaluates coset quotients across million-element witnesses without '
                           'bit-reversal stalls.']},
 'FH04': {'id': 'FH04',
          'series': 'FFT',
          'difficulty': 'Hard',
          'title': 'Formal Power Series Inversion Modulo x^N via Newton–Raphson and Number Theoretic Transforms',
          'pdf_rel': 'solution/FFT/FH04_IEEE.pdf',
          'scale_constraint': '1 <= N <= 16,384, p = 998,244,353 = 119*2^23 + 1 (g = 3), a_0 != 0 (mod p); 3000 ms',
          'py_peak_ms': 172.57,
          'rs_peak_ms': 19.53,
          'speedup': '8.84x',
          'definitions': ['Definition 1 (Truncated Formal Power Series Inverse): Given $N \\in [1, 16{,}384]$ and '
                          '$A(x) = \\sum_{i=0}^{N-1} a_i x^i \\in \\mathbb{F}_p[x]$ ($p = 998{,}244{,}353$) with $a_0 '
                          '\\neq 0\\ (\\mathrm{mod}\\ p)$, the inverse of $A$ modulo $x^N$ is the polynomial $B(x) = '
                          '\\sum_{i=0}^{N-1} b_i x^i \\in \\mathbb{F}_p[x]$ ($\\deg B < N$) satisfying $A(x) B(x) '
                          '\\equiv 1\\ (\\mathrm{mod}\\ x^N)$ in $\\mathbb{F}_p[[x]]$.',
                          'Definition 2 (Middle-Product Newton Operator): Given $B_k(x)$ with $\\deg B_k < k$ and '
                          '$A(x) B_k(x) \\equiv 1\\ (\\mathrm{mod}\\ x^k)$, set $A_{2k}(x) = A(x)\\ \\mathrm{mod}\\ '
                          'x^{2k}$ and define the upper residual $E_k(x)$ ($\\deg E_k < k$) by $A_{2k}(x) B_k(x) '
                          '\\equiv 1 + x^k E_k(x)\\ (\\mathrm{mod}\\ x^{2k})$. The middle-product Newton iterate is '
                          '$B_{2k}(x) = B_k(x) - x^k (B_k(x) E_k(x)\\ \\mathrm{mod}\\ x^k)$ ($\\deg B_{2k} < 2k$).'],
          'applications': ['Computer Algebra Systems (FLINT, PARI/GP, GMP): Uses middle-product Newton inversion as '
                           'the backbone for Euclidean polynomial division, subproduct-tree multipoint evaluation, and '
                           'Barrett modular reduction.',
                           'Analytic Combinatorics: Extracts coefficients of rational, algebraic, and exponential '
                           'generating functions (connected graphs, trees, integer partitions) via series inversion, '
                           'ln A, and exp A.',
                           'Coding Theory, Padé Approximation & DSP: Solves Berlekamp–Massey key equations in '
                           'Reed–Solomon decoders, computes Hermite–Padé approximants, and truncates IIR inverse '
                           'deconvolution filters Q(z)^(-1) mod z^N.']},
 'FH09': {'id': 'FH09',
          'series': 'FFT',
          'difficulty': 'Hard',
          'title': 'Optimal Circular DNA Sequence Alignment via Alphabet-Indicator Spectral Correlation',
          'pdf_rel': 'solution/FFT/FH09_IEEE.pdf',
          'scale_constraint': 'Sigma = {A, C, G, T} (|Sigma| = 4), S, T in Sigma^N, 1 <= N <= 32,768; 3000 ms',
          'py_peak_ms': 123.96,
          'rs_peak_ms': 20.77,
          'speedup': '5.97x',
          'definitions': ['Definition 1 (Optimal Circular DNA Alignment): Let $\\Sigma = \\{\\mathrm{A}, \\mathrm{C}, '
                          '\\mathrm{G}, \\mathrm{T}\\}$ and $S, T \\in \\Sigma^N$ ($1 \\leq N \\leq 32{,}768$). For '
                          'each cyclic shift $d \\in \\{0, \\ldots, N-1\\}$, define $\\mathrm{Matches}(d) = '
                          '\\sum_{i=0}^{N-1} \\mathbf{1}[S_i = T_{(i+d)\\ \\mathrm{mod}\\ N}]$. Problem FH09 seeks '
                          '$M^* = \\max_{0 \\leq d < N} \\mathrm{Matches}(d)$ and $d^* = \\min\\{d \\in [0, N) : '
                          '\\mathrm{Matches}(d) = M^*\\}$.',
                          'Definition 2 (Indicators and Linearized Cross-Correlation): For each $\\sigma \\in '
                          '\\Sigma$, define $I_{\\sigma}(S)_i = \\mathbf{1}[S_i = \\sigma]$, $I_{\\sigma}(T)_j = '
                          '\\mathbf{1}[T_j = \\sigma]$, and circular cross-correlation $(u \\star v)[d] = '
                          '\\sum_{i=0}^{N-1} u_i v_{(i+d)\\ \\mathrm{mod}\\ N}$. Define the reversed indicator '
                          '$a_i^{(\\sigma)} = \\mathbf{1}[S_{N-1-i} = \\sigma]$ ($0 \\leq i < N$) and periodic '
                          'extension $b_j^{(\\sigma)} = \\mathbf{1}[T_{j\\ \\mathrm{mod}\\ N} = \\sigma]$ ($0 \\leq j '
                          '< 2N-1$).'],
          'applications': ['Plasmid and Mitochondrial Alignment: Locates optimal origin-free alignments and structural '
                           'rearrangements for circular bacterial plasmids, bacteriophages, and animal mitochondrial '
                           'genomes (~16.6 kb in humans).',
                           'Tandem Repeat and Periodicity Discovery: Self-correlating a genome (T = S) detects '
                           'satellite DNA periods, CRISPR repeat spacing, and 3-bp codon reading-frame periodicities '
                           'in O(N log N) time.',
                           'Rotational Image Registration, Cryo-EM & Wireless Frame Synchronization: Polar-coordinate '
                           'FFT correlation scores all planar orientations simultaneously and detects cyclic preamble '
                           'offsets in GPS Gold codes, CDMA, and OFDM.']},
 'FH14': {'id': 'FH14',
          'series': 'FFT',
          'difficulty': 'Hard',
          'title': 'Fast Disjoint Subset Convolution via Ranked Zeta and Möbius Transforms',
          'pdf_rel': 'solution/FFT/FH14_IEEE.pdf',
          'scale_constraint': '1 <= n <= 15 (2^n <= 32,768 masks), f, g : 2^U -> F_p, p = 998,244,353; 3500 ms',
          'py_peak_ms': 199.73,
          'rs_peak_ms': 32.26,
          'speedup': '6.19x',
          'definitions': ['Definition 1 (Disjoint Subset Convolution): Let $U = \\{0, \\ldots, n-1\\}$ ($1 \\leq n '
                          '\\leq 15$) and $p = 998{,}244{,}353$. Given $f, g : 2^U \\to \\mathbb{F}_p$, their disjoint '
                          'subset convolution $h = f *_{\\mathrm{sub}} g : 2^U \\to \\mathbb{F}_p$ is $h(S) = \\sum_{A '
                          '\\subseteq S} f(A) g(S \\setminus A) = \\sum_{A \\cup B = S,\\, A \\cap B = \\emptyset} '
                          'f(A) g(B)\\ (\\mathrm{mod}\\ p)$ for each $S \\subseteq U$.',
                          'Definition 2 (Ranked Lifting, Zeta, and Möbius Operators): For rank $k \\in \\{0, \\ldots, '
                          'n\\}$, define $\\tilde{f}_k(S) = f(S) \\mathbf{1}[|S| = k]$ (and similarly $\\tilde{g}_k$). '
                          'For $\\phi : 2^U \\to \\mathbb{F}_p$, define its Zeta transform $(\\mathcal{Z}\\phi)(S) = '
                          '\\sum_{T \\subseteq S} \\phi(T)$ and Möbius transform $(\\mathcal{M}\\phi)(S) = \\sum_{T '
                          '\\subseteq S} (-1)^{|S \\setminus T|} \\phi(T)$.'],
          'applications': ['Graph Coloring and Chromatic Polynomials: Counting proper k-colorings of an n-vertex graph '
                           'reduces to k-fold subset convolution of independent-set indicators, yielding O*(2^n) '
                           'chromatic number and Tutte polynomial solvers.',
                           'Exact Minimum Steiner Trees: Accelerates Dreyfus–Wagner DP for VLSI wire routing and '
                           'phylogenetic reconstruction, improving terminal dependence from O(3^k |V|) to O(2^k k^2 '
                           '|V|).',
                           'Bayesian Network Structure Learning & Coalition Generation: Evaluates exact '
                           'maximum-likelihood DAG subset-partitioning recurrences and optimal disjoint agent '
                           'partitioning in combinatorial auctions.']},
 'FH17': {'id': 'FH17',
          'series': 'FFT',
          'difficulty': 'Hard',
          'title': 'Exact Arbitrary-Precision Integer Multiplication via Base-100 Number Theoretic Transforms',
          'pdf_rel': 'solution/FFT/FH17_IEEE.pdf',
          'scale_constraint': 'A, B in Z_>=0 with decimal digit lengths 1 <= D_A, D_B <= 40,000, p = 998,244,353 (g = '
                              '3); 3000 ms',
          'py_peak_ms': 53.97,
          'rs_peak_ms': 19.63,
          'speedup': '2.75x',
          'definitions': ['Definition 1 (Positional Base-B Polynomial Representation): Fix radix $B = 10^w$ '
                          '(specifically $w = 2$, $B = 100$). Partitioning $A, B \\in \\mathbb{Z}_{\\geq 0}$ (digit '
                          'lengths $D_A, D_B \\in [1, 40{,}000]$) from least significant digit into $w$-digit limbs '
                          'gives lengths $L_A = \\lceil D_A / w \\rceil$, $L_B = \\lceil D_B / w \\rceil$ and '
                          'polynomials $P_A(x) = \\sum_{i=0}^{L_A-1} a_i x^i$, $P_B(x) = \\sum_{j=0}^{L_B-1} b_j x^j$ '
                          '($a_i, b_j \\in \\{0, \\ldots, B-1\\}$) satisfying $P_A(B) = A$ and $P_B(B) = B$.',
                          'Definition 2 (NTT Convolution and Carry Normalization): Let $C(x) = P_A(x) P_B(x) = '
                          '\\sum_{k=0}^{L-1} c_k x^k \\in \\mathbb{Z}[x]$ with $L = L_A + L_B - 1$ and $c_k = '
                          '\\sum_{i+j=k} a_i b_j$. Choose $M = 2^{\\lceil \\log_2 L \\rceil}$, compute $\\tilde{c}_k = '
                          'c_k\\ \\mathrm{mod}\\ p$ via length-$M$ NTT over $\\mathbb{F}_p$ ($p = 998{,}244{,}353$, $g '
                          '= 3$), and define normalized base-$B$ limbs $d_k$ and carries $\\kappa_k$ recursively by '
                          '$\\kappa_0 = 0$, $s_k = \\tilde{c}_k + \\kappa_k$, $d_k = s_k\\ \\mathrm{mod}\\ B$, and '
                          '$\\kappa_{k+1} = \\lfloor s_k / B \\rfloor$ (with $\\tilde{c}_k = 0$ for $k \\geq L$) until '
                          '$\\kappa_K = 0$.'],
          'applications': ['Public-Key Cryptography: Modular exponentiation in multi-thousand-bit RSA, Diffie–Hellman, '
                           'and pairing-friendly curves (OpenSSL, GMP) relies on fast multi-precision products for '
                           'Montgomery and Barrett reduction.',
                           'High-Precision Constants: Record computations of pi, e, and zeta(3) to trillions of digits '
                           'combine Chudnovsky binary splitting with multi-million-digit NTT/FFT multiplication.',
                           'Computer Algebra & Computational Number Theory: Symbolic engines (FLINT, MPFR, '
                           'Mathematica) use Kronecker substitution into big-integer NTT multiplication, underpinning '
                           'ECPP primality proofs, GNFS factoring, and LLL lattice reduction.']},
 'FH19': {'id': 'FH19',
          'series': 'FFT',
          'difficulty': 'Hard',
          'title': 'Online Self-Convolution via CDQ Divide-and-Conquer and Generating-Function Lifting',
          'pdf_rel': 'solution/FFT/FH19_IEEE.pdf',
          'scale_constraint': '2 <= N <= 16,384, p = 998,244,353 = 119*2^23 + 1 (g = 3), g_1,...,g_{N-1} in F_p (g_0 = '
                              '0); 3500 ms',
          'py_peak_ms': 201.7,
          'rs_peak_ms': 17.53,
          'speedup': '11.50x',
          'definitions': ['Definition 1 (Causal Online Self-Convolution): Fix $p = 998{,}244{,}353$ ($g = 3$) and $2 '
                          '\\leq N \\leq 16{,}384$. Given $g_1, \\ldots, g_{N-1} \\in \\mathbb{F}_p$ (setting $g_0 = '
                          '0$), compute $f_0, \\ldots, f_{N-1} \\in \\mathbb{F}_p$ defined by $f_0 = 1$ and $f_i '
                          '\\equiv \\sum_{j=1}^i f_{i-j} g_j = \\sum_{k=0}^{i-1} f_k g_{i-k}\\ (\\mathrm{mod}\\ p)$ '
                          'for $1 \\leq i < N$.',
                          'Definition 2 (In-Order CDQ Operator): Initialize $f_0 = 1$ and $f_i = 0$ ($i \\geq 1$). For '
                          '$[\\ell, r)$ with $r - \\ell > 1$ and $m = \\lfloor (\\ell + r)/2 \\rfloor$, '
                          '$\\mathrm{Cdq}(\\ell, r)$ executes: (1) $\\mathrm{Cdq}(\\ell, m)$ to finalize '
                          '$f[\\ell..m)$; (2) NTT convolution of $A(x) = \\sum_{u=0}^{m-\\ell-1} f_{\\ell+u} x^u$ with '
                          '$B(x) = \\sum_{v=0}^{r-\\ell-1} g_v x^v$, adding $[x^{i-\\ell}](AB)\\ \\mathrm{mod}\\ p$ to '
                          '$f_i$ for $i \\in [m, r)$; and (3) $\\mathrm{Cdq}(m, r)$ to finalize $f[m..r)$.'],
          'applications': ['Combinatorial Generating-Function DP: Counts connected labeled graphs, rooted syntax '
                           'trees, and partitions obeying causal convolutions with nonlinear terms (e.g., f_i / i) '
                           'requiring CDQ+NTT.',
                           'Volterra Equations and Renewal Processes: Evaluates second-kind causal Volterra integral '
                           'equations and renewal-density recurrences in queueing theory and reliability directly as '
                           'online convolutions.',
                           'Zero-Latency Partitioned Audio & Relaxed ODE Solvers: Partitions room-acoustics impulse '
                           'responses into dyadic CDQ blocks for zero latency, and integrates implicit nonlinear ODEs '
                           'term-by-term in O(N log^2 N).']},
 'XH18': {'id': 'XH18',
          'series': 'FFT',
          'difficulty': 'Hard',
          'title': 'Fast Polynomial Euclidean Division and Remainder Over F_p[x] via Reciprocal Inversion and NTT',
          'pdf_rel': 'solution/FFT/XH18_IEEE.pdf',
          'scale_constraint': '1 <= M <= N <= 16,384, p = 998,244,353 = 119*2^23 + 1 (g = 3), b_{M-1} != 0 (mod p); '
                              '3000 ms',
          'py_peak_ms': 146.67,
          'rs_peak_ms': 10.75,
          'speedup': '13.65x',
          'definitions': ['Definition 1 (Polynomial Euclidean Division in F_p[x]): Let $p = 998{,}244{,}353$, $1 \\leq '
                          'M \\leq N \\leq 16{,}384$, $n = N - 1$, $m = M - 1$, and $L = N - M + 1 = n - m + 1$. Given '
                          '$A(x) = \\sum_{i=0}^n a_i x^i$ and $B(x) = \\sum_{j=0}^m b_j x^j$ in $\\mathbb{F}_p[x]$ '
                          'with $b_m \\neq 0\\ (\\mathrm{mod}\\ p)$ ($\\deg B = m$), find the unique polynomials $Q(x) '
                          '= \\sum_{i=0}^{n-m} q_i x^i$ ($\\deg Q \\leq n - m$) and $R(x) = \\sum_{j=0}^{m-1} r_j x^j$ '
                          '($\\deg R < m$, $R = 0$ if $m = 0$) satisfying $A(x) = Q(x) B(x) + R(x)$ in '
                          '$\\mathbb{F}_p[x]$.',
                          'Definition 2 (Degree-d Reciprocal Operator): For any polynomial $P(x) = \\sum_{i=0}^d p_i '
                          'x^i$ of formal length $d + 1$ ($\\deg P \\leq d$), its $d$-reversal (reciprocal polynomial) '
                          'is $P_d^R(x) = x^d P(x^{-1}) = \\sum_{i=0}^d p_{d-i} x^i \\in \\mathbb{F}_p[x]$.'],
          'applications': ['Reed–Solomon and BCH Error-Correcting Codes: Computes check symbols as R(x) = x^(2t) M(x) '
                           'mod G(x) and decodes syndromes in QR codes, RAID-6 storage, and deep-space telemetry.',
                           'Zero-Knowledge Proofs and KZG Commitments: Evaluates exact KZG opening quotients W(x) = '
                           '(P(x) - P(z)) / (x - z) in EIP-4844 and divides constraint polynomials by vanishing '
                           'polynomials Z_H(x) at degrees > 2^20 in PLONK/STARKs.',
                           'Multipoint Evaluation, Interpolation & Post-Quantum Cryptography: Drives O(N log^2 N) '
                           'subproduct-tree evaluation/interpolation and polynomial Barrett reduction via precomputed '
                           '(M^R)^(-1) in extension fields and cyclotomic ring-LWE.']}}
