"""10 cross-paper Proof Pillar nodes, directed dependency edges, and 4 guided tours for the Fourier & FFT map."""

from __future__ import annotations

FOURIER_PROOF_PILLARS: list[dict] = [
    {
        "id": "FPRF-ORTHO",
        "code": "FPRF · 01",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Easy",
        "layer": 0,
        "title": "Proof Pillar: Root-of-Unity Orthogonality & Exact Inversion",
        "label_short": "Proof: Root-of-Unity Orthogonality",
        "plain_summary": (
            "A single finite geometric sum $\\sum_{k=0}^{N-1} \\omega^{k(n-m)} = N\\delta_{n,m}$ collapses every cross-term "
            "to zero, proving DFT/IDFT inversion, Parseval's identity, DCT/DST orthonormality, and finite-field NTT inversion."
        ),
        "formal_statement_latex": (
            r"Let $\omega$ be a primitive $N$-th root of unity in $\mathbb{C}$ ($\omega = e^{-i 2\pi / N}$) or in a "
            r"finite field $\mathbb{F}_p$ ($N \mid p - 1$). Then for all $n, m \in \{0, \ldots, N - 1\}$, "
            r"$\sum_{k=0}^{N-1} \omega^{k(n - m)} = N \delta_{n, m}$, which implies "
            r"$\mathcal{F}_N^{-1} = \frac{1}{N} \mathcal{F}_N^*$ over $\mathbb{C}$ and "
            r"$(\mathrm{NTT}_N^{-1})_{n, k} = N^{-1} \omega^{-nk}$ over $\mathbb{F}_p$."
        ),
        "deep_explanation": (
            "Almost every identity in Fourier analysis rests on one astonishing cancellation law: "
            "equally spaced roots of unity around the unit circle—or in the multiplicative group $\\mathbb{F}_p^\\times$—balance to **exact zero** "
            "whenever their step exponent $d = n - m$ is not a multiple of $N$, and stack constructively to $N$ when $d \\equiv 0 \\pmod{N}$. "
            "Plug that single Kronecker delta $\\sum_{k=0}^{N-1} \\omega^{kd} = N\\delta_{d \\equiv 0}$ into a double sum and watch seven flagship results collapse on sight: "
            "exact DFT inversion, discrete Parseval AC energy (`FE01-T1`), mean-removal DC invariance (`FE14-T1`), period-folded single-bin reduction (`FE18-T1`), "
            "DCT-II and DST-II matrix orthonormality (`FM20-T1`, `XM17-T1`, `FH11-T1`), and exact prime-field NTT inversion (`FM02-T1`)."
        ),
        "proof_method": "Finite geometric series cancellation $\\sum_{k=0}^{N-1} \\zeta^k = (1 - \\zeta^N)/(1 - \\zeta)$",
        "proof_steps": [
            "Set $\\zeta = \\omega^{n - m}$ for indices $n, m \\in \\{0, \\ldots, N - 1\\}$; since $\\omega^N = 1$, we always have $\\zeta^N = (\\omega^N)^{n-m} = 1$.",
            "Diagonal case ($n = m$): $\\zeta = 1$, so every term in the sum equals $1$ and $\\sum_{k=0}^{N-1} \\zeta^k = N$.",
            "Off-diagonal case ($n \\neq m$): because $0 < |n - m| < N$ and $\\omega$ has exact multiplicative order $N$, $\\zeta \\neq 1$; thus $(1 - \\zeta)\\sum_{k=0}^{N-1} \\zeta^k = 1 - \\zeta^N = 0$, forcing $\\sum_{k=0}^{N-1} \\zeta^k = 0$.",
            "Matrix payoff: multiplying $(F_N^* F_N)_{m, n} = \\frac{1}{N} \\sum_{k=0}^{N-1} \\omega^{k(n - m)} = \\delta_{n, m}$ proves $F_N^* F_N = I_N$ over $\\mathbb{C}$ (and identical exact inversion via $N^{-1} \\bmod p$ over $\\mathbb{F}_p$). ∎",
        ],
        "key_example": (
            "At $N = 4$ with $\\omega = -i$, step $d = 1$ sums $1 - i - 1 + i = 0$ and step $d = 2$ sums $1 - 1 + 1 - 1 = 0$, "
            "while $d = 0$ sums $1 + 1 + 1 + 1 = 4$—and modulo $p = 998{,}244{,}353$ with $\\omega_4 = 911{,}660{,}635$, the exact same four powers cancel to $0 \\bmod p$!"
        ),
    },
    {
        "id": "FPRF-BUTTERFLY",
        "code": "FPRF · 02",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Medium",
        "layer": 0,
        "title": "Proof Pillar: Danielson–Lanczos Butterfly & Bit-Reversal Factorization",
        "label_short": "Proof: Butterfly & Bit-Reversal",
        "plain_summary": (
            "Splitting an $N$-point transform into even and odd sub-transforms shares every half-size value across "
            "opposing butterfly wings $E[k] \\pm W_N^k O[k]$, slashing complexity from $\\Theta(N^2)$ to $\\Theta(N \\log N)$."
        ),
        "formal_statement_latex": (
            r"For $N = 2^m$ ($m \ge 1$) and $0 \le k < N/2$, separating even ($n = 2r$) and odd ($n = 2r + 1$) indices yields "
            r"$X[k] = E[k] + W_N^k O[k]$ and $X[k + N/2] = E[k] - W_N^k O[k]$, where $E = \mathcal{F}_{N/2}(x_{\mathrm{even}})$ "
            r"and $O = \mathcal{F}_{N/2}(x_{\mathrm{odd}})$. Iterating $m = \log_2 N$ stages factors "
            r"$F_N = B_m B_{m-1} \cdots B_1 P_m$ with bit-reversal matrix $P_m$."
        ),
        "deep_explanation": (
            "Why does the Fast Fourier Transform run in $O(N \\log N)$ instead of $O(N^2)$? "
            "Because the $N$-th roots of unity satisfy two twin symmetries: **halving** ($W_N^{2r} = W_{N/2}^r$) and **negation** ($W_N^{k + N/2} = -W_N^k$). "
            "Separating even and odd samples computes both halves $X[k]$ and $X[k + N/2]$ from a single twiddle multiply $W_N^k O[k]$ plus one addition and one subtraction! "
            "Recursively applying that parity split routes sample $x_{\\mathrm{rev}_m(i)}$ to leaf $i$ (`FE02-T2`), enabling contiguous in-place radix-2 stages (`FE10-T1`, `FE10-T2`), "
            "radix-4 quarter-turn NTT passes (`FM02-T2`), bit-reversal-free DIF/DIT pairing (`XM18-T2`), Kronecker radix-4 FWHT (`FM08-T3`), AAN 8-point DCT butterflies (`FH11-T2`), and Yates subset butterflies (`FH14-T2`)."
        ),
        "proof_method": "Even/odd index parity split + halving/negation identities of $W_N$ + stage induction",
        "proof_steps": [
            "Partition the DFT sum into even indices $n = 2r$ and odd indices $n = 2r + 1$ ($0 \\le r < N/2$): $X[k] = \\sum_{r=0}^{N/2-1} x_{2r} W_N^{2rk} + W_N^k \\sum_{r=0}^{N/2-1} x_{2r+1} W_N^{2rk}$.",
            "Apply the halving identity $W_N^{2rk} = W_{N/2}^{rk}$ to recognize both sub-sums as $(N/2)$-point transforms $E[k]$ and $O[k]$ that are $(N/2)$-periodic in $k$.",
            "Evaluate at $k + N/2$ using $(N/2)$-periodicity and half-turn negation $W_N^{k + N/2} = -W_N^k$: $X[k + N/2] = E[k] - W_N^k O[k]$, pairing $(X[k], X[k + N/2])$ in a single in-place butterfly.",
            "Induct across $m = \\log_2 N$ stages: each stage executes $N/2$ disjoint butterflies (or $N/4$ radix-4 butterflies with $W_4 = -i$ or $j_{\\mathrm{NTT}}$), giving exactly $\\frac{N}{2} \\log_2 N$ multiplies and bit-reversed leaf order $P_m$. ∎",
        ],
        "key_example": (
            "At $N = 1{,}024$, a direct DFT performs $1{,}048{,}576$ complex multiplies, whereas $10$ butterfly stages need "
            "only $\\frac{1024}{2} \\cdot 10 = 5{,}120$—a $204.8\\times$ algebraic reduction with exact mathematical equivalence."
        ),
    },
    {
        "id": "FPRF-CONV",
        "code": "FPRF · 03",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Medium",
        "layer": 0,
        "title": "Proof Pillar: Convolution–Multiplication Duality & Alias-Free Padding",
        "label_short": "Proof: Convolution & Zero-Padding",
        "plain_summary": (
            "The DFT and NTT turn $O(N^2)$ cyclic convolution into $O(N)$ pointwise spectral multiplication, and zero-padding "
            "to $M \\ge L_1 + L_2 - 1$ eliminates modular wrap-around to recover exact linear convolution."
        ),
        "formal_statement_latex": (
            r"For $a, b$ of length $M$ with cyclic convolution $(a *_M b)[n] = \sum_{j=0}^{M-1} a[j]\, b[(n - j)\bmod M]$, "
            r"$\mathcal{F}_M(a *_M b)[k] = \mathcal{F}_M(a)[k] \cdot \mathcal{F}_M(b)[k]$ for every $k \in \{0, \ldots, M-1\}$. "
            r"If $\mathrm{supp}(a) \subseteq [0, L_1 - 1]$ and $\mathrm{supp}(b) \subseteq [0, L_2 - 1]$, then "
            r"$(a *_M b)[n] = (a *_{\mathrm{lin}} b)[n]$ for all $n$ if and only if $M \ge L_1 + L_2 - 1$."
        ),
        "deep_explanation": (
            "Convolution—sliding one reversed signal or polynomial across another—is the workhorse of signal processing and computer algebra, "
            "yet direct evaluation costs $\\Theta(L_1 L_2)$ operations. "
            "In the frequency domain, modular index shifts turn into pure multiplicative factors $\\omega^{kj}$, separating the coupled double sum into two independent transforms multiplied bin by bin! "
            "Because finite-length DFTs operate on $\\mathbb{Z}_M$, tail indices $n \\ge M$ wrap onto $n - M$ (`FE06-T1`); zero-padding past $L_1 + L_2 - 1$ opens an alias-free runway that powers "
            "FIR/polynomial rings (`FE09-T1`), Wiener–Khinchin autocorrelation (`FE16-T2`, `FM16-T1`), two-FFT complex squaring (`FM01-T1`, `FM06-T1`), "
            "Hann 3-point spectral stencils (`FM03-T1`), wildcard string matching (`FM14-T2`), 2D image registration (`FH02-T2`), circular DNA alignment (`FH09-T1`), and base-100 big-integer multiplication (`FH17-T1`)."
        ),
        "proof_method": "Modular index substitution $r = (n - j) \\bmod M$ + wrap-around support disjointness",
        "proof_steps": [
            "Write the $k$-th DFT bin of the cyclic convolution: $\\mathcal{F}_M(a *_M b)[k] = \\sum_{n=0}^{M-1} \\sum_{j=0}^{M-1} a[j] b[(n-j)\\bmod M] W_M^{kn}$.",
            "Exchange finite sums and substitute $r = (n - j) \\bmod M$, so $n \\equiv j + r \\pmod{M}$ and $W_M^{kn} = W_M^{kj} W_M^{kr}$ by $M$-periodicity of $W_M$.",
            "Factor the decoupled sums: $\\left(\\sum_{j=0}^{M-1} a[j] W_M^{kj}\\right) \\left(\\sum_{r=0}^{M-1} b[r] W_M^{kr}\\right) = A[k] B[k]$, and apply exact inversion (FPRF-ORTHO) to recover $a *_M b$.",
            "Wrap-around check: the linear product has support $[0, L_1 + L_2 - 2]$; every aliased term $(a *_{\\mathrm{lin}} b)[n + M]$ vanishes identically for all inputs if and only if $M > L_1 + L_2 - 2$, i.e., $M \\ge L_1 + L_2 - 1$. ∎",
        ],
        "key_example": (
            "Convolving $(1, 2, 1)$ ($L_1 = 3$) with $(1, 1)$ ($L_2 = 2$) yields linear output $(1, 3, 3, 1)$ of length $4 = 3 + 2 - 1$: "
            "at $M = 4$ cyclic and linear outputs match identically, whereas at $M = 3$ the tail $1$ wraps onto bin $0$ to produce corrupted $(2, 3, 3)$."
        ),
    },
    {
        "id": "FPRF-HERMITIAN",
        "code": "FPRF · 04",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Easy",
        "layer": 0,
        "title": "Proof Pillar: Hermitian Conjugate Symmetry & Dual-Real / Half-Size Packing",
        "label_short": "Proof: Hermitian Symmetry & Packing",
        "plain_summary": (
            "Real-valued signals satisfy $X[N - k] = \\overline{X[k]}$, conserving $N$ real degrees of freedom and letting "
            "dual-real ($a + ib$) and half-size ($x_{2j} + ix_{2j+1}$) packing cut FFT work in half."
        ),
        "formal_statement_latex": (
            r"$x \in \mathbb{R}^N \iff X[(N - k) \bmod N] = \overline{X[k]}$ for all $k \in \mathbb{Z}_N$. "
            r"Consequently, for real $a, b \in \mathbb{R}^N$ packed as $z = a + ib$ with $Z = \mathcal{F}_N(z)$, "
            r"$A[k] = \frac{Z[k] + \overline{Z[N-k]}}{2}$ and $B[k] = \frac{Z[k] - \overline{Z[N-k]}}{2i}$; "
            r"packing even/odd samples $u_j = x_{2j} + ix_{2j+1}$ extracts all $H = N/2 + 1$ bins of $X$ from one $(N/2)$-point FFT."
        ),
        "deep_explanation": (
            "Real-world measurements—audio waveforms, power-grid voltages, seismic traces, DNA indicators, grayscale images—have zero imaginary part, "
            "so feeding them into a full complex $N$-point FFT wastes half its bandwidth! "
            "Hermitian conjugate symmetry (`FE11-T1`, `FE11-T2`) locks the upper spectrum to the conjugate mirror of the lower spectrum, leaving exactly $N$ real degrees of freedom. "
            "Two algebraic packing tricks exploit that exact symmetry to slice FLOP counts in half across eleven papers: "
            "**dual-real packing** ($z = a + ib$) transforms two signals in one FFT for 2D registration (`FH02-T3`), spectral deconvolution (`FH07-T2`), DNA rotation (`FH09-L1`), and half-sample delay (`XH17-T2`); "
            "while **half-size even/odd packing** ($u_j = x_{2j} + i x_{2j+1}$) runs a single $(N/2)$-point complex FFT/IRFFT for carrier search (`FE14-T2`), Hann windowing (`FM03-L1`), STFT (`FM09-T1`), bandpass filtering (`FM12-T3`), and real cepstra (`FH15-T3`)."
        ),
        "proof_method": "Complex conjugation of DFT kernel $\\overline{W_N^{kn}} = W_N^{(N-k)n}$ + even/odd separation",
        "proof_steps": [
            "Conjugate the forward DFT for real $x_n = \\overline{x_n}$: $\\overline{X[k]} = \\sum_{n=0}^{N-1} x_n \\overline{W_N^{kn}} = \\sum_{n=0}^{N-1} x_n W_N^{(N-k)n} = X[(N-k)\\bmod N]$; conversely, conjugating the IDFT proves real output.",
            "Boundary reality: setting $k = 0$ (and $k = N/2$ for even $N$) forces $X[k] = \\overline{X[k]} \\in \\mathbb{R}$, leaving $2$ real endpoints plus $N/2 - 1$ complex pairs = $N$ real degrees of freedom.",
            "Dual-real unpacking: for $z = a + ib$, linearity gives $Z[k] = A[k] + iB[k]$ while Hermitian symmetry of $A$ and $B$ yields $\\overline{Z[N-k]} = A[k] - iB[k]$; adding and subtracting isolates $A[k]$ and $B[k]$ exactly.",
            "Half-size real FFT: packing $u_j = x_{2j} + i x_{2j+1}$ ($0 \\le j < M = N/2$) separates $E[k]$ and $O[k]$ from $U[k]$ and $\\overline{U[M-k]}$ via Step 3, then one radix-2 butterfly $X[k] = E[k] + W_N^k O[k]$ yields the full half-spectrum in one $M$-point FFT. ∎",
        ],
        "key_example": (
            "On an $N = 8{,}192$ real bandpass signal (`FM12-T3`), dual half-size packing runs a single $4{,}096$-point forward FFT "
            "and a single $4{,}096$-point inverse FFT—cutting complex butterflies by $50\\%$ with zero algebraic approximation."
        ),
    },
    {
        "id": "FPRF-PARSEVAL",
        "code": "FPRF · 05",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Medium",
        "layer": 0,
        "title": "Proof Pillar: Parseval Energy Conservation & Schatzman–IEEE-754 Error Bounds",
        "label_short": "Proof: Parseval & Numerical Bounds",
        "plain_summary": (
            "Unitary Parseval energy conservation pairs with Cauchy–Schwarz and Schatzman's FFT error bound to prove when "
            "`binary64` rounds to exact integers—and when exact 64/128-bit or Kronecker integer arithmetic is mandatory."
        ),
        "formal_statement_latex": (
            r"Unitary conservation $\|X\|_2^2 = N \|x\|_2^2$ guarantees non-expansive spectral filtering and couples with "
            r"Schatzman's $\ell_2$ FFT roundoff bound $\|\hat{X} - X\|_2 \le c\, u \sqrt{\log_2 N}\,\|X\|_2$ ($u = 2^{-53}$) "
            r"and Cauchy–Schwarz $\|\hat{c} - c\|_\infty \le \frac{1}{N}\|\hat{C} - C\|_1$ to certify $|\hat{c}_n - c_n| < \frac{1}{2}$ "
            r"(exact rounding) or prove overflow beyond $2^{53}$ requiring exact `i128` / Kronecker packing."
        ),
        "deep_explanation": (
            "Knowing a formula holds over $\\mathbb{C}$ is only half the battle—real IEEE DSP pipelines run in finite 53-bit `binary64` or 64-bit integer hardware! "
            "Parseval's theorem (`FE01-T1`, `FE01-T2`) says the DFT preserves Euclidean energy rigidly: noise injected in the frequency domain cannot blow up uncontrollably upon inversion (`FM12-T2`, `XE18-T1`). "
            "Coupling Parseval with Cauchy–Schwarz and Schatzman's $\\ell_2$ FFT backward-error bound delivers hard numerical certificates: "
            "proving two-FFT squaring stays within $3.27 \\times 10^{-4}$ of exact integers (`FM01-T2`) and deconvolution within $10^{-3}$ (`FH07-C1`), "
            "while exposing exact dynamic-range thresholds past $2^{53}$ where `binary64` fails silently (`XE17-T3`, `XE18-T2`) and motivating carry-free 64-bit / base-$2^{36}$ Kronecker packing (`FE09-T2`, `FM01-T3`, `FM16-L1`)."
        ),
        "proof_method": "Unitary $\\ell_2$ invariance + Cauchy–Schwarz + Schatzman backward roundoff & radix carry bounds",
        "proof_steps": [
            "Energy conservation: since $F_N^* F_N = I_N$ (FPRF-ORTHO), $\\sum_{k=0}^{N-1} |X[k]|^2 = N \\sum_{n=0}^{N-1} |x_n|^2$, preserving Euclidean norms up to the fixed factor $\\sqrt{N}$.",
            "Pointwise spectral perturbation: any spectral error $\\Delta C$ maps through the inverse DFT into time-domain error bounded via Cauchy–Schwarz by $|\\Delta c_n| \\le \\frac{1}{N} \\sum_k |\\Delta C[k]| \\le \\frac{1}{\\sqrt{N}} \\|\\Delta C\\|_2$.",
            "Floating-point exactness certificate: substituting Schatzman's radix-2 bound $\\|\\Delta X\\|_2 \\le c\\,u\\sqrt{\\log_2 N}\\|X\\|_2$ ($u = 2^{-53}$) certifies $\\max_n |\\hat{c}_n - c_n| \\ll 0.5$, proving `round` recovers every integer identically.",
            "Integer overflow & Kronecker alternative: when dynamic ranges surpass $2^{53}$ (`XE17-T3`, `XE18-T2`), triangle-inequality bounds $\\max |c_n| < B/2$ guarantee carry-free extraction from base-$B$ integer packing or exact `i64`/`i128` arithmetic. ∎",
        ],
        "key_example": (
            "In `XE18-T2`, spectral product energy hits $1.327 \\times 10^{18}$—$147\\times$ beyond `binary64`'s exact integer limit $2^{53}$—"
            "whereas in `FM01-T2`, Parseval + Schatzman certifies `binary64` convolution error $< 3.27 \\times 10^{-4} \\ll 0.5$."
        ),
    },
    {
        "id": "FPRF-NTT",
        "code": "FPRF · 06",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Medium",
        "layer": 0,
        "title": "Proof Pillar: Finite-Field Primitive Roots & CRT Quotient-Ring Isomorphism",
        "label_short": "Proof: Finite-Field NTT & CRT",
        "plain_summary": (
            "In a Proth prime field $\\mathbb{F}_p$ ($p = c\\cdot 2^k + 1$), $x^N - 1$ splits completely into linear factors, "
            "making the NTT a Chinese Remainder Theorem ring isomorphism with zero rounding error."
        ),
        "formal_statement_latex": (
            r"For prime $p = c \cdot 2^k + 1$ with primitive root $g$ (e.g. $p = 998{,}244{,}353 = 119 \cdot 2^{23} + 1$, $g = 3$) "
            r"and $N = 2^m \le 2^k$, $\omega = g^{(p-1)/N} \bmod p$ has exact multiplicative order $N$, so "
            r"$x^N - 1 = \prod_{j=0}^{N-1}(x - \omega^j)$ in $\mathbb{F}_p[x]$ and the Chinese Remainder Theorem gives the "
            r"exact ring isomorphism $\mathbb{F}_p[x]/(x^N - 1) \cong \prod_{j=0}^{N-1} \mathbb{F}_p[x]/(x - \omega^j) \cong \mathbb{F}_p^N$."
        ),
        "deep_explanation": (
            "What if your convolution coefficients are exact integers and you refuse to accept even $10^{-16}$ of floating-point drift? "
            "Replace the complex circle $\\mathbb{C}$ with a **Proth prime field** $\\mathbb{F}_p$ whose multiplicative group $\\mathbb{F}_p^\\times$ is cyclic of order $p - 1 = c \\cdot 2^k$! "
            "Proth's criterion and prime-divisor order checks certify $p = 998{,}244{,}353$ with primitive root $g = 3$ (`FM02-L1`), supplying exact $2^m$-th roots up to $N = 2^{23}$. "
            "Because the $N$ powers $1, \\omega, \\ldots, \\omega^{N-1}$ are pairwise distinct roots of $x^N - 1$, the ideals $(x - \\omega^j)$ are pairwise coprime and the **Chinese Remainder Theorem** (`XM18-T1`) proves that evaluating a polynomial at all $\\omega^j$ turns cyclic polynomial multiplication modulo $x^N - 1$ into exact coordinatewise multiplication in $\\mathbb{F}_p^N$—anchoring wildcard NTT matching (`FM14-T2`), base-100 big-integer multiplication (`FH17-T1`), and causal CDQ accumulation (`FH19-T1`)."
        ),
        "proof_method": "Cyclic group order in $\\mathbb{F}_p^\\times$ + linear splitting of $x^N - 1$ + Chinese Remainder Theorem",
        "proof_steps": [
            "Verify $p = c \\cdot 2^k + 1$ is prime and $g^{(p-1)/q} \\not\\equiv 1 \\pmod{p}$ for every prime divisor $q \\mid (p - 1)$, proving $\\mathrm{ord}_p(g) = p - 1$ (`FM02-L1`).",
            "Define $\\omega = g^{(p-1)/N} \\bmod p$ for $N = 2^m \\le 2^k$; then $\\omega^N \\equiv 1$ while $\\omega^{N/2} \\equiv -1 \\not\\equiv 1 \\pmod{p}$, guaranteeing $\\omega$ has exact order $N$ and all $N$ powers $\\omega^j$ are distinct.",
            "Factor $x^N - 1 = \\prod_{j=0}^{N-1} (x - \\omega^j)$ over $\\mathbb{F}_p[x]$; since the factors are distinct monic linears, the ideals $(x - \\omega^j)$ are pairwise coprime.",
            "Apply the Chinese Remainder Theorem: the evaluation map $A(x) \\mapsto (A(1), A(\\omega), \\ldots, A(\\omega^{N-1}))$ is a ring isomorphism $\\mathbb{F}_p[x]/(x^N - 1) \\xrightarrow{\\sim} \\mathbb{F}_p^N$, making exact integer convolution wrap-free whenever all true coefficients lie in $[0, p - 1]$. ∎",
        ],
        "key_example": (
            "For $p = 998{,}244{,}353 = 119 \\cdot 2^{23} + 1$, $g = 3$ yields the quarter-turn root $j_{\\mathrm{NTT}} = 3^{(p-1)/4} \\equiv 911{,}660{,}635 \\pmod{p}$ "
            "satisfying $j_{\\mathrm{NTT}}^2 \\equiv -1 \\pmod{p}$, powering exact radix-4 butterflies with zero floating-point error."
        ),
    },
    {
        "id": "FPRF-CHIRP",
        "code": "FPRF · 07",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Hard",
        "layer": 0,
        "title": "Proof Pillar: Bluestein Completing-the-Square Chirp Factorization",
        "label_short": "Proof: Bluestein Chirp Identity",
        "plain_summary": (
            "Completing the square $kn = \\frac{1}{2}(k^2 + n^2 - (k - n)^2)$ converts any arbitrary-length $N$-point DFT "
            "(even huge primes!) into a single power-of-two FFT convolution in universal $O(N \\log N)$ time."
        ),
        "formal_statement_latex": (
            r"Using the bilinear identity $2kn = k^2 + n^2 - (k - n)^2$ and quadratic chirp $w_m = e^{+i\pi m^2 / N}$, "
            r"every arbitrary-length DFT factors identically as "
            r"$X[k] = \overline{w_k} \sum_{n=0}^{N-1} \left(x_n \overline{w_n}\right) w_{k - n}$ ($0 \le k < N$). "
            r"Embedding this linear convolution inside any power-of-two $M \ge 2N - 1$ (or $M \ge N + \lfloor N/2 \rfloor$ for real half-spectra) "
            r"computes $X$ in universal $O(N \log N)$ time."
        ),
        "deep_explanation": (
            "Cooley–Tukey butterflies need $N$ to factor into small radices—so what happens when $N = 9{,}973$ is a large prime or a cycle-locked hardware frame? "
            "Leo Bluestein noticed a single high-school algebra gem: replace the product $kn$ in the Fourier exponent with $\\frac{1}{2}(k^2 + n^2 - (k - n)^2)$! "
            "Instantly the $n^2$ term attaches to the input $x_n$, the $k^2$ term factors outside the sum, and the remaining $(k - n)^2$ term depends **only on the difference $k - n$**—meaning the arbitrary-length DFT has transformed into a **linear convolution**! "
            "Evaluating that convolution with a standard power-of-two FFT gives universal $O(N \\log N)$ speed across prime-length spectrum analysis (`FH01-T1`, `FH01-L1`), "
            "dominant non-DC carrier detection (`FE14-T3`), and arbitrary-length Makhoul DCT-II / DST-II transforms (`FM20-T2`, `XM17-T2`)."
        ),
        "proof_method": "Completing the square in the exponent + modular phase reduction $m^2 \\bmod 2N$",
        "proof_steps": [
            "Substitute $kn = \\frac{1}{2}(k^2 + n^2 - (k - n)^2)$ into the DFT exponent $-\\frac{i 2\\pi k n}{N} = -\\frac{i\\pi k^2}{N} - \\frac{i\\pi n^2}{N} + \\frac{i\\pi (k - n)^2}{N}$.",
            "Define the unit-modulus chirp $w_m = e^{+i\\pi m^2 / N}$ ($\\overline{w_m} = e^{-i\\pi m^2 / N}$) and factor $\\overline{w_k}$ outside the sum: $X[k] = \\overline{w_k} \\sum_{n=0}^{N-1} (x_n \\overline{w_n}) w_{k - n}$.",
            "Reduce quadratic exponents modulo $2N$ via $e^{i\\pi m^2 / N} = e^{i\\pi (m^2 \\bmod 2N) / N}$ to prevent floating-point range loss, and note $w_{N - m} = (-1)^N w_m$ halves chirp table generation (`FH01-L1`).",
            "Pad $a[n] = x_n \\overline{w_n}$ ($0 \\le n < N$) and wrap the chirp kernel $b[j] = w_j$ ($0 \\le j \\le K$) and $b[M - j] = w_j$ ($1 \\le j < N$) into a power of two $M \\ge N + K$ (with $K = N - 1$, or $K = \\lfloor N/2 \\rfloor$ for real half-spectra), yielding $X[k] = \\overline{w_k} (a *_M b)[k]$ in $O(N \\log N)$ time. ∎",
        ],
        "key_example": (
            "For prime $N = 9{,}973$ (`FH01`), standard radix-2 FFT cannot factor $N$ at all, yet Bluestein embeds the half-spectrum "
            "chirp convolution inside $M = 16{,}384 = 2^{14}$ ($> 9{,}973 + 4{,}986$), executing in milliseconds instead of $99.5$ million direct flops."
        ),
    },
    {
        "id": "FPRF-EIGEN",
        "code": "FPRF · 08",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Hard",
        "layer": 0,
        "title": "Proof Pillar: Spectral Diagonalization of Operators, Groups & Posets",
        "label_short": "Proof: Operator & Group Eigenbases",
        "plain_summary": (
            "DFT, DCT-II, DST-II, Walsh–Hadamard, and ranked Zeta/Möbius transforms are all exact eigenbases diagonalizing "
            "circulant shifts, boundary Laplacians, Boolean XOR groups, and subset-union lattices."
        ),
        "formal_statement_latex": (
            r"Structured linear operators diagonalize in their native harmonic bases: "
            r"circulants $C_h = F_N^* \mathrm{diag}(H) F_N$ over $\mathbb{Z}_N$; "
            r"Neumann and Dirichlet Laplacians $L_{\mathrm{N}} = C^\top \Lambda_{\mathrm{N}} C$ and $L_{\mathrm{D}} = S^\top \Lambda_{\mathrm{D}} S$; "
            r"Boolean XOR convolution $\widehat{f \oplus g} = \hat{f} \odot \hat{g}$ via characters $\chi_u(x) = (-1)^{\langle u, x \rangle}$; "
            r"and subset union via Zeta/Möbius inversion $(\mathcal{Z} f)(S) = \sum_{T \subseteq S} f(T)$."
        ),
        "deep_explanation": (
            "Step back across the entire Fourier & FFT canvas and one unifying structural theme illuminates every seemingly separate transform: "
            "**every fast transform diagonalizes the natural symmetry operator of its domain!** "
            "Cyclic shifts $S_d$ and circulant convolutions $C_h$ share the complex exponential eigenbasis (`FE16-T1`, `FH07-T1`, `FM12-T1`, `FH02-T1`); "
            "imposing even or odd half-sample boundary reflections shifts the discrete Laplacian's eigenbasis from DFT to **DCT-II** (Neumann, asymptotically KLT-optimal, `FM20-T3`) or **DST-II** (staggered Dirichlet, `XM17-T3`); "
            "replacing the cyclic group $\\mathbb{Z}_N$ with the Boolean hypercube $\\mathbb{Z}_2^k$ replaces roots of unity with parity characters $(-1)^{\\langle u, x \\rangle}$ in the **Walsh–Hadamard Transform** (`FM08-T1`, `FM08-T2`); "
            "and replacing groups with the subset lattice $(2^{[n]}, \\subseteq)$ yields the **ranked Zeta/Möbius transform** (`FH14-T1`) for disjoint subset convolution!"
        ),
        "proof_method": "Eigenvector verification $A v_k = \\lambda_k v_k$ + character homomorphisms + incidence-algebra inversion",
        "proof_steps": [
            "Cyclic group $\\mathbb{Z}_N$: applying a circular shift to $v_k[n] = W_N^{-kn}$ gives $(S_d v_k)[n] = W_N^{kd} v_k[n]$, so every circulant $C_h = \\sum_d h_d S_d$ diagonalizes as $F_N^* \\mathrm{diag}(H) F_N$ with eigenvalues $H[k]$.",
            "Boundary-value Laplacians: enforcing even reflection $u_{-1} = u_0$ or odd reflection $u_{-1} = -u_0$ on the second-difference operator $L$ yields exact cosine/sine eigenvectors with eigenvalues $2 - 2\\cos(\\pi k / N)$ (DCT-II) and $2 - 2\\cos(\\pi(k+1)/N)$ (DST-II).",
            "Boolean group $\\mathbb{Z}_2^k$: parity characters $\\chi_u(x) = (-1)^{\\mathrm{pop}(u \\wedge x)}$ satisfy $\\chi_u(x \\oplus y) = \\chi_u(x)\\chi_u(y)$ and $H_k^2 = 2^k I$, diagonalizing bitwise XOR convolution into pointwise products (`FM08-T1`, `FM08-T2`).",
            "Subset poset $(2^{[n]}, \\subseteq)$: the Zeta matrix $Z_{S, T} = [T \\subseteq S]$ is upper-triangular with exact Möbius inverse $\\mu(T, S) = (-1)^{|S \\setminus T|}$, converting OR convolution to pointwise multiplication and enforcing disjointness via cardinality stratification (`FH14-T1`). ∎",
        ],
        "key_example": (
            "Inverting an $8{,}192 \\times 8{,}192$ dense linear system normally takes $\\sim 5.5 \\times 10^{11}$ ops ($O(N^3)$), "
            "yet recognizing circulant structure diagonalizes it via `FH07-T1` into $8{,}192$ scalar divisions $Y[k] / H[k]$—and the same eigenbasis principle drops subset convolution from $3^n$ to $n^2 2^n$ (`FH14`)!"
        ),
    },
    {
        "id": "FPRF-NEWTON",
        "code": "FPRF · 09",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Hard",
        "layer": 0,
        "title": "Proof Pillar: Quadratic Hensel–Newton Lifting & Formal Power Series",
        "label_short": "Proof: Newton–Hensel Series Lifting",
        "plain_summary": (
            "Newton iteration $B_{2k} \\equiv B_k(2 - A B_k) \\pmod{x^{2k}}$ squares the residual error every round, "
            "inverting formal power series in $O(N \\log N)$ time to unlock fast polynomial division and CDQ collapse."
        ),
        "formal_statement_latex": (
            r"Over $\mathbb{F}_p[[x]]$, $A(x)$ is invertible modulo $x^N$ iff $A(0) \neq 0$. "
            r"Starting from $B_1 = A(0)^{-1} \bmod p$, the Hensel–Newton lift "
            r"$B_{2k} \equiv B_k(2 - A B_k) \pmod{x^{2k}}$ satisfies $1 - A B_{2k} = (1 - A B_k)^2 \equiv 0 \pmod{x^{2k}}$, "
            r"converging in $\lceil \log_2 N \rceil$ rounds with total NTT cost $\sum_{j=0}^{\lceil \log_2 N \rceil} O(2^j \log 2^j) = O(N \log N)$."
        ),
        "deep_explanation": (
            "How do you divide two degree-$10^5$ polynomials or solve a linear causal recurrence without paying $O(N^2)$ long-division steps? "
            "Lift **Newton's root-finding method** from real calculus into the $x$-adic formal power series ring $\\mathbb{F}_p[[x]]$! "
            "Because the error residual $R_k = 1 - A B_k$ is divisible by $x^k$, squaring it gives $R_k^2 \\equiv 0 \\pmod{x^{2k}}$—doubling the number of exact coefficients at **every single step** (`FH04-T1`, `FH04-T2`)! "
            "Since doubling sizes $1, 2, 4, \\ldots, N$ form a geometric series dominated by its final term, total runtime matches a single $O(N \\log N)$ NTT (`FH04-T3`). "
            "Reversing coefficients turns Euclidean polynomial division into one reciprocal multiply (`XH18-T1`, `XH18-T2`), and writing a causal self-convolution as $F(x) = (1 - G(x))^{-1} \\bmod x^N$ slashes $O(N \\log^2 N)$ CDQ down to $O(N \\log N)$ (`FH19-C1`)!"
        ),
        "proof_method": "$x$-adic quadratic residual squaring + geometric-series work summation + reciprocal reversal",
        "proof_steps": [
            "Existence & uniqueness: setting $b_0 = a_0^{-1} \\bmod p$ ($a_0 \\neq 0$) and solving $a_0 b_m = -\\sum_{j=1}^m a_j b_{m-j}$ inductively constructs the unique inverse $B(x) \\bmod x^N$ (`FH04-T1`).",
            "Quadratic Hensel lift: if $A B_k \\equiv 1 \\pmod{x^k}$, write $1 - A B_k = x^k E(x)$; squaring gives $1 - 2 A B_k + A^2 B_k^2 = x^{2k} E(x)^2 \\equiv 0 \\pmod{x^{2k}}$, so $B_{2k} \\equiv B_k(2 - A B_k) \\pmod{x^{2k}}$ doubles precision (`FH04-T2`).",
            "Geometric complexity: because step $k$ uses a length-$2k$ NTT of cost $C \\cdot 2k \\log_2(2k)$, summing over $k = 1, 2, 4, \\ldots, N/2$ is bounded by $2C \\cdot N \\log_2 N = O(N \\log N)$ (`FH04-T3`).",
            "Algebraic reductions: reversing $A = Q B + R$ gives $A^{\\mathrm{rev}} \\equiv Q^{\\mathrm{rev}} B^{\\mathrm{rev}} \\pmod{x^{n-m+1}}$ so $Q^{\\mathrm{rev}}$ follows from one Newton inverse (`XH18-T1`), while linear CDQ collapses to $F = (1 - G)^{-1} \\bmod x^N$ (`FH19-C1`). ∎",
        ],
        "key_example": (
            "Inverting a degree-$65{,}535$ polynomial takes only $16$ Newton doublings—and $50\\%$ of the entire runtime lives in the very last $k = 32{,}768 \\to 65{,}536$ NTT step!"
        ),
    },
    {
        "id": "FPRF-PHASE",
        "code": "FPRF · 10",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Medium",
        "layer": 0,
        "title": "Proof Pillar: Phase Modulation, Aliasing Folding & Homomorphic Cepstrum",
        "label_short": "Proof: Phase Shift, Aliasing & Cepstrum",
        "plain_summary": (
            "Discrete phase wrapping governs Nyquist aliasing, cosine window cancellation, Heisenberg–Gabor resolution, "
            "homomorphic log-spectrum echo separation, and continuous sub-sample delay estimation."
        ),
        "formal_statement_latex": (
            r"Uniform sampling wraps frequency onto $[0, f_s/2]$ via $\mathcal{A}_{f_s}(f) = \min(f \bmod f_s,\, f_s - (f \bmod f_s))$; "
            r"a fractional shift $\delta$ multiplies bin $k$ by $e^{-i 2\pi k \delta / N}$; "
            r"Hann modulation $w[n] = \frac{1}{2}(1 - \cos(2\pi n/N))$ yields $O(|\nu|^{-3})$ sidelobe roll-off; "
            r"and log-power cepstra expand $\ln|1 + \alpha e^{-i 2\pi k d / N}|^2 = 2 \sum_{r=1}^\infty \frac{(-1)^{r-1} \alpha^r}{r} \cos(2\pi r k d / N)$."
        ),
        "deep_explanation": (
            "While magnitude spectra tell you **how much** energy lives at each frequency, **phase** encodes timing, alignment, echoes, and spectral leakage! "
            "Four fundamental phase mechanisms connect our Fourier signal-processing papers: "
            "(1) discrete sampling identifies frequencies modulo $f_s$ and reflects negative cosines across $f_s/2$ into the Nyquist triangle wave (`FE05-T1`, `FE05-T2`), while a single-pole phase resonator computes exact bin power via Goertzel's recurrence (`FE18-T2`); "
            "(2) multiplying by a cosine window splits Dirichlet tails into cancelling shifted lobes ($O(|\\nu|^{-3})$ roll-off, `FM03-T2`) while balancing time-frequency spread under the Heisenberg–Gabor bound and 50% overlap COLA (`FM09-T2`); "
            "(3) taking the logarithm of a power spectrum homomorphically turns multiplicative comb-filter echo interference into an alternating rahmonic cosine train peaking at delay $q = d$ (`FH15-T1`, `FH15-T2`); and "
            "(4) continuous linear phase ramps $e^{-i 2\\pi k \\delta / N}$ resolve fractional sub-sample shifts $\\delta \\in [0, N)$ via safeguarded secant refinement (`XH17-T1`, `XH17-T3`)."
        ),
        "proof_method": "Trigonometric phase periodicity, Maclaurin log-expansion, and continuous Fourier interpolation",
        "proof_steps": [
            "Aliasing & modulation: $2\\pi$-periodicity and evenness of $\\cos(\\theta)$ identify $f$ with $|f - m f_s|$, folding every tone uniquely onto $[0, f_s/2]$, while $\\cos(2\\pi n/N) = \\frac{1}{2}(W_N^{-n} + W_N^n)$ cancels $O(|\\nu|^{-1})$ Dirichlet tails down to $O(|\\nu|^{-3})$ (`FE05-T1`, `FM03-T2`).",
            "Time-frequency uncertainty: applying Plancherel's identity, integration by parts, and Cauchy–Schwarz bounds joint spread $\\Delta t \\cdot \\Delta f$, while half-shifted Hann cosines cancel identically for 50% COLA (`FM09-T2`).",
            "Homomorphic echo separation: for $y[n] = x[n] + \\alpha x[(n - d)\\bmod N]$ ($|\\alpha| < 1$), $|Y[k]|^2 = |X[k]|^2 |1 + \\alpha W_N^{kd}|^2$; applying $\\ln(1 + z) = \\sum_{r=1}^\\infty (-1)^{r-1} z^r / r$ converts the echo into additive cosines whose IDFT spikes positively at $q = d$ (`FH15-T1`, `FH15-T2`).",
            "Sub-sample delay interpolation: a bandlimited shift $\\delta$ scales $C[k] = \\overline{X[k]} Y[k] = |X[k]|^2 e^{-i 2\\pi k \\delta / N}$, so continuous $R(\\tau) = \\sum_k |X[k]|^2 \\cos(2\\pi k(\\tau - \\delta)/N)$ peaks uniquely at $\\tau = \\delta$ when active frequencies are coprime with $N$ (`XH17-T1`). ∎",
        ],
        "key_example": (
            "An echo of attenuation $\\alpha = 0.5$ at lag $d = 40$ creates a comb-filter ripple across all frequencies, "
            "whose log-spectrum IDFT produces a clean positive rahmonic spike at $q = 40$ at least $3\\times$ taller than the next positive rahmonic at $q = 120$."
        ),
    },
]


# 198 Typed Directed Edges connecting all 121 nodes (10 FPRF pillars + 56 Fourier + 55 FFT)
FOURIER_FFT_EDGES: list[dict] = [
    # =========================================================================
    # A. Proof Pillars -> Theorems / Lemmas / Corollaries ("proves") [72 edges]
    # =========================================================================
    {"source": "FPRF-ORTHO", "target": "FE01-T1", "type": "proves", "label": "Root-of-unity geometric collapse proves ∑|X[k]|² = NE"},
    {"source": "FPRF-ORTHO", "target": "FE14-T1", "type": "proves", "label": "∑ W_N^(kn) = 0 for k ≠ 0 proves mean removal preserves AC bins"},
    {"source": "FPRF-ORTHO", "target": "FE18-T1", "type": "proves", "label": "Cyclic root periodicity folds N-point bin to m = N/gcd(N,k)"},
    {"source": "FPRF-ORTHO", "target": "FM20-T1", "type": "proves", "label": "Complex geometric sums prove exact DCT-II orthonormality"},
    {"source": "FPRF-ORTHO", "target": "XM17-T1", "type": "proves", "label": "Trigonometric orthogonality proves DST-II is orthonormal"},
    {"source": "FPRF-ORTHO", "target": "FH11-T1", "type": "proves", "label": "8×8 cosine orthogonality proves Frobenius zigzag energy conservation"},
    {"source": "FPRF-ORTHO", "target": "FM02-T1", "type": "proves", "label": "Finite-field geometric orthogonality proves exact NTT inversion"},

    {"source": "FPRF-BUTTERFLY", "target": "FE02-T2", "type": "proves", "label": "Even/odd DIT recursion maps leaves to bit-reversed input order"},
    {"source": "FPRF-BUTTERFLY", "target": "FE10-T1", "type": "proves", "label": "Bit insertion partitions each butterfly stage into disjoint pairs"},
    {"source": "FPRF-BUTTERFLY", "target": "FE10-T2", "type": "proves", "label": "Danielson–Lanczos induction merges H-point DFTs into L-point DFTs"},
    {"source": "FPRF-BUTTERFLY", "target": "FM02-T2", "type": "proves", "label": "Modulo-4 decomposition with j_NTT yields radix-4 DIT butterflies"},
    {"source": "FPRF-BUTTERFLY", "target": "XM18-T2", "type": "proves", "label": "DIF/DIT butterfly reversal cancels digit-reversal automatically"},
    {"source": "FPRF-BUTTERFLY", "target": "FM08-T3", "type": "proves", "label": "Kronecker radix-4 butterfly factors Walsh–Hadamard in O(N log N)"},
    {"source": "FPRF-BUTTERFLY", "target": "FH14-T2", "type": "proves", "label": "n-pass Yates butterfly computes Zeta/Möbius transforms in O(n 2ⁿ)"},
    {"source": "FPRF-BUTTERFLY", "target": "FH11-T2", "type": "proves", "label": "Even/odd symmetry + Winograd butterfly cuts 8-point DCT to 5 mults"},

    {"source": "FPRF-CONV", "target": "FE06-T1", "type": "proves", "label": "Modular support split proves wrap-free padding iff M ≥ L₁ + L₂ − 1"},
    {"source": "FPRF-CONV", "target": "FE09-T1", "type": "proves", "label": "Linear convolution is algebraically isomorphic to Z[z] polynomial product"},
    {"source": "FPRF-CONV", "target": "FE16-T2", "type": "proves", "label": "Convolution theorem with time reversal proves discrete Wiener–Khinchin"},
    {"source": "FPRF-CONV", "target": "FM03-T1", "type": "proves", "label": "Time-domain Hann product becomes 3-point frequency-domain convolution"},
    {"source": "FPRF-CONV", "target": "FM16-T1", "type": "proves", "label": "2N zero-padding converts Wiener–Khinchin to alias-free linear autocorrelation"},
    {"source": "FPRF-CONV", "target": "FM01-T1", "type": "proves", "label": "Cyclic convolution theorem proves Im((A + iB)²) / 2 = a * b"},
    {"source": "FPRF-CONV", "target": "FM06-T1", "type": "proves", "label": "Modular reversal equates circular correlation to conjugated spectral product"},
    {"source": "FPRF-CONV", "target": "FM14-T2", "type": "proves", "label": "Expanding wildcard mismatch reduces matching to two O(n log n) convolutions"},
    {"source": "FPRF-CONV", "target": "FH02-T2", "type": "proves", "label": "2D convolution duality diagonalizes circular image cross-correlation"},
    {"source": "FPRF-CONV", "target": "FH09-T1", "type": "proves", "label": "Binary base indicators reduce circular DNA scoring to 4 cyclic convolutions"},

    {"source": "FPRF-HERMITIAN", "target": "FE11-T1", "type": "proves", "label": "DFT kernel conjugation proves real signal ⇔ Hermitian symmetry"},
    {"source": "FPRF-HERMITIAN", "target": "FE11-T2", "type": "proves", "label": "Endpoint reality counts exactly N real degrees of freedom"},
    {"source": "FPRF-HERMITIAN", "target": "FE14-T2", "type": "proves", "label": "Conjugate separation unpacks 2X[k] from one (N/2)-point complex FFT"},
    {"source": "FPRF-HERMITIAN", "target": "FM03-L1", "type": "proves", "label": "Hermitian mirror 2X[M+1] = conj(2X[M−1]) closes Nyquist Hann stencil"},
    {"source": "FPRF-HERMITIAN", "target": "FM09-T1", "type": "proves", "label": "Real-frame Hermitian unpacking halves every STFT frame transform"},
    {"source": "FPRF-HERMITIAN", "target": "FM12-T3", "type": "proves", "label": "Inverse Hermitian packing synthesizes filtered real output in one M-point IFFT"},
    {"source": "FPRF-HERMITIAN", "target": "FH02-T3", "type": "proves", "label": "2D Hermitian unpacking extracts A + iB cross-spectrum from one 2D FFT"},
    {"source": "FPRF-HERMITIAN", "target": "FH07-T2", "type": "proves", "label": "Dual-real forward + half-size inverse packing solves deconvolution in 1.5 FFTs"},
    {"source": "FPRF-HERMITIAN", "target": "FH15-T3", "type": "proves", "label": "Real-even symmetry halves both forward and inverse cepstral FFTs"},
    {"source": "FPRF-HERMITIAN", "target": "XH17-T2", "type": "proves", "label": "Hermitian cross-spectrum folding packs 2N half-sample lags into 2 FFTs"},
    {"source": "FPRF-HERMITIAN", "target": "FH09-L1", "type": "proves", "label": "Complex-pair conjugation cancellation halves DNA indicator FFT count"},

    {"source": "FPRF-PARSEVAL", "target": "FE01-T2", "type": "proves", "label": "Exact Parseval expansion equates AC energy to variance and Lagrange sum"},
    {"source": "FPRF-PARSEVAL", "target": "XE17-T3", "type": "proves", "label": "Moment bounds vs. 2⁵³ Farey gaps prove f64 fails exact centroids"},
    {"source": "FPRF-PARSEVAL", "target": "FM12-T2", "type": "proves", "label": "Unitary Parseval conservation guarantees L² bandpass attenuation"},
    {"source": "FPRF-PARSEVAL", "target": "FM16-L1", "type": "proves", "label": "Carry-free base-2³⁶ limb bound certifies exact Kronecker autocorrelation"},
    {"source": "FPRF-PARSEVAL", "target": "XE18-T1", "type": "proves", "label": "Gaussian norm multiplicativity + Parseval links spectral and cyclic energy"},
    {"source": "FPRF-PARSEVAL", "target": "FE09-T2", "type": "proves", "label": "Recursive magnitude and base-2⁶⁴ bounds certify exact integer filtering"},
    {"source": "FPRF-PARSEVAL", "target": "FM01-T2", "type": "proves", "label": "Schatzman–Parseval l₂ bound certifies f64 error < 3.27×10⁻⁴ ≪ 0.5"},
    {"source": "FPRF-PARSEVAL", "target": "FM01-T3", "type": "proves", "label": "Extremal coefficient bound guarantees carry-free signed Kronecker limbs"},
    {"source": "FPRF-PARSEVAL", "target": "FH07-C1", "type": "proves", "label": "FFT backward error + |H[k]| > 0.5 floor guarantees exact integer rounding"},

    {"source": "FPRF-NTT", "target": "FM02-L1", "type": "proves", "label": "Proth primality and prime-divisor order checks certify p = 998,244,353, g = 3"},
    {"source": "FPRF-NTT", "target": "XM18-T1", "type": "proves", "label": "Linear splitting of xᴺ − 1 + CRT yields exact cyclic NTT ring isomorphism"},
    {"source": "FPRF-NTT", "target": "FH17-T1", "type": "proves", "label": "Base-100 bound 1.97×10⁸ < 998,244,353 ensures exact single-prime NTT"},
    {"source": "FPRF-NTT", "target": "FM14-T2", "type": "proves", "label": "Bounded mismatch scores stay below p = 998,244,353 for exact single-prime NTT"},
    {"source": "FPRF-NTT", "target": "FH19-T1", "type": "proves", "label": "Exact modular NTT transfers left-to-right CDQ contributions with zero drift"},

    {"source": "FPRF-CHIRP", "target": "FH01-T1", "type": "proves", "label": "Completing the square 2kn = k² + n² − (k−n)² yields Bluestein chirp convolution"},
    {"source": "FPRF-CHIRP", "target": "FH01-L1", "type": "proves", "label": "Reducing k² mod 2N preserves precision and gives reflection w_{N−k} = (−1)ᴺ w_k"},
    {"source": "FPRF-CHIRP", "target": "FE14-T3", "type": "proves", "label": "Forward-only Bluestein scales all bin powers by exact constant M²"},
    {"source": "FPRF-CHIRP", "target": "FM20-T2", "type": "proves", "label": "Makhoul permutation + Bluestein evaluates arbitrary-length DCT-II in O(N log N)"},
    {"source": "FPRF-CHIRP", "target": "XM17-T2", "type": "proves", "label": "Signed Makhoul embedding + Bluestein evaluates arbitrary-length DST-II"},

    {"source": "FPRF-EIGEN", "target": "FE16-T1", "type": "proves", "label": "Fourier exponentials diagonalize unitary circular shifts into phase ramps"},
    {"source": "FPRF-EIGEN", "target": "FM12-T1", "type": "proves", "label": "Unitary diagonalization makes symmetric spectral masks orthogonal projections"},
    {"source": "FPRF-EIGEN", "target": "FM20-T3", "type": "proves", "label": "DCT-II vectors diagonalize the Neumann Laplacian for AR(1) KLT optimality"},
    {"source": "FPRF-EIGEN", "target": "XM17-T3", "type": "proves", "label": "DST-II vectors form the exact eigenbasis of the staggered Dirichlet Laplacian"},
    {"source": "FPRF-EIGEN", "target": "FH02-T1", "type": "proves", "label": "Kronecker tensor product separates 2D eigenbasis into 1D row/column FFTs"},
    {"source": "FPRF-EIGEN", "target": "FH07-T1", "type": "proves", "label": "Circulant matrix C_h = F_N* diag(H) F_N diagonalizes exact deconvolution"},
    {"source": "FPRF-EIGEN", "target": "FM08-T1", "type": "proves", "label": "Boolean parity characters prove Sylvester–Hadamard orthogonality & involution"},
    {"source": "FPRF-EIGEN", "target": "FM08-T2", "type": "proves", "label": "Character homomorphism χ_u(x ⊕ y) = χ_u(x)χ_u(y) diagonalizes XOR convolution"},
    {"source": "FPRF-EIGEN", "target": "FH14-T1", "type": "proves", "label": "Incidence-algebra Zeta/Möbius inversion diagonalizes ranked subset convolution"},

    {"source": "FPRF-NEWTON", "target": "FH04-T1", "type": "proves", "label": "Inductive coefficient solving proves unique unit inverse iff A(0) ≠ 0"},
    {"source": "FPRF-NEWTON", "target": "FH04-T2", "type": "proves", "label": "x-adic squaring (1 − AB_k)² ≡ 0 (mod x²ᵏ) drives quadratic Hensel lifting"},
    {"source": "FPRF-NEWTON", "target": "XH18-T1", "type": "proves", "label": "Reciprocal reversal isolates quotient Q^rev via one power-series inverse"},
    {"source": "FPRF-NEWTON", "target": "FH19-C1", "type": "proves", "label": "Formal power series inverse (1 − G(x))⁻¹ collapses linear CDQ to O(N log N)"},

    {"source": "FPRF-PHASE", "target": "FE05-T1", "type": "proves", "label": "Cosine 2π-periodicity and evenness prove unique Nyquist aliasing fold"},
    {"source": "FPRF-PHASE", "target": "FE05-T2", "type": "proves", "label": "Nyquist-zone parity characterizes triangle-wave folding and phase inversion"},
    {"source": "FPRF-PHASE", "target": "FE18-T2", "type": "proves", "label": "z-domain pole-zero phase cancellation proves Goertzel quadratic power"},
    {"source": "FPRF-PHASE", "target": "FM03-T2", "type": "proves", "label": "Shifted Dirichlet phase cancellation yields O(|ν|⁻³) roll-off and −31.47 dB PSLR"},
    {"source": "FPRF-PHASE", "target": "FM09-T2", "type": "proves", "label": "Plancherel + Cauchy–Schwarz prove Heisenberg–Gabor bound and 50% Hann COLA"},
    {"source": "FPRF-PHASE", "target": "FH15-T1", "type": "proves", "label": "Log power spectrum homomorphically expands echo comb filter into rahmonic series"},
    {"source": "FPRF-PHASE", "target": "XH17-T1", "type": "proves", "label": "Linear Fourier phase ramps + Bézout coprimality guarantee unique delay peak"},

    # =========================================================================
    # B. Intra-Paper Logical Chains — Fourier Series (18 papers) [39 edges]
    # =========================================================================
    {"source": "FE01-T1", "target": "FE01-T2", "type": "depends_on", "label": "Rewrites Parseval AC energy NE − S² as N²·Var(x) and pairwise sum"},
    {"source": "FE01-T1", "target": "FE01-C1", "type": "corollarizes", "label": "Bounds 0 ≤ A ≤ 2⁶⁰ inside signed i64 and proves histogram invariance"},

    {"source": "FE05-T1", "target": "FE05-T2", "type": "depends_on", "label": "Identifies modular fold with nearest f_s-multiple and Nyquist-zone triangle wave"},
    {"source": "FE05-T2", "target": "FE05-C1", "type": "corollarizes", "label": "Single r > f_s/2 branch handles DC and Nyquist overflow-free in 64-bit"},

    {"source": "FE11-T1", "target": "FE11-T2", "type": "depends_on", "label": "Real endpoints yield exact N real DOF and parity-free reflection loop"},
    {"source": "FE11-T1", "target": "FE11-C1", "type": "corollarizes", "label": "Separates even/odd real parts and proves overflow-free imaginary negation"},

    {"source": "FE14-T1", "target": "FE14-T2", "type": "depends_on", "label": "Mean-centered half-spectrum feeds length-(N/2) real-packed Pease FFT"},
    {"source": "FE14-T2", "target": "FE14-C1", "type": "corollarizes", "label": "Half-size Pease butterflies achieve O(N log N) on power-of-two lengths"},
    {"source": "FE14-T3", "target": "FE14-C1", "type": "corollarizes", "label": "Bluestein fallback extends O(N log N) guarantee to arbitrary lengths N"},

    {"source": "FE18-T1", "target": "FE18-T2", "type": "depends_on", "label": "Feeds reduced period-folded sequence y into 2nd-order Goertzel resonator"},
    {"source": "FE18-T2", "target": "FE18-C1", "type": "corollarizes", "label": "Period folding minimizes multiplies, IIR drift, and crossover vs. FFT"},

    {"source": "XE17-T1", "target": "XE17-T2", "type": "depends_on", "label": "Rational moment ratio U/D reduces uniquely by gcd in ≤ 65 Lamé steps"},
    {"source": "XE17-T2", "target": "XE17-T3", "type": "depends_on", "label": "Canonical rational bounds expose f64 truncation and Farey collision"},

    {"source": "FM03-L1", "target": "FM03-T1", "type": "proves", "label": "Half-size real FFT + Nyquist mirror boundary evaluates the 3-point Hann stencil"},
    {"source": "FM03-T1", "target": "FM03-T2", "type": "depends_on", "label": "Superposing 3 shifted Dirichlet kernels cancels O(|ν|⁻¹) sidelobes to O(|ν|⁻³)"},

    {"source": "FM09-T1", "target": "FM09-L1", "type": "depends_on", "label": "Framed half-size FFT runs in Θ(FW log W) with error ≪ 1.8× peak margin"},
    {"source": "FM09-T2", "target": "FM09-L1", "type": "depends_on", "label": "Hann frame width and 50% overlap govern stable ridge resolution"},

    {"source": "FM12-T1", "target": "FM12-T2", "type": "depends_on", "label": "Self-adjoint projection preserves Hermitian symmetry and contracts L² norm"},
    {"source": "FM12-T2", "target": "FM12-T3", "type": "depends_on", "label": "Real-valued projection allows half-size IRFFT with < 10⁻⁸ rounding error"},

    {"source": "FM16-T1", "target": "FM16-T2", "type": "depends_on", "label": "Alias-free linear autocorrelation peaks at zero lag and fundamental period"},
    {"source": "FM16-T1", "target": "FM16-L1", "type": "contrasts", "label": "f64 Wiener–Khinchin FFT vs. zero-error signed base-2³⁶ Kronecker product"},

    {"source": "FM20-T1", "target": "FM20-T2", "type": "depends_on", "label": "Orthonormal DCT-II factors cleanly via Makhoul permutation into length-N DFT"},
    {"source": "FM20-T1", "target": "FM20-T3", "type": "depends_on", "label": "Orthonormal DCT-II columns form exact eigenvectors of the Neumann Laplacian"},

    {"source": "XM17-T1", "target": "XM17-T2", "type": "depends_on", "label": "Orthonormal DST-II embeds via signed Makhoul permutation into real DFT"},
    {"source": "XM17-T1", "target": "XM17-T3", "type": "depends_on", "label": "Orthonormal DST-II columns form exact eigenvectors of Dirichlet Laplacian"},

    {"source": "FH01-T1", "target": "FH01-T2", "type": "depends_on", "label": "Chirp convolution embeds alias-free in power-of-two M ≥ N + ⌊N/2⌋"},
    {"source": "FH01-L1", "target": "FH01-T2", "type": "proves", "label": "Modular phase and reflection symmetry halve exact chirp kernel setup"},
    {"source": "FH01-T2", "target": "FH01-C1", "type": "corollarizes", "label": "Alias-free cyclic embedding guarantees universal O(N log N) for all N"},

    {"source": "FH02-T1", "target": "FH02-T2", "type": "depends_on", "label": "Separable 2D FFT diagonalizes 2D circular shift correlation in O(RC log RC)"},
    {"source": "FH02-T2", "target": "FH02-T3", "type": "depends_on", "label": "Packs real images A + iB to extract 2D cross-spectrum in two 2D FFTs"},

    {"source": "FH07-T1", "target": "FH07-T2", "type": "depends_on", "label": "Circulant inversion Y[k]/H[k] executes via dual-real and half-size IFFT packing"},
    {"source": "FH07-T1", "target": "FH07-C1", "type": "corollarizes", "label": "Spectral condition bound 1/min|H[k]| caps deconvolution noise amplification"},
    {"source": "FH07-T2", "target": "FH07-C1", "type": "corollarizes", "label": "Packed 1.5-FFT roundoff stays < 10⁻³, certifying exact integer recovery"},

    {"source": "FH11-T1", "target": "FH11-T2", "type": "depends_on", "label": "Factors orthonormal 8×8 DCT into C = SA and defers diagonal scaling s_u² s_v²"},
    {"source": "FH11-T2", "target": "FH11-T3", "type": "depends_on", "label": "Defers vertical AAN transform into eight 8×8 symmetric Gram matrices in O(RC)"},

    {"source": "FH15-T1", "target": "FH15-T2", "type": "depends_on", "label": "IDFT of cosine rahmonic series produces primary peak ≥ 3× higher harmonics"},
    {"source": "FH15-T2", "target": "FH15-T3", "type": "depends_on", "label": "Real-even log power spectrum cuts total cepstral FFT work in half"},

    {"source": "XH17-T1", "target": "XH17-T2", "type": "depends_on", "label": "Evaluates exact continuous cross-correlation at 2N half-sample grid points"},
    {"source": "XH17-T2", "target": "XH17-T3", "type": "depends_on", "label": "2×-Nyquist grid brackets unique lobe for superlinear secant–bisection"},

    # =========================================================================
    # C. Intra-Paper Logical Chains — FFT Series (18 papers) [37 edges]
    # =========================================================================
    {"source": "FE02-T1", "target": "FE02-T2", "type": "depends_on", "label": "Involutory disjoint swaps enable O(1)-space in-place DIT leaf ordering"},
    {"source": "FE02-L1", "target": "FE02-T2", "type": "proves", "label": "Even/odd parity concatenation drives induction on k for DIT leaf order"},

    {"source": "FE06-T1", "target": "FE06-T2", "type": "depends_on", "label": "Minimal power of two ≥ S − 1 equals 2^(bit_length(S − 2))"},
    {"source": "FE06-T2", "target": "FE06-C1", "type": "corollarizes", "label": "Bounds zero-padding overhead in [S−2, 3S−4) and requires u64 for 2³²"},

    {"source": "FE09-T1", "target": "FE09-T2", "type": "depends_on", "label": "Polynomial Cauchy product bounds certify 64-bit Karatsuba and Kronecker"},
    {"source": "FE09-T2", "target": "FE09-T3", "type": "depends_on", "label": "Exact integer Karatsuba/Kronecker beats FFT for short-to-medium N ≤ 800"},

    {"source": "FE10-T1", "target": "FE10-T2", "type": "depends_on", "label": "Disjoint bit-insertion pairs feed stage-wise twiddle W_N^(rG) butterflies"},
    {"source": "FE10-T2", "target": "FE10-C1", "type": "corollarizes", "label": "Summing log₂ N stages yields (N/2) log₂ N mults and O(log N) depth"},

    {"source": "FE16-T1", "target": "FE16-T2", "type": "depends_on", "label": "Shift diagonalization converts inner product ⟨x, S_d x⟩ into IDFT(|X|²)"},
    {"source": "FE16-T2", "target": "FE16-C1", "type": "corollarizes", "label": "Cauchy–Schwarz caps |R(d)| ≤ R(0) = ||x||₂² and proves single-lag O(N) safety"},

    {"source": "XE18-T1", "target": "XE18-T2", "type": "depends_on", "label": "Multiplicative bin norms reach 1.327×10¹⁸, exceeding f64 exactness by 147×"},
    {"source": "XE18-T1", "target": "XE18-T3", "type": "depends_on", "label": "Contrasts Gauss 3-mult vs. direct 4-mult complex products per bin"},

    {"source": "FM01-T1", "target": "FM01-T2", "type": "depends_on", "label": "Bounds IEEE-754 error of two-FFT complex squaring below 3.27×10⁻⁴"},
    {"source": "FM01-T2", "target": "FM01-T3", "type": "contrasts", "label": "Certified f64 two-FFT rounding vs. zero-error signed base-2³⁶ Kronecker"},

    {"source": "FM02-L1", "target": "FM02-T1", "type": "proves", "label": "Primality of 998,244,353 and g = 3 yield exact 2ᵐ-th roots up to N = 2²³"},
    {"source": "FM02-T1", "target": "FM02-T2", "type": "depends_on", "label": "Exact order-4 root j_NTT = 911,660,635 halves NTT passes via radix-4 DIT"},

    {"source": "FM06-T1", "target": "FM06-T2", "type": "depends_on", "label": "Time-reversed cyclic equivalence enables zero-pad-free two-FFT squaring"},
    {"source": "FM06-T2", "target": "FM06-C1", "type": "corollarizes", "label": "Folds one base-2³⁶ big-int product at β^(N−1) for exact circular correlation"},

    {"source": "FM08-T1", "target": "FM08-T2", "type": "depends_on", "label": "Involution H² = 2ᵏ I converts pointwise spectral product back to XOR conv"},
    {"source": "FM08-T2", "target": "FM08-T3", "type": "depends_on", "label": "Kronecker radix-4 + per-stage right-shifts stay exact and i64 overflow-free"},

    {"source": "FM14-T1", "target": "FM14-T2", "type": "depends_on", "label": "Zero-iff-match weighted squared score expands into two O(n log n) NTTs"},
    {"source": "FM14-T2", "target": "FM14-T3", "type": "contrasts", "label": "Single-prime NTT algebraic matching vs. dual-mode bit-parallel shift masks"},

    {"source": "XM18-T1", "target": "XM18-T2", "type": "depends_on", "label": "Pointwise ring multiplication commutes with permutations for DIF/DIT pairing"},
    {"source": "XM18-T2", "target": "XM18-C1", "type": "corollarizes", "label": "Verifies exact 4×4 radix-4 DIF/DIT inverse and general-N wrap-around folding"},

    {"source": "FH04-T1", "target": "FH04-T2", "type": "depends_on", "label": "Unique base inverse B₁ = A(0)⁻¹ seeds quadratic length-2k Hensel lifting"},
    {"source": "FH04-T2", "target": "FH04-T3", "type": "depends_on", "label": "Doubling NTT lengths sums as a geometric series bounded by O(N log N)"},

    {"source": "FH09-T1", "target": "FH09-L1", "type": "depends_on", "label": "Pairs the four nucleotide indicator channels into complex FFT vectors"},
    {"source": "FH09-L1", "target": "FH09-T2", "type": "proves", "label": "Five packed FFTs + linear scan solve circular DNA alignment in O(|Σ| N log N)"},

    {"source": "FH14-L1", "target": "FH14-T1", "type": "proves", "label": "Disjointness |A| + |B| = |S| justifies rank-stratified Zeta/Möbius inversion"},
    {"source": "FH14-T1", "target": "FH14-T2", "type": "depends_on", "label": "Evaluating n+1 ranked Zeta/Möbius layers via Yates gives O(n² 2ⁿ) time"},

    {"source": "FH17-T1", "target": "FH17-T2", "type": "depends_on", "label": "Exact base-100 NTT limbs enter linear carry propagation to canonical digits"},
    {"source": "FH17-T2", "target": "FH17-C1", "type": "corollarizes", "label": "Base-100 NTT + linear carry sweep gives O(D log D) word time and O(D) space"},

    {"source": "FH19-L1", "target": "FH19-T1", "type": "proves", "label": "Unique midpoint crossing guarantees every causal pair (k, i) accumulates once"},
    {"source": "FH19-T1", "target": "FH19-T2", "type": "depends_on", "label": "Recurrence T(N) = 2T(N/2) + Θ(N log N) solves to Θ(N log² N)"},
    {"source": "FH19-T2", "target": "FH19-C1", "type": "corollarizes", "label": "Linearity collapses O(N log² N) CDQ into O(N log N) power-series inverse"},

    {"source": "XH18-T1", "target": "XH18-T2", "type": "depends_on", "label": "Exact quotient Q(x) yields unique remainder R = (A − QB) mod xᵐ"},
    {"source": "XH18-T2", "target": "XH18-T3", "type": "depends_on", "label": "O(L log L) quotient inverse + O(M log M) remainder product gives O(N log N)"},

    # =========================================================================
    # D. Cross-Paper Progressions & Contrasts [47 edges]
    # =========================================================================
    # 1. Parseval -> Bandpass, DCT -> 8x8 2D DCT, Energy & Precision Bridges
    {"source": "FE01-T1", "target": "FM12-T2", "type": "depends_on", "label": "Discrete Parseval identity proves spectral bandpass masking contracts L² energy"},
    {"source": "FE01-T1", "target": "XE18-T1", "type": "depends_on", "label": "Parseval energy duality equates spectral product sum to cyclic convolution energy"},
    {"source": "FE01-T1", "target": "FM20-T1", "type": "generalizes", "label": "Extends DFT Parseval energy conservation to orthonormal real DCT-II basis"},
    {"source": "FM20-T1", "target": "FH11-T1", "type": "generalizes", "label": "Lifts 1D DCT-II orthonormality to separable 8×8 2D JPEG zigzag energy"},
    {"source": "FM20-T1", "target": "XM17-T1", "type": "contrasts", "label": "Row-reversed alternating-sign duality links Neumann DCT-II to Dirichlet DST-II"},
    {"source": "FE01-C1", "target": "XE17-T3", "type": "contrasts", "label": "64-bit safe Parseval AC energy vs. 128-bit required exact rational centroid"},
    {"source": "FE18-C1", "target": "FE14-C1", "type": "contrasts", "label": "Single-bin O(N) period-folded Goertzel vs. full-spectrum O(N log N) FFT"},

    # 2. Hermitian Symmetry -> Half-Size / Dual-Real Packing Across 7+ Papers
    {"source": "FE11-T1", "target": "FE14-T1", "type": "depends_on", "label": "Hermitian conjugate symmetry restricts global non-DC peak search to [1, ⌊N/2⌋]"},
    {"source": "FE11-T2", "target": "FE14-T2", "type": "depends_on", "label": "Exact N real degrees of freedom enable length-(N/2) real-packed Pease FFT"},
    {"source": "FE11-T1", "target": "FM03-L1", "type": "depends_on", "label": "Conjugate reflection closes the 3-point Hann stencil right through Nyquist"},
    {"source": "FE11-T1", "target": "FM09-T1", "type": "depends_on", "label": "Framewise Hermitian symmetry halves every STFT frame to an M-point real FFT"},
    {"source": "FM03-T1", "target": "FM09-T1", "type": "generalizes", "label": "Lifts single-window 3-point Hann stencil to multi-frame STFT ridge tracking"},
    {"source": "FE11-T1", "target": "FM12-T2", "type": "depends_on", "label": "Symmetric mask preserves Hermitian symmetry so bandpass output stays strictly real"},
    {"source": "FE11-C1", "target": "FH02-T3", "type": "generalizes", "label": "Extends 1D two-for-one real packing A + iB to 2D circular image registration"},
    {"source": "FE11-C1", "target": "FH07-T2", "type": "depends_on", "label": "Dual-real forward + half-size IRFFT packing cuts deconvolution to 1.5 FFTs"},
    {"source": "FE11-C1", "target": "FH15-T3", "type": "depends_on", "label": "Real-even log power symmetry halves both forward and inverse cepstral FFTs"},
    {"source": "FE11-T1", "target": "XH17-T2", "type": "depends_on", "label": "Hermitian cross-spectrum unpacking packs 2N half-sample correlations in 2 FFTs"},

    # 3. Bit-Reversal + Butterfly -> NTT -> Radix-4 NTT -> BigInt & Newton -> Poly Div & CDQ
    {"source": "FE02-T2", "target": "FE10-T2", "type": "depends_on", "label": "Bit-reversed leaf layout lets iterative radix-2 butterflies run contiguously"},
    {"source": "FE10-T2", "target": "FM02-T1", "type": "generalizes", "label": "Replaces complex W_N butterflies with finite-field primitive roots mod 998,244,353"},
    {"source": "FE02-T2", "target": "FM02-T2", "type": "generalizes", "label": "Extends radix-2 bit-reversal DIT ordering to radix-4 finite-field NTT passes"},
    {"source": "FM02-T1", "target": "XM18-T1", "type": "generalizes", "label": "Reframes primitive-root NTT orthogonality as a CRT ring isomorphism"},
    {"source": "FM02-T2", "target": "XM18-T2", "type": "generalizes", "label": "Pairs forward DIF with reversed-stage inverse DIT to eliminate digit reversal"},
    {"source": "XM18-C1", "target": "FH17-T1", "type": "depends_on", "label": "Bit-reversal-free radix-4 NTT powers exact single-prime base-100 BigInt product"},
    {"source": "XM18-T2", "target": "FH04-T2", "type": "depends_on", "label": "Alias-free length-2k cyclic DIF/DIT NTT drives middle-product Newton lifting"},
    {"source": "FH04-T2", "target": "XH18-T1", "type": "depends_on", "label": "O(L log L) Newton series inverse solves reversed polynomial quotient Q^rev"},
    {"source": "FH04-T2", "target": "FH19-C1", "type": "depends_on", "label": "Evaluates (1 − G(x))⁻¹ mod xᴺ to accelerate linear CDQ to O(N log N)"},
    {"source": "XM18-T1", "target": "FH19-T1", "type": "depends_on", "label": "Exact cyclic NTT executes each midpoint-crossing CDQ accumulation"},
    {"source": "FH19-T2", "target": "FH04-T3", "type": "contrasts", "label": "O(N log² N) general causal CDQ vs. O(N log N) geometric Newton doubling"},

    # 4. Zero-Padding + Linear Conv + Wiener–Khinchin -> FM01, FM06, FM14, FM16, FH01, FH02, FH07, FH09
    {"source": "FE06-T1", "target": "FM01-T1", "type": "depends_on", "label": "Zero-padding to M ≥ L₁ + L₂ − 1 prevents wrap-around in two-FFT squaring"},
    {"source": "FE09-T1", "target": "FM01-T1", "type": "depends_on", "label": "FIR–polynomial ring isomorphism turns linear filtering into FFT multiplication"},
    {"source": "FE09-T2", "target": "FM01-T3", "type": "generalizes", "label": "Extends unsigned carry-free Kronecker packing to signed biased base-2³⁶ limbs"},
    {"source": "FE06-T1", "target": "FM14-T2", "type": "depends_on", "label": "Zero-padded linear convolution prevents wrap-around in wildcard string matching"},
    {"source": "FE06-T1", "target": "FM16-T1", "type": "depends_on", "label": "Zero-padding to 2N turns cyclic Wiener–Khinchin into linear pitch autocorrelation"},
    {"source": "FE16-T2", "target": "FM16-T1", "type": "generalizes", "label": "Lifts circular N-point Wiener–Khinchin to alias-free 2N linear autocorrelation"},
    {"source": "FE16-T2", "target": "FM06-T1", "type": "generalizes", "label": "Generalizes single-signal |X|² autocorrelation to two-signal cross-correlation"},
    {"source": "FM01-T1", "target": "FM06-T2", "type": "depends_on", "label": "Reuses two-FFT complex squaring on reversed x̃ + iy with zero padding"},
    {"source": "FE06-T1", "target": "FH01-T2", "type": "depends_on", "label": "Cyclic alias disjointness tightens Bluestein size from 2N − 1 to N + ⌊N/2⌋"},
    {"source": "FM06-T1", "target": "FH02-T2", "type": "generalizes", "label": "Lifts 1D circular cross-correlation peak matching to 2D circular registration"},
    {"source": "FE16-T1", "target": "FH07-T1", "type": "generalizes", "label": "Extends single circular shift diagonalization to general circulant inversion"},
    {"source": "FM06-T1", "target": "FH09-T1", "type": "depends_on", "label": "Circular cross-correlation scores all N cyclic DNA rotations per nucleotide"},
    {"source": "FM06-T1", "target": "XH17-T1", "type": "generalizes", "label": "Lifts integer-lag circular correlation to continuous sub-sample phase delay"},
    {"source": "FE05-T1", "target": "XH17-T3", "type": "depends_on", "label": "Nyquist sampling guarantees 2×-oversampled correlation isolates the true lobe"},

    # 5. Bluestein Arbitrary-Length -> FE14, FM20, XM17
    {"source": "FH01-T1", "target": "FE14-T3", "type": "depends_on", "label": "Bluestein chirp convolution computes dominant non-DC bin for arbitrary N"},
    {"source": "FH01-T1", "target": "FM20-T2", "type": "depends_on", "label": "Bluestein arbitrary-length DFT powers Makhoul DCT-II for any length N"},
    {"source": "FH01-T1", "target": "XM17-T2", "type": "depends_on", "label": "Bluestein arbitrary-length DFT powers signed Makhoul DST-II for any N"},

    # 6. Boolean/Poset Transforms, Bilinear Multiplication & Cepstral Contrasts
    {"source": "FM08-T2", "target": "FH14-T1", "type": "contrasts", "label": "Boolean XOR character transform (FWHT) vs. subset-lattice Möbius inversion"},
    {"source": "FE09-T3", "target": "XE18-T3", "type": "contrasts", "label": "Karatsuba 3-mult polynomial split vs. Gauss 3-mult complex scalar product"},
    {"source": "FE16-C1", "target": "FM16-T2", "type": "depends_on", "label": "Cauchy–Schwarz zero-lag bound anchors finite-window pitch peak dominance"},
    {"source": "FM16-T1", "target": "FH15-T1", "type": "contrasts", "label": "Linear autocorrelation (Wiener–Khinchin) vs. homomorphic log-power cepstrum"},
]


FOURIER_FFT_TOURS: list[dict] = [
    {
        "id": "ftour-backbone",
        "title": "1. The Fourier Spine: Orthogonality → Butterfly → Convolution",
        "description": (
            "Follow the classical backbone from root-of-unity orthogonality and bit-reversed butterflies through "
            "exact Parseval AC energy, alias-free zero-padding, and discrete Wiener–Khinchin duality."
        ),
        "nodes": [
            "FPRF-ORTHO",
            "FE01-T1",
            "FPRF-BUTTERFLY",
            "FE02-T2",
            "FE10-T2",
            "FPRF-CONV",
            "FE06-T1",
            "FE16-T2",
        ],
    },
    {
        "id": "ftour-symmetry",
        "title": "2. Real Symmetry, Packing & Arbitrary-Length Chirps",
        "description": (
            "Trace how Hermitian conjugate symmetry halves real-signal FFTs across carrier search, Hann windowing, "
            "and STFT tracking—while Bluestein chirp convolution unlocks universal O(N log N) DFT and DCT-II."
        ),
        "nodes": [
            "FPRF-HERMITIAN",
            "FE11-T1",
            "FE14-T2",
            "FM03-T1",
            "FM09-T1",
            "FPRF-CHIRP",
            "FH01-T1",
            "FM20-T2",
        ],
    },
    {
        "id": "ftour-ntt-algebra",
        "title": "3. Finite-Field NTT, Newton Lifting & Fast Polynomial Division",
        "description": (
            "Climb the exact modular algebra tower from Proth primes and bit-reversal-free radix-4 NTTs to "
            "base-100 big-integer products, quadratic Hensel–Newton inversion, and O(N log N) Euclidean division."
        ),
        "nodes": [
            "FPRF-NTT",
            "FM02-T1",
            "XM18-T1",
            "XM18-T2",
            "FH17-T1",
            "FPRF-NEWTON",
            "FH04-T2",
            "XH18-T1",
        ],
    },
    {
        "id": "ftour-spectral-frontier",
        "title": "4. Eigenbases, Echo Cepstra & Combinatorial Transforms",
        "description": (
            "Discover how operator diagonalization unifies 2D image registration, JPEG 8×8 DCT Gram collapse, "
            "homomorphic echo cepstra, XOR Walsh–Hadamard, and ranked Möbius subset convolution."
        ),
        "nodes": [
            "FPRF-EIGEN",
            "FH02-T2",
            "FH11-T3",
            "FPRF-PHASE",
            "FH15-T1",
            "FM08-T2",
            "FH14-T1",
        ],
    },
]
