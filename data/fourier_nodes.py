"""All 56 theorems, lemmas, and corollaries extracted from the 18 Fourier IEEE papers."""

from __future__ import annotations

FOURIER_NODES: list[dict] = [{'id': 'FE01-T1',
  'code': 'FE01 · T1',
  'paper': 'FE01',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Discrete Parseval Identity and Exact AC Energy',
  'label_short': 'Discrete Parseval AC Energy',
  'plain_summary': 'The sum of squared magnitudes of all non-DC DFT bins equals the exact non-negative integer $NE - '
                   'S^2$, computed in $\\Theta(N)$ time without evaluating a single complex exponential.',
  'formal_statement_latex': 'For every $x \\in \\mathbb{Z}^N$ ($N \\geq 1$) with unnormalized DFT $X[k] = '
                            '\\sum_{n=0}^{N-1} x_n W_N^{kn}$, $\\sum_{k=0}^{N-1} |X[k]|^2 = N \\sum_{n=0}^{N-1} x_n^2 '
                            '= NE$, so the non-DC spectral energy equals the exact non-negative integer '
                            '$\\sum_{k=1}^{N-1} |X[k]|^2 = NE - S^2 = A \\in \\mathbb{Z}_{\\geq 0}$.',
  'deep_explanation': 'The sum of squared magnitudes of all non-DC DFT bins equals the exact non-negative integer $NE '
                      '- S^2$, computed in $\\Theta(N)$ time without evaluating a single complex exponential.',
  'proof_method': 'Root-of-unity orthogonality and double-sum collapse',
  'proof_steps': ['Expand $|X[k]|^2 = X[k]\\overline{X[k]}$ for real $x_n$ and exchange finite sums: '
                  '$\\sum_{k=0}^{N-1} |X[k]|^2 = \\sum_{n=0}^{N-1} \\sum_{m=0}^{N-1} x_n x_m \\sum_{k=0}^{N-1} '
                  'W_N^{k(n-m)}$.',
                  'Set $\\zeta = W_N^{n-m} = e^{-i 2\\pi (n-m)/N}$; when $n = m$, $\\zeta = 1$ gives '
                  '$\\sum_{k=0}^{N-1} \\zeta^k = N$.',
                  'When $n \\neq m$, $1 \\leq |n-m| < N$ implies $\\zeta \\neq 1$ and $\\zeta^N = 1$, so the geometric '
                  'series $\\sum_{k=0}^{N-1} \\zeta^k = (1 - \\zeta^N)/(1 - \\zeta) = 0$; hence $\\sum_{k=0}^{N-1} '
                  'W_N^{k(n-m)} = N\\delta_{n,m}$, collapsing the double sum to $N \\sum_{n=0}^{N-1} x_n^2 = NE$.',
                  'Subtract the DC term $|X[0]|^2 = S^2$ to obtain $\\sum_{k=1}^{N-1} |X[k]|^2 = NE - S^2 = A$, which '
                  'lies in $\\mathbb{Z}_{\\geq 0}$ since each $|X[k]|^2 \\geq 0$ and $NE, S^2 \\in \\mathbb{Z}$.'],
  'key_example': 'For $N = 4$ and $x = (1, 3, 5, 3)$, $S = 12$, $E = 44$, and $A = 4(44) - 12^2 = 32$; directly $X = '
                 '(12, -4, 0, -4)$, confirming $\\sum_{k=1}^3 |X[k]|^2 = 16 + 0 + 16 = 32 = A$.'},
 {'id': 'FE01-T2',
  'code': 'FE01 · T2',
  'paper': 'FE01',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Variance Equivalence and Zero-AC Characterization',
  'label_short': 'Variance & Zero-AC Criterion',
  'plain_summary': 'Scaled Parseval AC energy equals both $N^2$ times the sample variance and the sum of all pairwise '
                   'squared sample differences, vanishing if and only if the signal is constant.',
  'formal_statement_latex': 'With sample mean $\\bar{x} = S/N$, every $x \\in \\mathbb{Z}^N$ satisfies $A = N '
                            '\\sum_{n=0}^{N-1} (x_n - \\bar{x})^2 = \\sum_{0 \\leq i < j < N} (x_i - x_j)^2 \\geq 0$; '
                            'in particular, $A = 0$ if and only if $x$ is constant ($x_0 = \\dots = x_{N-1}$).',
  'deep_explanation': 'Scaled Parseval AC energy equals both $N^2$ times the sample variance and the sum of all '
                      'pairwise squared sample differences, vanishing if and only if the signal is constant.',
  'proof_method': 'Algebraic expansion and Lagrange pairwise-difference identity',
  'proof_steps': ['Expand the centered squared deviation sum: $N \\sum_{n=0}^{N-1} (x_n - \\bar{x})^2 = N(E - '
                  '2\\bar{x}S + N\\bar{x}^2) = NE - S^2 = A$.',
                  "Apply Lagrange's identity to rewrite the pairwise squared differences: $\\sum_{0 \\leq i < j < N} "
                  '(x_i - x_j)^2 = \\frac{1}{2} \\sum_{i=0}^{N-1} \\sum_{j=0}^{N-1} (x_i^2 - 2x_i x_j + x_j^2) = NE - '
                  'S^2 = A$.',
                  'Because every term $(x_i - x_j)^2 \\geq 0$, $A = 0 \\Leftrightarrow x_i = x_j$ for all $i, j$, '
                  'i.e., $x$ is constant.',
                  'Unlike floating-point $E - S^2/N$, which suffers catastrophic cancellation when $S^2/N \\approx E$, '
                  'integer evaluation of $NE - S^2$ is strictly exact.'],
  'key_example': 'For $x = (1, 3, 5, 3)$ ($\\bar{x} = 3$), $4\\sum(x_n - 3)^2 = 4(4 + 0 + 4 + 0) = 32$ and '
                 '$\\sum_{i<j}(x_i - x_j)^2 = 4 + 16 + 4 + 4 + 0 + 4 = 32$; for constant $x = (7, 7, 7, 7)$, $A = '
                 '4(196) - 28^2 = 0$.'},
 {'id': 'FE01-C1',
  'code': 'FE01 · C1',
  'paper': 'FE01',
  'series': 'Fourier',
  'kind': 'corollary',
  'difficulty': 'Easy',
  'layer': 2,
  'title': '64-Bit Overflow Safety and Histogram Invariance',
  'label_short': '64-Bit Safety & Histogram Exactness',
  'plain_summary': 'All intermediate sums and $A = NE - S^2$ fit strictly within signed 64-bit integers under 16-bit '
                   'sensor bounds, and collapsing repeated tokens into a frequency histogram leaves $S$, $E$, and $A$ '
                   'unchanged.',
  'formal_statement_latex': 'Under FE01 bounds ($1 \\leq N \\leq 2^{15}$, $|x_n| \\leq 2^{15}$), $|S| \\leq 2^{30}$, '
                            '$E \\leq 2^{45}$, and $0 \\leq A \\leq NE \\leq 2^{60} < 2^{63} - 1$, fitting strictly '
                            'inside signed 64-bit integers; grouping $x$ into $D \\leq \\min(N, 2^{16})$ distinct '
                            'values $\\{v_r\\}$ with counts $c_r$ preserves $S = \\sum_r c_r v_r$ and $E = \\sum_r c_r '
                            'v_r^2$ identically.',
  'deep_explanation': 'All intermediate sums and $A = NE - S^2$ fit strictly within signed 64-bit integers under '
                      '16-bit sensor bounds, and collapsing repeated tokens into a frequency histogram leaves $S$, '
                      '$E$, and $A$ unchanged.',
  'proof_method': 'Triangle-inequality worst-case bounding and distributivity',
  'proof_steps': ['Apply the triangle inequality under $|x_n| \\leq 2^{15}$ and $N \\leq 2^{15}$ to bound $|S| \\leq '
                  '2^{15} \\cdot 2^{15} = 2^{30}$ and $E \\leq 2^{15} \\cdot 2^{30} = 2^{45}$.',
                  'Combine with non-negativity $0 \\leq A \\leq NE$ to obtain $0 \\leq A \\leq NE \\leq 2^{60} '
                  '\\approx 1.15 \\times 10^{18} < 2^{63} - 1$, confirming signed 64-bit safety (with ample `i128` '
                  'margin).',
                  'Group identical sample values into counts $c_r$ for each distinct $v_r$ ($D \\leq \\min(N, '
                  '2^{16})$) and apply distributivity $\\sum_{n=0}^{N-1} x_n^p = \\sum_r c_r v_r^p$ for $p \\in \\{1, '
                  '2\\}$, proving exactness of frequency-histogram reduction.'],
  'key_example': 'Worst-case $N = 2^{15} = 32{,}768$ with every $x_n = -32{,}768$ yields $|S| = 2^{30}$, $E = 2^{45}$, '
                 'and $NE = 2^{60} \\approx 1.15 \\times 10^{18} < 2^{63} - 1$; tallying $(5, 5, 5, -1, -1)$ into '
                 '$\\{(5, 3), (-1, 2)\\}$ preserves $S = 13$ and $E = 77$ identically.'},
 {'id': 'FE05-T1',
  'code': 'FE05 · T1',
  'paper': 'FE05',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Exact Cosine Aliasing and Principal-Band Uniqueness',
  'label_short': 'Cosine Aliasing & Uniqueness',
  'plain_summary': 'Every uniformly sampled cosine tone aliases to a unique baseband frequency in $[0, f_N]$ given '
                   'explicitly by $\\min(f \\ \\mathrm{mod}\\ f_s, f_s - (f \\ \\mathrm{mod}\\ f_s))$.',
  'formal_statement_latex': 'For every $f \\in \\mathbb{Z}_{\\geq 0}$ and even $f_s \\geq 2$, $f_a = '
                            '\\mathcal{A}_{f_s}(f) = \\min(f \\ \\mathrm{mod}\\ f_s, f_s - (f \\ \\mathrm{mod}\\ f_s)) '
                            '\\in [0, f_N]$ satisfies $x_f[n] = x_{f_a}[n]$ for all $n \\in \\mathbb{Z}$; moreover, '
                            '$f_a$ is the unique real frequency in $[0, f_N]$ alias-equivalent to $f$.',
  'deep_explanation': 'Every uniformly sampled cosine tone aliases to a unique baseband frequency in $[0, f_N]$ given '
                      'explicitly by $\\min(f \\ \\mathrm{mod}\\ f_s, f_s - (f \\ \\mathrm{mod}\\ f_s))$.',
  'proof_method': 'Cosine periodicity, even symmetry, and strict monotonicity on [0, pi]',
  'proof_steps': ['Write $f = q f_s + r$ with $q \\in \\mathbb{Z}_{\\geq 0}$ and $r \\in \\{0, \\dots, f_s - 1\\}$; by '
                  '$2\\pi$-periodicity, $x_f[n] = \\cos(2\\pi q n + 2\\pi r n / f_s) = \\cos(2\\pi r n / f_s) = '
                  'x_r[n]$.',
                  'By even symmetry $\\cos(-\\theta) = \\cos(\\theta)$ and $2\\pi$-periodicity, $x_{f_s - r}[n] = '
                  '\\cos(2\\pi n - 2\\pi r n / f_s) = \\cos(-2\\pi r n / f_s) = x_r[n]$, so both $r$ and $f_s - r$ are '
                  'alias-equivalent to $f$.',
                  'When $r \\leq f_N$, $f_a = r \\in [0, f_N]$; when $r > f_N$, $0 < f_s - r < f_N$ places $f_a = f_s '
                  '- r \\in (0, f_N)$.',
                  'For uniqueness, if $u, v \\in [0, f_N]$ satisfy $x_u[n] = x_v[n]$, evaluating at $n = 1$ yields '
                  '$\\cos(\\pi u / f_N) = \\cos(\\pi v / f_N)$, and strict decrease of $\\cos(\\theta)$ on $[0, \\pi]$ '
                  'forces $u = v$.'],
  'key_example': 'At $f_s = 100$ Hz ($f_N = 50$ Hz), $f = 70$ Hz gives $r = 70 > 50$ and aliases uniquely to $f_a = '
                 '100 - 70 = 30$ Hz since $\\cos(2\\pi \\cdot 70 n / 100) = \\cos(2\\pi \\cdot 30 n / 100)$ for all $n '
                 '\\in \\mathbb{Z}$.'},
 {'id': 'FE05-T2',
  'code': 'FE05 · T2',
  'paper': 'FE05',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Nearest-Multiple Distance and Nyquist-Zone Triangle Wave',
  'label_short': 'Lattice Distance & Nyquist Zones',
  'plain_summary': 'Modular aliasing equals the distance to the nearest integer multiple of $f_s$ and traces a '
                   'periodic triangle wave across Nyquist zones, preserving sine phase in even zones and inverting it '
                   'in odd zones.',
  'formal_statement_latex': 'For all $f \\in \\mathbb{Z}_{\\geq 0}$ and $f_s = 2f_N$, let $m = \\lfloor f / f_N '
                            '\\rfloor$ be the 0-based Nyquist zone and $\\delta = f - m f_N \\in [0, f_N)$. Then '
                            '$\\mathcal{A}_{f_s}(f) = \\min_{k \\in \\mathbb{Z}} |f - k f_s|$, which equals $\\delta$ '
                            'for even $m$ and $f_N - \\delta$ for odd $m$; for sine carriers $y_f[n] = \\sin(2\\pi f n '
                            '/ f_s)$, even zones preserve phase ($+\\sin(2\\pi \\delta n / f_s)$) while odd zones '
                            'invert phase ($-\\sin(2\\pi (f_N - \\delta) n / f_s)$).',
  'deep_explanation': 'Modular aliasing equals the distance to the nearest integer multiple of $f_s$ and traces a '
                      'periodic triangle wave across Nyquist zones, preserving sine phase in even zones and inverting '
                      'it in odd zones.',
  'proof_method': 'Quotient-remainder lattice minimization and Nyquist-zone parity split',
  'proof_steps': ['Write $f = q f_s + r$ ($0 \\leq r < f_s$): any $k \\leq q$ gives $|f - k f_s| = (q - k)f_s + r '
                  '\\geq r$ (attained at $k = q$), while any $k \\geq q + 1$ gives $(k - q)f_s - r \\geq f_s - r$ '
                  '(attained at $k = q + 1$), establishing $\\min_{k \\in \\mathbb{Z}} |f - k f_s| = \\min(r, f_s - r) '
                  '= \\mathcal{A}_{f_s}(f)$.',
                  'Decompose $m = 2q + b$ with $b \\in \\{0, 1\\}$ so $f = q f_s + (b f_N + \\delta)$ and $r = b f_N + '
                  '\\delta \\in [0, f_s)$.',
                  'For even $m$ ($b = 0$), $r = \\delta < f_N$ gives $\\mathcal{A}_{f_s}(f) = \\delta$ and '
                  '$\\sin(2\\pi f n / f_s) = +\\sin(2\\pi \\delta n / f_s)$.',
                  'For odd $m$ ($b = 1$), $r = f_N + \\delta \\geq f_N$ gives $\\mathcal{A}_{f_s}(f) = f_N - \\delta$ '
                  'and $\\sin(2\\pi f n / f_s) = \\sin(2\\pi(q+1)n - 2\\pi(f_N - \\delta)n / f_s) = -\\sin(2\\pi(f_N - '
                  '\\delta)n / f_s)$, proving odd-zone spectral inversion.'],
  'key_example': 'For $f_s = 100$ Hz ($f_N = 50$ Hz) and $f = 170$ Hz, zone $m = \\lfloor 170/50 \\rfloor = 3$ (odd) '
                 'and $\\delta = 20$ Hz yield $\\mathcal{A}_{100}(170) = 50 - 20 = 30$ Hz $= |170 - 200|$, while '
                 '$\\sin(2\\pi \\cdot 170 n / 100) = -\\sin(2\\pi \\cdot 30 n / 100)$.'},
 {'id': 'FE05-C1',
  'code': 'FE05 · C1',
  'paper': 'FE05',
  'series': 'Fourier',
  'kind': 'corollary',
  'difficulty': 'Easy',
  'layer': 2,
  'title': 'Boundary Correctness and 64-Bit Safety',
  'label_short': 'Boundary & 64-Bit Safety',
  'plain_summary': 'A single branchless/one-branch check $r > f_s/2$ evaluates $\\mathcal{A}_{f_s}(f)$ identically on '
                   'all residues including DC and Nyquist in $O(1)$ overflow-free 64-bit arithmetic.',
  'formal_statement_latex': 'For even $f_s$ and $r \\in [0, f_s - 1]$, $\\mathbf{1}_{[r > f_s/2]}(f_s - r) + '
                            '\\mathbf{1}_{[r \\leq f_s/2]} r$ equals $\\min(r, f_s - r)$ identically, including $r = 0 '
                            '\\mapsto 0$ and $r = f_N \\mapsto f_N$; under $f_i \\leq 10^{12} < 2^{40} \\ll 2^{63} - '
                            '1$, signed 64-bit arithmetic is overflow-free in $\\Theta(Q)$ total time.',
  'deep_explanation': 'A single branchless/one-branch check $r > f_s/2$ evaluates $\\mathcal{A}_{f_s}(f)$ identically '
                      'on all residues including DC and Nyquist in $O(1)$ overflow-free 64-bit arithmetic.',
  'proof_method': 'Branch-equivalence verification and bit-width bounding',
  'proof_steps': ['Observe that $r \\leq f_s / 2 \\Leftrightarrow r \\leq f_s - r$, so branching on $r > '
                  '\\mathrm{half}$ (with $\\mathrm{half} = f_s / 2$) matches $\\min(r, f_s - r)$ at every residue.',
                  'Check endpoints explicitly: $r = 0 \\leq f_N$ returns $0$, and $r = f_N \\leq f_N$ returns $f_N$ '
                  'without special-case logic.',
                  'Because $0 \\leq f_i \\leq 10^{12} < 2^{40}$ and $2 \\leq f_s \\leq 10^9 < 2^{30}$, non-negative '
                  '`i64` modulo and subtraction cannot overflow, running in $O(1)$ per query and $\\Theta(Q)$ total '
                  'time.'],
  'key_example': 'For $f_s = 10^9$ ($f_N = 5 \\times 10^8$), $f = 0 \\mapsto 0$, $f = 5 \\times 10^8 \\mapsto 5 '
                 '\\times 10^8$, and $f = 10^{12} < 2^{40} \\ll 2^{63} - 1$ executes in one `i64` remainder instead of '
                 'up to $5 \\times 10^{11}$ naive iterative foldings.'},
 {'id': 'FE11-T1',
  'code': 'FE11 · T1',
  'paper': 'FE11',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Necessary and Sufficient Hermitian Equivalence',
  'label_short': 'Real-Signal Hermitian Equivalence',
  'plain_summary': 'A discrete sequence is strictly real-valued if and only if its DFT is conjugate-symmetric, forcing '
                   'both the DC bin and (for even $N$) the Nyquist bin to be real.',
  'formal_statement_latex': 'Let $X = \\mathcal{F}_N(x)$ be the $N$-point DFT $X[k] = \\sum_{n=0}^{N-1} x_n W_N^{kn}$ '
                            '($W_N = e^{-i 2\\pi / N}$). Then $x \\in \\mathbb{R}^N$ if and only if $X \\in '
                            '\\mathcal{H}_N$; consequently, $x \\in \\mathbb{R}^N$ implies $X[0] \\in \\mathbb{R}$, '
                            'and for even $N$, $X[N/2] \\in \\mathbb{R}$.',
  'deep_explanation': 'A discrete sequence is strictly real-valued if and only if its DFT is conjugate-symmetric, '
                      'forcing both the DC bin and (for even $N$) the Nyquist bin to be real.',
  'proof_method': 'Forward/inverse DFT conjugation and index bijection',
  'proof_steps': ['($\\Rightarrow$) Assume $x \\in \\mathbb{R}^N$: since $\\overline{x_n} = x_n$ and '
                  '$\\overline{W_N^{kn}} = W_N^{-kn} = W_N^{(N-k)n}$, conjugating $X[k]$ yields $\\overline{X[k]} = '
                  '\\sum_{n=0}^{N-1} x_n W_N^{(N-k)n} = X[(N - k) \\ \\mathrm{mod}\\ N]$, so $X \\in \\mathcal{H}_N$.',
                  'At $k = 0$, $\\overline{X[0]} = X[0] \\Rightarrow \\mathrm{Im}(X[0]) = 0$; for even $N$ at $k = '
                  'N/2$, $N - N/2 = N/2$ gives $\\overline{X[N/2]} = X[N/2]$ (explicitly $X[N/2] = \\sum_{n=0}^{N-1} '
                  '(-1)^n x_n \\in \\mathbb{R}$).',
                  '($\\Leftarrow$) Conversely, assume $X \\in \\mathcal{H}_N$ and conjugate the inverse DFT $x_n = '
                  '\\frac{1}{N} \\sum_{k=0}^{N-1} X[k] W_N^{-kn}$ to get $\\overline{x_n} = \\frac{1}{N} '
                  '\\sum_{k=0}^{N-1} \\overline{X[k]} W_N^{kn}$.',
                  'Substitute $\\overline{X[k]} = X[(N - k) \\ \\mathrm{mod}\\ N]$ and reindex by the bijection $m = '
                  '(N - k) \\ \\mathrm{mod}\\ N$ ($W_N^{kn} = W_N^{-mn}$) to obtain $\\overline{x_n} = \\frac{1}{N} '
                  '\\sum_{m=0}^{N-1} X[m] W_N^{-mn} = x_n$, proving $x_n \\in \\mathbb{R}$.'],
  'key_example': 'For $N = 4$, real $x = (1, 2, 0, -1)$ has DFT $X = (2, 1 - 3i, 0, 1 + 3i)$, verifying $X[0] = 2 \\in '
                 '\\mathbb{R}$, $X[2] = 0 \\in \\mathbb{R}$, and $X[3] = 1 + 3i = \\overline{X[1]}$.'},
 {'id': 'FE11-T2',
  'code': 'FE11 · T2',
  'paper': 'FE11',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Real-Dimension Conservation and Unified Reflection Bound',
  'label_short': 'Real Dimension & Parity-Free Bound',
  'plain_summary': 'The Hermitian subspace preserves exactly $N$ real degrees of freedom for all $N \\geq 2$, and the '
                   'reverse loop $k = N - H, \\dots, 1$ reconstructs all redundant bins uniformly without branching on '
                   'the parity of $N$.',
  'formal_statement_latex': '$\\mathcal{H}_N$ is a real vector space of dimension '
                            '$\\mathrm{dim}_{\\mathbb{R}}(\\mathcal{H}_N) = N$ for both even and odd $N \\geq 2$; with '
                            '$H = \\lfloor N/2 \\rfloor + 1$, $k = N - m$ maps $m \\in \\{H, \\dots, N-1\\}$ '
                            'bijectively onto $k \\in \\{N - H, \\dots, 1\\}$, satisfying $1 \\leq k < N/2$ in both '
                            'parities.',
  'deep_explanation': 'The Hermitian subspace preserves exactly $N$ real degrees of freedom for all $N \\geq 2$, and '
                      'the reverse loop $k = N - H, \\dots, 1$ reconstructs all redundant bins uniformly without '
                      'branching on the parity of $N$.',
  'proof_method': 'Even/odd degree-of-freedom counting and unified index mapping',
  'proof_steps': ['For even $N = 2M$ ($M \\geq 1$), $H = M + 1$ and $N - H = M - 1$: $X[0], X[M] \\in \\mathbb{R}$ '
                  'give $2$ reals and $\\{X[k]\\}_{k=1}^{M-1}$ give $2(M - 1)$ reals, totaling $2 + 2(M - 1) = N$ '
                  'while fixing $m \\in [M+1, 2M-1]$.',
                  'In the even case, $k = 2M - m$ runs from $M - 1 = N - H$ down to $1$, satisfying $1 \\leq k < N/2$.',
                  'For odd $N = 2M + 1$, $H = M + 1$ and $N - H = M$: only $X[0] \\in \\mathbb{R}$ gives $1$ real '
                  'scalar while $\\{X[k]\\}_{k=1}^{M}$ give $2M$ reals, totaling $1 + 2M = N$ while fixing $m \\in '
                  '[M+1, 2M]$.',
                  'In the odd case, $k = 2M + 1 - m$ runs from $M = N - H$ down to $1$ ($1 \\leq k < N/2$), proving '
                  '$\\mathcal{U}_N$ is a lossless bijection requiring no parity branch.'],
  'key_example': 'For even $N = 6$ ($H = 4, N - H = 2$), bins $0..3$ hold $2 + 2(2) = 6$ reals and reflect $m = 4, 5 '
                 '\\mapsto k = 2, 1$; for odd $N = 5$ ($H = 3, N - H = 2$), bins $0..2$ hold $1 + 2(2) = 5$ reals and '
                 'reflect $m = 3, 4 \\mapsto k = 2, 1$.'},
 {'id': 'FE11-C1',
  'code': 'FE11 · C1',
  'paper': 'FE11',
  'series': 'Fourier',
  'kind': 'corollary',
  'difficulty': 'Easy',
  'layer': 2,
  'title': 'Even/Odd Duality and Overflow-Free Negation',
  'label_short': 'Even/Odd Duality & Safe Negation',
  'plain_summary': "The real and imaginary parts of a real signal's DFT correspond directly to the transforms of its "
                   'circularly even and odd components, and negating bounded imaginary bins is strictly overflow-free.',
  'formal_statement_latex': 'Splitting $x \\in \\mathbb{R}^N$ into circularly even and odd parts $x_e[n] = '
                            '\\frac{1}{2}(x[n] + x[-n \\ \\mathrm{mod}\\ N])$ and $x_o[n] = \\frac{1}{2}(x[n] - x[-n '
                            '\\ \\mathrm{mod}\\ N])$ gives $\\mathrm{Re}(X[k]) = \\mathcal{F}_N(x_e)[k]$ (even) and '
                            '$i\\,\\mathrm{Im}(X[k]) = \\mathcal{F}_N(x_o)[k]$ (odd); under $|\\mathrm{re}_k|, '
                            '|\\mathrm{im}_k| \\leq 10^9$, computing $-\\mathrm{im}_k$ never overflows signed 32- or '
                            '64-bit integers.',
  'deep_explanation': "The real and imaginary parts of a real signal's DFT correspond directly to the transforms of "
                      'its circularly even and odd components, and negating bounded imaginary bins is strictly '
                      'overflow-free.',
  'proof_method': 'DFT linearity, two-for-one packing identity, and integer range check',
  'proof_steps': ['Combine DFT linearity with Hermitian symmetry $X[-k \\ \\mathrm{mod}\\ N] = \\overline{X[k]}$ to '
                  'obtain $\\mathrm{Re}(X[k]) = \\frac{1}{2}(X[k] + X[-k \\ \\mathrm{mod}\\ N]) = '
                  '\\mathcal{F}_N(x_e)[k]$ and $i\\,\\mathrm{Im}(X[k]) = \\frac{1}{2}(X[k] - X[-k \\ \\mathrm{mod}\\ '
                  'N]) = \\mathcal{F}_N(x_o)[k]$.',
                  'Note that packing two real sequences $(x, y)$ into $z = x + iy$ similarly separates '
                  '$\\mathcal{F}_N(x)[k] = \\frac{1}{2}(Z[k] + \\overline{Z[-k \\ \\mathrm{mod}\\ N]})$ and '
                  '$\\mathcal{F}_N(y)[k] = \\frac{1}{2i}(Z[k] - \\overline{Z[-k \\ \\mathrm{mod}\\ N]})$ in one '
                  'complex FFT.',
                  "Since $|\\mathrm{im}_k| \\leq 10^9 < 2^{31} - 1$, negating $\\mathrm{im}_k$ avoids two's-complement "
                  'minimum overflow in both signed 32-bit and 64-bit integers.'],
  'key_example': 'For $x = (1, 2, 0, -1)$, $x_e = (1, 0.5, 0, 0.5)$ transforms to $(2, 1, 0, 1) = \\mathrm{Re}(X)$ and '
                 '$x_o = (0, 1.5, 0, -1.5)$ transforms to $(0, -3i, 0, 3i) = i\\,\\mathrm{Im}(X)$, while '
                 '$|\\mathrm{im}_k| \\leq 10^9 < 2^{31} - 1$ ensures overflow-free negation.'},
 {'id': 'FE14-T1',
  'code': 'FE14 · T1',
  'paper': 'FE14',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'DC-Removal Invariance and Half-Spectrum Optimality',
  'label_short': 'DC Removal & Half-Spectrum Max',
  'plain_summary': 'Subtracting the sample mean zeroes the DC bin without altering any non-DC DFT bin, and Hermitian '
                   'symmetry guarantees that searching $1 \\leq k \\leq \\lfloor N/2 \\rfloor$ finds the global non-DC '
                   'peak.',
  'formal_statement_latex': 'Let $\\tilde{x}_n = x_n - \\bar{x}$ have DFT $\\tilde{X}[k]$. Then $\\tilde{X}[0] = 0$, '
                            '$\\tilde{X}[k] = X[k]$ for all $1 \\leq k \\leq N - 1$, and $P[N - k] = P[k]$, so '
                            'maximizing over $\\{1, \\dots, H\\}$ ($H = \\lfloor N/2 \\rfloor$) locates the global '
                            'non-DC spectral maximum.',
  'deep_explanation': 'Subtracting the sample mean zeroes the DC bin without altering any non-DC DFT bin, and '
                      'Hermitian symmetry guarantees that searching $1 \\leq k \\leq \\lfloor N/2 \\rfloor$ finds the '
                      'global non-DC peak.',
  'proof_method': 'DFT linearity, geometric series cancellation, and Hermitian symmetry',
  'proof_steps': ['By linearity of the DFT, $\\tilde{X}[k] = X[k] - \\bar{x} \\sum_{n=0}^{N-1} W_N^{kn}$.',
                  'At $k = 0$, $\\sum_{n=0}^{N-1} 1 = N$ yields $\\tilde{X}[0] = X[0] - N\\bar{x} = 0$.',
                  'For $1 \\leq k \\leq N - 1$, $W_N^k \\neq 1$ while $W_N^{kN} = 1$, so $\\sum_{n=0}^{N-1} W_N^{kn} = '
                  '(1 - W_N^{kN})/(1 - W_N^k) = 0$, leaving $\\tilde{X}[k] = X[k]$.',
                  'Because $x \\in \\mathbb{R}^N$, Hermitian symmetry gives $X[N - k] = \\overline{X[k]}$ and $P[N - '
                  'k] = P[k]$, so bins $k > H$ duplicate $N - k \\in [1, H]$ while mean removal eliminates DC '
                  'dynamic-range loss in butterfly sums.'],
  'key_example': "Adding DC offset $+10^6$ to $x = (1, 0, -1, 0)$ yields $X'[0] = 4 \\times 10^6$, whereas mean "
                 'removal restores $\\tilde{x} = (1, 0, -1, 0)$ with $\\tilde{X}[0] = 0$, $\\tilde{X}[1] = '
                 '\\tilde{X}[3] = 2$, and peak $k^* = 1 \\in \\{1, 2\\}$.'},
 {'id': 'FE14-T2',
  'code': 'FE14 · T2',
  'paper': 'FE14',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Half-Size Real-Packed Unpacking Identity',
  'label_short': 'Half-Size Real-Packed Unpacking',
  'plain_summary': 'Packing an even-length real sequence into a half-length complex array lets one $(N/2)$-point FFT '
                   'recover $2X[k]$ exactly across the entire half-spectrum.',
  'formal_statement_latex': 'For even $N = 2M$, let $z_j = \\tilde{x}_{2j} + i\\tilde{x}_{2j+1}$ ($0 \\leq j < M$) and '
                            '$Z = \\mathcal{F}_M(z)$. Then for $1 \\leq k < M$, $2X[k] = (Z[k] + \\overline{Z[M - k]}) '
                            '- i W_N^k (Z[k] - \\overline{Z[M - k]})$, and at Nyquist $k = M$, $2X[M] = '
                            '2(\\mathrm{Re}\\,Z[0] - \\mathrm{Im}\\,Z[0])$, preserving $\\mathrm{arg\\,max}$ via '
                            '$|2X[k]|^2 = 4P[k]$.',
  'deep_explanation': 'Packing an even-length real sequence into a half-length complex array lets one $(N/2)$-point '
                      'FFT recover $2X[k]$ exactly across the entire half-spectrum.',
  'proof_method': 'Radix-2 decimation-in-time and Hermitian conjugate separation',
  'proof_steps': ['Let $E[k]$ and $O[k]$ be the $M$-point DFTs of $(\\tilde{x}_{2j})$ and $(\\tilde{x}_{2j+1})$; '
                  'radix-2 decimation-in-time gives $X[k] = E[k] + W_N^k O[k]$, while linearity gives $Z[k] = E[k] + '
                  'iO[k]$.',
                  'Since $\\tilde{x}$ is real, $E[M - k] = \\overline{E[k]}$ and $O[M - k] = \\overline{O[k]}$, so '
                  '$\\overline{Z[M - k]} = E[k] - iO[k]$.',
                  'Add and subtract to isolate $Z[k] + \\overline{Z[M - k]} = 2E[k]$ and $Z[k] - \\overline{Z[M - k]} '
                  '= 2iO[k]$; multiplying the latter by $-iW_N^k$ gives $2W_N^k O[k]$, and summing proves $2X[k]$.',
                  'At $k = M$, $E[M] = \\mathrm{Re}\\,Z[0]$, $O[M] = \\mathrm{Im}\\,Z[0]$, and $W_N^M = -1$ yield '
                  '$2X[M] = 2(\\mathrm{Re}\\,Z[0] - \\mathrm{Im}\\,Z[0])$, and $|2X[k]|^2 = 4P[k]$ preserves the '
                  'maximizing bin identically.'],
  'key_example': 'For $N = 4$ ($M = 2$) and $\\tilde{x} = (1, 0, -1, 0)$, packing gives $z = (1, -1)$ with $Z = (0, '
                 '2)$; at $k = 1$, $2X[1] = (2 + 2) - i(-i)(2 - 2) = 4$ ($X[1] = 2$), and at $k = 2$, $2X[2] = 2(0 - '
                 '0) = 0$.'},
 {'id': 'FE14-T3',
  'code': 'FE14 · T3',
  'paper': 'FE14',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 2,
  'title': 'Bluestein Chirp-z Magnitude Equivalence and Robustness',
  'label_short': 'Bluestein Magnitude & Stability',
  'plain_summary': "For arbitrary $N$, a forward-only Bluestein convolution scales every DFT bin's squared power by "
                   'the exact constant $M^2$, preserving the dominant frequency bin with massive IEEE-754 numerical '
                   'safety.',
  'formal_statement_latex': 'Let $M = 2^{\\lceil \\log_2(2N-1) \\rceil}$, $\\gamma_j = e^{-i\\pi j^2 / N}$ ($0 \\leq j '
                            '< N$), $a_j = \\tilde{x}_j \\gamma_j$ (zero-padded to $M$), and $b_0 = 1$, $b_j = b_{M-j} '
                            '= \\overline{\\gamma_j}$ ($1 \\leq j < N$, zero elsewhere). Then $c = '
                            '\\mathcal{F}_M(\\mathcal{F}_M(a) \\odot \\mathcal{F}_M(b))$ satisfies $c[k] = M \\gamma_k '
                            '\\overline{X[k]}$ and $|c[k]|^2 = M^2 P[k]$ for all $1 \\leq k \\leq H$, with IEEE-754 '
                            'f64 backward error over $10^{12}\\times$ smaller than the $2\\times$ peak margin.',
  'deep_explanation': "For arbitrary $N$, a forward-only Bluestein convolution scales every DFT bin's squared power by "
                      'the exact constant $M^2$, preserving the dominant frequency bin with massive IEEE-754 numerical '
                      'safety.',
  'proof_method': 'Bluestein quadratic identity, forward-FFT inversion trick, and backward error bound',
  'proof_steps': ["Substitute Bluestein's identity $2nk = n^2 + k^2 - (k - n)^2$ into the DFT: $X[k] = \\gamma_k "
                  '\\sum_{n=0}^{N-1} a_n e^{i\\pi (k-n)^2 / N}$.',
                  'Because $|k - n| \\leq N - 1$ and $M \\geq 2N - 1$, $b_{(k-n) \\ \\mathrm{mod}\\ M} = '
                  'e^{i\\pi(k-n)^2 / N}$ has no wrap-around aliasing, so circular convolution gives $(a * b)[k] = '
                  '\\mathcal{F}_M^{-1}(\\mathcal{F}_M(a) \\odot \\mathcal{F}_M(b))[k] = \\overline{\\gamma_k} X[k]$.',
                  'Using $\\mathcal{F}_M(\\overline{Y})[k] = M \\overline{\\mathcal{F}_M^{-1}(Y)[k]}$ with $Y = '
                  '\\mathcal{F}_M(a) \\odot \\mathcal{F}_M(b)$ (replacing the inverse FFT by a forward FFT) gives '
                  '$c[k] = M \\gamma_k \\overline{X[k]}$, so $|\\gamma_k| = 1$ yields $|c[k]|^2 = M^2 P[k]$ without '
                  'chirp demultiplication or $1/M$ scaling.',
                  'In IEEE-754 f64 ($\\varepsilon_{\\mathrm{mach}} \\approx 2.22 \\times 10^{-16}$), Pease FFT '
                  'backward error obeys $\\|\\hat{X} - X\\|_2 = O(\\varepsilon_{\\mathrm{mach}} \\sqrt{\\log '
                  'M}\\|x\\|_2)$, over $10^{12}\\times$ below the $2\\times$ peak margin, precluding tie flips.'],
  'key_example': 'For prime $N = 5$, padding to $M = 16 \\geq 2(5) - 1 = 9$ makes $c = '
                 '\\mathcal{F}_{16}(\\mathcal{F}_{16}(a) \\odot \\mathcal{F}_{16}(b))$ satisfy $|c[k]|^2 = 256 P[k]$ '
                 'for $k \\in \\{1, 2\\}$ without needing an IFFT or final chirp multiplication.'},
 {'id': 'FE14-C1',
  'code': 'FE14 · C1',
  'paper': 'FE14',
  'series': 'Fourier',
  'kind': 'corollary',
  'difficulty': 'Easy',
  'layer': 2,
  'title': 'Complexity Bounds and Pease Butterfly Regularity',
  'label_short': 'O(N log N) Hybrid Pease Complexity',
  'plain_summary': 'The hybrid real-packed Pease FFT and Bluestein pipeline guarantees uniform $O(N \\log N)$ time and '
                   '$\\Theta(N)$ space across both power-of-two and arbitrary signal lengths.',
  'formal_statement_latex': 'For power-of-two $N$, real-packed Pease FFT performs $\\frac{N}{4}\\log_2(N/2)$ complex '
                            'butterflies plus $N/2$ unpacking operations; for general $N$, $M = 2^{\\lceil '
                            '\\log_2(2N-1) \\rceil} < 4N$ bounds Bluestein convolution to three length-$M$ Pease FFTs, '
                            'achieving $O(N \\log N)$ time and $\\Theta(N)$ space uniformly across all $N$.',
  'deep_explanation': 'The hybrid real-packed Pease FFT and Bluestein pipeline guarantees uniform $O(N \\log N)$ time '
                      'and $\\Theta(N)$ space across both power-of-two and arbitrary signal lengths.',
  'proof_method': 'Exact butterfly counting and power-of-two padding bound',
  'proof_steps': ['For $N = 2^m$, the half-size $M = N/2$ radix-2 Pease FFT has $\\log_2(N/2)$ stages of $M/2 = N/4$ '
                  'complex butterflies each, followed by $M = N/2$ unpacking steps.',
                  'For general $N$, the smallest power of two $M \\geq 2N - 1$ satisfies $M < 2(2N - 1) < 4N$.',
                  'Three length-$M$ Pease FFTs therefore execute in $O(M \\log M) = O(N \\log N)$ time and $\\Theta(M) '
                  '= \\Theta(N)$ memory uniformly for all $N$.'],
  'key_example': 'At $N = 1024$, real-packed Pease FFT performs $256 \\times 9 = 2304$ butterflies plus $512$ '
                 'unpacking ops; at non-power-of-two $N = 1023$, Bluestein uses $M = 2048 < 4N$ with three '
                 'length-$2048$ Pease FFTs.'},
 {'id': 'FE18-T1',
  'code': 'FE18 · T1',
  'paper': 'FE18',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Period-Folding Reduction and Exact Integer Fast Paths',
  'label_short': 'GCD Period Folding & Fast Paths',
  'plain_summary': 'Summing samples separated by the reduced period $m = N/\\mathrm{gcd}(N, k)$ collapses an $N$-point '
                   'DFT bin into an exact $m$-point bin with zero-float integer formulas whenever $m \\in \\{1, 2, '
                   '4\\}$.',
  'formal_statement_latex': "With $g = \\mathrm{gcd}(N, k)$, $m = N/g$, $k' = k/g$, and $y_j = \\sum_{q=0}^{g-1} "
                            "x_{qm+j}$, $X[k] = \\sum_{j=0}^{m-1} y_j e^{-i 2\\pi k' j / m}$. In particular, "
                            '$|X[k]|^2$ admits exact integer expressions for (1) $k = 0$: $(\\sum x_n)^2$; (2) $m = '
                            '2$: $(y_0 - y_1)^2$; and (3) $m = 4$: $(y_0 - y_2)^2 + (y_1 - y_3)^2$.',
  'deep_explanation': 'Summing samples separated by the reduced period $m = N/\\mathrm{gcd}(N, k)$ collapses an '
                      '$N$-point DFT bin into an exact $m$-point bin with zero-float integer formulas whenever $m \\in '
                      '\\{1, 2, 4\\}$.',
  'proof_method': 'Quotient-remainder folding and roots-of-unity specialization',
  'proof_steps': ["Write $n = qm + j$ ($0 \\leq q < g, 0 \\leq j < m$) and substitute $k/N = k'/m$ together with "
                  "$e^{-i 2\\pi k' q} = 1$: $X[k] = \\sum_{j=0}^{m-1} \\left(\\sum_{q=0}^{g-1} x_{qm+j}\\right) e^{-i "
                  "2\\pi k' j / m} = \\sum_{j=0}^{m-1} y_j e^{-i 2\\pi k' j / m}$.",
                  'For $k = 0$ ($m = 1$), $X[0] = \\sum_{n=0}^{N-1} x_n$, giving $|X[0]|^2 = (\\sum x_n)^2$.',
                  "For $m = 2$, $\\mathrm{gcd}(k', 2) = 1$ and $k \\leq N/2$ force $k' = 1$, so $e^{-i\\pi j} = "
                  '(-1)^j$ yields $X[N/2] = y_0 - y_1$ and $|X[N/2]|^2 = (y_0 - y_1)^2$.',
                  "For $m = 4$, $\\mathrm{gcd}(k', 4) = 1$ and $k' \\leq 2$ force $k' = 1$, so $e^{-i\\pi j / 2} \\in "
                  '\\{1, -i, -1, i\\}$ yields $X[N/4] = (y_0 - y_2) - i(y_1 - y_3)$ and $|X[N/4]|^2 = (y_0 - y_2)^2 + '
                  '(y_1 - y_3)^2$.'],
  'key_example': 'For $N = 8, k = 2$, $g = 2, m = 4$ folds $x = (1, 2, 0, -1, 3, 1, 2, 0)$ into $y = (4, 3, 2, -1)$, '
                 'yielding $|X[2]|^2 = (4 - 2)^2 + (3 - (-1))^2 = 20$ with zero floating-point operations.'},
 {'id': 'FE18-T2',
  'code': 'FE18 · T2',
  'paper': 'FE18',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Goertzel Recurrence Equivalence and Quadratic Power',
  'label_short': 'Goertzel IIR Recurrence Equivalence',
  'plain_summary': "Goertzel's purely real second-order IIR recurrence computes exact single-bin spectral power $s_1^2 "
                   '+ s_2^2 - c s_1 s_2$ using one cosine constant and two scalar state variables.',
  'formal_statement_latex': "For real $(y_0, \\dots, y_{m-1})$, $\\omega = 2\\pi k' / m$, and $c = 2\\cos(\\omega) = "
                            'e^{i\\omega} + e^{-i\\omega}$, the recurrence $s[n] = y_n + c s[n-1] - s[n-2]$ satisfies '
                            '$u[n] := s[n] - e^{-i\\omega} s[n-1] = \\sum_{r=0}^n y_r e^{i\\omega(n-r)}$ for all $0 '
                            '\\leq n < m$; hence $X[k] = e^{i\\omega} s_1 - s_2$ and $P = s_1^2 + s_2^2 - c s_1 s_2 = '
                            '|X[k]|^2 \\geq 0$.',
  'deep_explanation': "Goertzel's purely real second-order IIR recurrence computes exact single-bin spectral power "
                      '$s_1^2 + s_2^2 - c s_1 s_2$ using one cosine constant and two scalar state variables.',
  'proof_method': 'Mathematical induction and z-domain pole-zero cancellation',
  'proof_steps': ['Induct on $n$: at $n = 0$, $s[0] = y_0$ and $s[-1] = 0$ give $u[0] = y_0$; assuming the hypothesis '
                  'for $n - 1$, substitute $s[n]$ and $c - e^{-i\\omega} = e^{i\\omega}$ to obtain $u[n] = y_n + '
                  'e^{i\\omega}(s[n-1] - e^{-i\\omega} s[n-2]) = y_n + e^{i\\omega} u[n-1] = \\sum_{r=0}^n y_r '
                  'e^{i\\omega(n-r)}$.',
                  'Equivalently in the $z$-domain, $H(z) = (1 - e^{-i\\omega} z^{-1})/(1 - cz^{-1} + z^{-2}) = (1 - '
                  'e^{i\\omega} z^{-1})^{-1}$ cancels the conjugate pole at $e^{-i\\omega}$.',
                  "At $n = m - 1$, $e^{i\\omega m} = e^{i 2\\pi k'} = 1$ implies $u[m - 1] = e^{-i\\omega} "
                  '\\sum_{r=0}^{m-1} y_r e^{-i\\omega r} = e^{-i\\omega} X[k]$, so $X[k] = e^{i\\omega} s_1 - s_2$.',
                  'Since $s_1, s_2 \\in \\mathbb{R}$ and $|e^{-i\\omega}| = 1$, $|X[k]|^2 = (s_1 - s_2 \\cos\\omega)^2 '
                  '+ (s_2 \\sin\\omega)^2 = s_1^2 + s_2^2 - c s_1 s_2 = P \\geq 0$ (clamping $\\max(0, P)$ guards '
                  'against tiny $-10^{-15}$ round-off at zero power).'],
  'key_example': "For $m = 3, k' = 1, y = (1, 0, -1)$, $\\omega = 2\\pi/3$ and $c = -1$ yield $s[0] = 1$, $s[1] = -1$, "
                 '$s[2] = -1$, giving $P = (-1)^2 + (-1)^2 - (-1)(-1)(-1) = 3 = |1 - e^{-i 4\\pi/3}|^2$.'},
 {'id': 'FE18-C1',
  'code': 'FE18 · C1',
  'paper': 'FE18',
  'series': 'Fourier',
  'kind': 'corollary',
  'difficulty': 'Easy',
  'layer': 2,
  'title': 'Complexity, FFT Crossover, and Precision Margin',
  'label_short': 'Crossover & f64 Precision Margin',
  'plain_summary': 'Period folding minimizes both multiply count and marginally stable IIR drift while all output '
                   'powers stay orders of magnitude inside IEEE-754 double-precision exact integer range.',
  'formal_statement_latex': 'Period-folded Goertzel executes $m = N / \\mathrm{gcd}(N, k)$ real multiplications and '
                            '$2m$ additions (versus $2N$ multiplications for direct complex DFT and $\\Theta(N \\log '
                            'N)$ for an FFT, winning for $K \\ll \\log_2 N$ bins); under $N \\leq 4{,}096$ and $|x_n| '
                            '\\leq 1{,}000$, $|X[k]|^2 \\leq 1.68 \\times 10^{13} < 2^{53}$, fitting strictly within '
                            'IEEE-754 f64 exact integer range.',
  'deep_explanation': 'Period folding minimizes both multiply count and marginally stable IIR drift while all output '
                      'powers stay orders of magnitude inside IEEE-754 double-precision exact integer range.',
  'proof_method': 'Operation counting, Cauchy-Schwarz bound, and IIR drift reduction',
  'proof_steps': ['Count arithmetic in the folded loop: $m$ steps require $m$ real multiplications and $2m$ additions, '
                  'halving direct complex DFT multiplications even when $g = 1$ and outperforming an $N$-point FFT '
                  'whenever tracking $K \\ll \\log_2 N$ bins.',
                  'Apply Cauchy-Schwarz to bound $|X[k]|^2 \\leq N \\sum_{n=0}^{N-1} x_n^2 \\leq 4096^2 \\cdot 10^6 '
                  '\\approx 1.678 \\times 10^{13} \\ll 2^{53} \\approx 9.007 \\times 10^{15}$, well inside the exact '
                  'integer precision of IEEE-754 binary64.',
                  'Period folding shrinks the marginally stable IIR resonator length from $N$ to $m$, keeping $O(m^2 '
                  '\\varepsilon_{\\mathrm{mach}})$ drift far below the $0.15$ half-integer rounding margin.'],
  'key_example': 'At $N = 4096$ and $k = 512$ ($g = 512$), folding reduces the resonator from $4096$ steps to just $m '
                 '= 8$ multiplications, while $|X[k]|^2 \\leq 1.678 \\times 10^{13} \\ll 2^{53}$.'},
 {'id': 'XE17-T1',
  'code': 'XE17 · T1',
  'paper': 'XE17',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Convex-Hull Bounds, Invariance, and Optimality',
  'label_short': 'Centroid Bounds, Invariance & L2 Min',
  'plain_summary': 'The discrete spectral centroid lies in $[0, N-1]$, is invariant to amplitude scaling, shifts '
                   'linearly under bin translation, and uniquely minimizes power-weighted squared frequency error.',
  'formal_statement_latex': 'For every $P \\in \\mathbb{Z}_{\\geq 0}^N$ with $D > 0$: (1) $0 \\leq C(P) \\leq N - 1$, '
                            'attaining $0$ iff $P_k = 0$ for all $k \\geq 1$ and $N - 1$ iff $P_k = 0$ for all $k < N '
                            '- 1$; (2) $C(\\alpha P) = C(P)$ for all $\\alpha > 0$, and zero-padded bin-shifting by '
                            '$\\Delta \\in \\mathbb{Z}_{\\geq 0}$ gives $C(S_\\Delta P) = C(P) + \\Delta$; (3) $C(P)$ '
                            'uniquely minimizes $J(\\mu) = \\sum_{k=0}^{N-1} P_k (k - \\mu)^2$ with minimal value '
                            '$J(C) = D \\sigma_f^2$ (spectral spread).',
  'deep_explanation': 'The discrete spectral centroid lies in $[0, N-1]$, is invariant to amplitude scaling, shifts '
                      'linearly under bin translation, and uniquely minimizes power-weighted squared frequency error.',
  'proof_method': 'Convex combination weights and quadratic bias-variance decomposition',
  'proof_steps': ['Set normalized weights $w_k = P_k / D \\geq 0$ ($\\sum w_k = 1$) so $C(P) = \\sum_{k=0}^{N-1} w_k '
                  'k$ is a convex combination of $\\{0, \\dots, N - 1\\}$, giving $0 \\leq C(P) \\leq N - 1$ with '
                  'boundary equalities iff all weight sits at $k = 0$ or $k = N - 1$.',
                  'Scaling every power by $\\alpha > 0$ cancels identically in $C(\\alpha P) = (\\alpha U) / (\\alpha '
                  'D) = C(P)$.',
                  'Shifting bin indices by $\\Delta$ yields $C(S_\\Delta P) = \\sum_{k=0}^{N-1} (k + \\Delta) P_k / D '
                  '= C(P) + \\Delta$.',
                  'Expand $J(\\mu)$ around $C = U/D$: $J(\\mu) = J(C) + 2(C - \\mu) \\sum_{k=0}^{N-1} P_k (k - C) + '
                  'D(C - \\mu)^2$; since $\\sum P_k(k - C) = U - DC = 0$ and $D > 0$, $J(\\mu)$ is uniquely minimized '
                  'at $\\mu = C(P)$.'],
  'key_example': 'For $P = (0, 2, 6, 2)$ ($D = 10, U = 20$), $C(P) = 2 \\in [0, 3]$, $C(5P) = 2$, $C(S_3 P) = 5$, and '
                 '$J(\\mu) = \\sum P_k(k - \\mu)^2$ achieves its unique minimum $J(2) = 4$ at $\\mu = 2$.'},
 {'id': 'XE17-T2',
  'code': 'XE17 · T2',
  'paper': 'XE17',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Canonical Uniqueness and Lamé Complexity Bound',
  'label_short': 'GCD Uniqueness & 65-Step Lamé Bound',
  'plain_summary': 'Dividing $U$ and $D$ by $\\mathrm{gcd}(U, D)$ yields a unique canonical reduced fraction '
                   '(automatically handling $0/1$) in at most $65$ Euclidean divisions under XE17 constraints.',
  'formal_statement_latex': 'For any $U \\in \\mathbb{Z}_{\\geq 0}$ and $D \\in \\mathbb{Z}_{>0}$, $(p, q) = (U/g, '
                            'D/g)$ with $g = \\mathrm{gcd}(U, D)$ is the unique coprime pair ($q \\geq 1$) satisfying '
                            '$p/q = U/D$, mapping $U = 0$ automatically to $(0, 1)$; under XE17 bounds, Euclidean '
                            'reduction takes at most $65$ divisions, yielding $\\Theta(N + \\log D)$ worst-case time.',
  'deep_explanation': 'Dividing $U$ and $D$ by $\\mathrm{gcd}(U, D)$ yields a unique canonical reduced fraction '
                      '(automatically handling $0/1$) in at most $65$ Euclidean divisions under XE17 constraints.',
  'proof_method': "Euclid's lemma and Lamé's Fibonacci bound",
  'proof_steps': ['When $U = 0$, $g = \\mathrm{gcd}(0, D) = D > 0$, yielding $(0/D, D/D) = (0, 1)$ branchlessly.',
                  'For general $U \\geq 0$, dividing by $g = \\mathrm{gcd}(U, D)$ ensures $\\mathrm{gcd}(p, q) = 1$ '
                  "and $q \\geq 1$; if another coprime pair $(p', q')$ satisfies $p' q = p q'$, Euclid's lemma forces "
                  "$q \\mid q'$ and $q' \\mid q$, so $q' = q$ and $p' = p$.",
                  "By Lamé's theorem, $t$ iterations of $(a, b) \\leftarrow (b, a \\ \\mathrm{mod}\\ b)$ require $b "
                  '\\geq F_{t+1}$ ($F_1 = F_2 = 1$).',
                  'Because $D \\leq 32{,}768 \\cdot 10^9 = 3.2768 \\times 10^{13} < F_{67} = 4.495 \\times 10^{13}$ '
                  '($F_{66} = 2.778 \\times 10^{13}$), at most $65$ modulo steps occur ($\\leq \\lfloor '
                  '\\log_\\phi(\\sqrt{5}D) \\rfloor$, $\\phi = (1 + \\sqrt{5})/2$), giving $\\Theta(N + \\log D)$ '
                  'time.'],
  'key_example': 'When $U = 0, D = 100$, $\\mathrm{gcd}(0, 100) = 100$ outputs `0/1` without branching; even at '
                 "maximal $D = 3.2768 \\times 10^{13} < F_{67}$, Euclid's algorithm finishes in at most $65$ "
                 'divisions.'},
 {'id': 'XE17-T3',
  'code': 'XE17 · T3',
  'paper': 'XE17',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 2,
  'title': 'Overflow Bounds and Insufficiency of IEEE-754 f64',
  'label_short': 'Integer Bounds & f64 Insufficiency',
  'plain_summary': 'Exact 64- or 128-bit integer arithmetic is completely overflow-free for XE17, whereas IEEE-754 '
                   'double precision both truncates $U_{\\max}$ and collapses distinct valid rational centroids.',
  'formal_statement_latex': 'Under XE17 bounds ($N \\leq 2^{15}$, $P_k \\leq 10^9$), $D \\leq 3.277 \\times 10^{13} < '
                            '2^{45}$ and $U \\leq 5.369 \\times 10^{17} < 2^{59} < 2^{63} - 1$, ensuring overflow-free '
                            '64- and 128-bit integer execution; conversely, IEEE-754 f64 cannot faithfully represent '
                            '$U_{\\max}$ nor separate distinct valid centroids.',
  'deep_explanation': 'Exact 64- or 128-bit integer arithmetic is completely overflow-free for XE17, whereas IEEE-754 '
                      'double precision both truncates $U_{\\max}$ and collapses distinct valid rational centroids.',
  'proof_method': 'Extremal moment evaluation and Farey-gap comparison against machine epsilon',
  'proof_steps': ['At worst-case $P_k = 10^9$ and $N = 32{,}768$, $D_{\\max} = 32{,}768 \\times 10^9 = 3.2768 \\times '
                  '10^{13} < 2^{45}$.',
                  'Simultaneously $U_{\\max} = \\frac{32{,}767 \\times 32{,}768}{2} \\cdot 10^9 \\approx 5.369 \\times '
                  '10^{17} < 2^{59} < 2^{63} - 1$, guaranteeing overflow-free 64-bit and 128-bit integer accumulation.',
                  'IEEE-754 binary64 represents integers exactly only up to $2^{53} \\approx 9.007 \\times 10^{15} < '
                  'U_{\\max}$, losing up to $6$ low bits of $U$.',
                  'Distinct reduced centroids with $q_1, q_2 \\leq D_{\\max}$ can differ by $1/(q_1 q_2) \\geq '
                  '1/D_{\\max}^2 \\approx 9.31 \\times 10^{-28} \\ll \\varepsilon_{\\mathrm{mach}} \\approx 2.22 '
                  '\\times 10^{-16}$, proving exact integer reduction is indispensable.'],
  'key_example': 'With all $32{,}768$ bins set to $10^9$, $U_{\\max} \\approx 5.369 \\times 10^{17} > 2^{53}$ loses 6 '
                 'low bits in f64, and distinct valid rational centroids can lie as close as $9.31 \\times 10^{-28} '
                 '\\ll 2.22 \\times 10^{-16}$.'},
 {'id': 'FM03-T1',
  'code': 'FM03 · T1',
  'paper': 'FM03',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 2,
  'title': 'Spectral Convolution and Dirichlet Superposition',
  'label_short': '3-Point Hann Spectral Convolution',
  'plain_summary': 'Time-domain periodic Hann windowing is algebraically identical to a three-point frequency-domain '
                   'stencil on the unwindowed DFT, eliminating time-domain cosine tables entirely.',
  'formal_statement_latex': 'For any $x \\in \\mathbb{C}^N$ ($N \\geq 4$), the Hann-windowed DFT satisfies the exact '
                            'three-point spectral recurrence $Y[k] = \\frac{1}{2} X[k] - \\frac{1}{4}(X[\\langle k - 1 '
                            '\\rangle_N] + X[\\langle k + 1 \\rangle_N])$, and equivalently the DTFT of $w[n]$ is '
                            '$W(\\omega) = \\frac{1}{2} D_N(\\omega) - \\frac{1}{4} D_N(\\omega - 2\\pi/N) - '
                            '\\frac{1}{4} D_N(\\omega + 2\\pi/N)$ where $D_N(\\omega) = \\sum_{n=0}^{N-1} e^{-i\\omega '
                            'n} = e^{-i\\omega(N-1)/2} \\frac{\\sin(N\\omega/2)}{\\sin(\\omega/2)}$.',
  'deep_explanation': 'Time-domain periodic Hann windowing is algebraically identical to a three-point '
                      'frequency-domain stencil on the unwindowed DFT, eliminating time-domain cosine tables entirely.',
  'proof_method': 'Euler expansion of cosine window and frequency-shift modulation',
  'proof_steps': ["Expand the periodic Hann window via Euler's identity: $w[n] = \\frac{1}{2} - \\frac{1}{4} W_N^{-n} "
                  '- \\frac{1}{4} W_N^n$.',
                  'Substitute into $Y[k] = \\sum_{n=0}^{N-1} x_n w[n] W_N^{kn}$ and use $W_N^{Nn} = 1$ to obtain $Y[k] '
                  '= \\frac{1}{2} X[k] - \\frac{1}{4}(X[\\langle k - 1 \\rangle_N] + X[\\langle k + 1 \\rangle_N])$.',
                  'Replace $W_N^{kn}$ by $e^{-i\\omega n}$ with $x_n \\equiv 1$ to derive the shifted Dirichlet kernel '
                  'superposition $W(\\omega) = \\frac{1}{2} D_N(\\omega) - \\frac{1}{4} D_N(\\omega - 2\\pi/N) - '
                  '\\frac{1}{4} D_N(\\omega + 2\\pi/N)$.',
                  'Multiply by $4$ to obtain $4Y[k] = 2(2X[k]) - (2X[k-1] + 2X[k+1])$; the positive factor $4$ cancels '
                  'in both $\\mathrm{arg\\,max} |4Y[k]|$ and $|4Y[k^*]|/(4S_{\\max})$, leaving $k^*$ and $R$ '
                  'invariant.'],
  'key_example': 'For $N = 4$, $x = (1, 1, 1, 1)$ ($X = (4, 0, 0, 0)$) yields $Y = (2, -1, 0, -1)$ directly from the '
                 'three-point stencil, matching the DFT of $x \\cdot w = (0, 0.5, 1, 0.5)$ identically.'},
 {'id': 'FM03-T2',
  'code': 'FM03 · T2',
  'paper': 'FM03',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Cubic Sidelobe Roll-Off and −31.47 dB PSLR',
  'label_short': 'O(|nu|^-3) Roll-Off & -31.47 dB PSLR',
  'plain_summary': 'Adjacent shifted Dirichlet kernels cancel their $O(|\\nu|^{-1})$ tails to give the Hann window '
                   '$O(|\\nu|^{-3})$ cubic roll-off, main-lobe nulls at $\\pm 2$ bins, and $-31.47$ dB peak sidelobes.',
  'formal_statement_latex': 'With bin offset $\\nu = N\\omega / (2\\pi)$, the normalized Hann kernel satisfies '
                            '$\\lim_{N \\to \\infty} \\frac{|W(2\\pi\\nu/N)|}{W(0)} = '
                            '\\left|\\frac{\\sin(\\pi\\nu)}{\\pi\\nu(1 - \\nu^2)}\\right| = O(|\\nu|^{-3})$, having '
                            'first nulls at $\\nu = \\pm 2$ and peak sidelobe $-31.47$ dB (versus $-13.26$ dB for '
                            '$w_{\\mathrm{rect}}$).',
  'deep_explanation': 'Adjacent shifted Dirichlet kernels cancel their $O(|\\nu|^{-1})$ tails to give the Hann window '
                      '$O(|\\nu|^{-3})$ cubic roll-off, main-lobe nulls at $\\pm 2$ bins, and $-31.47$ dB peak '
                      'sidelobes.',
  'proof_method': 'Asymptotic Dirichlet kernel cancellation and extremum calculation',
  'proof_steps': ['Compute $W(0) = \\sum_{n=0}^{N-1} w[n] = N/2$ and substitute $\\omega = 2\\pi\\nu/N$: shifting '
                  '$\\omega$ by $\\pm 2\\pi/N$ negates both $\\sin(N\\omega/2)$ and $e^{-i\\omega(N-1)/2}$ (up to '
                  '$e^{\\pm i\\pi/N} \\to 1$), so the two sign flips cancel.',
                  'Divide the superposition by $N/2$ and take $N \\to \\infty$: '
                  '$\\left|\\frac{\\sin(\\pi\\nu)}{\\pi}\\left(\\frac{1}{\\nu} - \\frac{1}{2(\\nu - 1)} - '
                  '\\frac{1}{2(\\nu + 1)}\\right)\\right| = \\left|\\frac{\\sin(\\pi\\nu)}{\\pi\\nu(1 - '
                  '\\nu^2)}\\right|$.',
                  'Observe that leading $\\nu^{-1}$ tails cancel identically, accelerating decay from $O(|\\nu|^{-1})$ '
                  '($-6$ dB/octave) to $O(|\\nu|^{-3})$ ($-18$ dB/octave), while removable zeros at $\\nu = \\pm 1$ '
                  'leave main-lobe nulls at $\\nu = \\pm 2$ (explaining the exclusion $|k - k^*| \\leq 2$).',
                  'Maximize the normalized magnitude on $(2, 3)$ to locate the first sidelobe peak at $\\nu_1 \\approx '
                  '2.3619$ with $20\\log_{10}(0.02671) \\approx -31.47$ dB (versus $-13.26$ dB at $|\\nu| \\approx '
                  '1.430$ for $w_{\\mathrm{rect}}$).'],
  'key_example': 'The Hann window places first nulls at $\\nu = \\pm 2$ and suppresses its highest sidelobe (at '
                 "$\\nu_1 \\approx 2.3619$) to $0.02671$ ($-31.47$ dB), beating the rectangular window's $-13.26$ dB "
                 'sidelobe by $18.21$ dB.'},
 {'id': 'FM03-L1',
  'code': 'FM03 · L1',
  'paper': 'FM03',
  'series': 'Fourier',
  'kind': 'lemma',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Half-Size Real-FFT Unpacking and Boundary Closure',
  'label_short': 'Real-FFT Unpacking & Nyquist Closure',
  'plain_summary': 'Half-size real-FFT unpacking recovers $2X[0..M]$ in one $M$-point FFT, and the conjugate boundary '
                   '$2X[M+1] = \\overline{2X[M-1]}$ closes the three-point Hann stencil right through Nyquist.',
  'formal_statement_latex': 'Let $Z$ be the $M$-point DFT of $z[j] = x_{2j} + i x_{2j+1}$ ($M = N/2$). For $1 \\leq k '
                            '< M$, $2X[k] = (Z[k] + \\overline{Z[M - k]}) - i W_N^k (Z[k] - \\overline{Z[M - k]})$, '
                            'with $2X[0] = 2(\\mathrm{Re}\\,Z[0] + \\mathrm{Im}\\,Z[0])$, $2X[M] = '
                            '2(\\mathrm{Re}\\,Z[0] - \\mathrm{Im}\\,Z[0])$, and $2X[M + 1] = \\overline{2X[M - 1]}$.',
  'deep_explanation': 'Half-size real-FFT unpacking recovers $2X[0..M]$ in one $M$-point FFT, and the conjugate '
                      'boundary $2X[M+1] = \\overline{2X[M-1]}$ closes the three-point Hann stencil right through '
                      'Nyquist.',
  'proof_method': 'Even/odd DFT separation and Hermitian mirror boundary closure',
  'proof_steps': ['Write $Z[k] = E[k] + iO[k]$ from the $M$-point even/odd real DFTs; Hermitian symmetry gives '
                  '$\\overline{Z[M - k]} = E[k] - iO[k]$.',
                  'Solve for $2E[k] = Z[k] + \\overline{Z[M - k]}$ and $2O[k] = -i(Z[k] - \\overline{Z[M - k]})$, then '
                  'substitute into $2X[k] = 2E[k] + W_N^k (2O[k])$ for $1 \\leq k < M$.',
                  'Evaluate endpoints via $W_N^0 = 1$ and $W_N^M = -1$ to obtain $2X[0]$ and $2X[M]$.',
                  'Use realness of $x$ to set $X[M + 1] = X[N - (M - 1)] = \\overline{X[M - 1]}$, supplying the right '
                  'neighbor needed to evaluate the three-point Hann stencil at Nyquist $k = M$.'],
  'key_example': 'For $N = 8$ ($M = 4$), a single 4-point FFT on $z[j] = x_{2j} + i x_{2j+1}$ unpacks $2X[0..4]$ and '
                 'closes bin $k = 4$ via $2X[5] = \\overline{2X[3]}$ to compute $4Y[4] = 2(2X[4]) - (2X[3] + '
                 '\\overline{2X[3]})$.'},
 {'id': 'FM09-T1',
  'code': 'FM09 · T1',
  'paper': 'FM09',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Hermitian Symmetry and Half-Size Framed Equivalence',
  'label_short': 'Framed Hermitian & Hann Stencil',
  'plain_summary': 'Each STFT frame reduces to a half-size $M$-point real FFT followed by a three-point '
                   'frequency-domain Hann stencil that preserves the dominant spectral bin identically.',
  'formal_statement_latex': 'For every frame $f \\in \\{0, \\dots, F - 1\\}$ of real $x \\in \\mathbb{R}^N$: (1) '
                            '$Y_f[W - k] = \\overline{Y_f[k]}$ for $1 \\leq k < W$, so $\\max_{1 \\leq k < W} P_f[k] = '
                            '\\max_{k \\in \\mathcal{K}_W} P_f[k]$; (2) unpacking $2X_f[0..M]$ from the $M$-point DFT '
                            '$Z_f$ of $z_f[j] = x[fH + 2j] + i x[fH + 2j + 1]$ with $2X_f[M + 1] = \\overline{2X_f[M - '
                            '1]}$ yields $4Y_f[k] = 2(2X_f[k]) - (2X_f[k - 1] + 2X_f[k + 1])$ identically on '
                            '$\\mathcal{K}_W$ and preserves $k_f^*$.',
  'deep_explanation': 'Each STFT frame reduces to a half-size $M$-point real FFT followed by a three-point '
                      'frequency-domain Hann stencil that preserves the dominant spectral bin identically.',
  'proof_method': 'Framewise conjugation, half-size real unpacking, and Euler Hann convolution',
  'proof_steps': ['Since $x[fH + n]w[n] \\in \\mathbb{R}$ and $W_W^{(W-k)n} = \\overline{W_W^{kn}}$, conjugating '
                  '$Y_f[k]$ gives $Y_f[W - k] = \\overline{Y_f[k]}$ and $P_f[W - k] = P_f[k]$, so restricting to '
                  '$\\mathcal{K}_W = \\{1, \\dots, M\\}$ omits no distinct non-DC power.',
                  'Decompose $Z_f[k] = E_f[k] + iO_f[k]$ and use conjugate symmetry to obtain $2E_f[k] = Z_f[k] + '
                  '\\overline{Z_f[M - k]}$ and $2O_f[k] = -i(Z_f[k] - \\overline{Z_f[M - k]})$, recovering $2X_f[k] = '
                  '2E_f[k] + W_W^k (2O_f[k])$ for $0 \\leq k \\leq M$ plus $2X_f[M + 1] = \\overline{2X_f[M - 1]}$.',
                  'Substitute $w[n] = \\frac{1}{2} - \\frac{1}{4}(W_W^{-n} + W_W^n)$ into $Y_f[k]$ to obtain $Y_f[k] = '
                  '\\frac{1}{2} X_f[k] - \\frac{1}{4}(X_f[k - 1] + X_f[k + 1])$ (mod $W$), and multiply by $4$ to '
                  'reach $4Y_f[k] = 2(2X_f[k]) - (2X_f[k-1] + 2X_f[k+1])$.',
                  'Because $|4Y_f[k]|^2 = 16 P_f[k]$ and $\\sqrt{\\cdot}$ is strictly increasing on $[0, \\infty)$, '
                  'maximizing either $|4Y_f[k]|$ (Python) or $|4Y_f[k]|^2$ (Rust) recovers the exact ridge bin '
                  '$k_f^*$.'],
  'key_example': 'For a length-$W = 8$ ($M = 4$) frame, evaluating $4Y_f[k] = 2(2X_f[k]) - (2X_f[k-1] + 2X_f[k+1])$ '
                 'over $k \\in \\{1, 2, 3, 4\\}$ with $2X_f[5] = \\overline{2X_f[3]}$ scales $|4Y_f[k]|^2 = 16 P_f[k]$ '
                 'and finds $k_f^*$ with half-length FFTs and no square roots.'},
 {'id': 'FM09-T2',
  'code': 'FM09 · T2',
  'paper': 'FM09',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Heisenberg–Gabor Bound and 50% Overlap COLA',
  'label_short': 'Heisenberg-Gabor & 50% Hann COLA',
  'plain_summary': 'Time and frequency resolution satisfy the Heisenberg-Gabor limit ($\\Delta t \\cdot \\Delta f = 4$ '
                   'for discrete Hann frames), while 50%-overlapped Hann windows partition unity exactly for COLA '
                   'reconstruction.',
  'formal_statement_latex': "For any unit-norm window $g \\in L^2(\\mathbb{R})$ with $tg, g' \\in L^2(\\mathbb{R})$, "
                            'its temporal and frequency standard deviations satisfy $\\sigma_t \\sigma_\\omega \\geq '
                            '\\frac{1}{2}$; discretely, a length-$W$ Hann frame at rate $f_s$ has span $\\Delta t = W '
                            '/ f_s$ and main-lobe width $\\Delta f = 4 f_s / W$ enforcing $\\Delta t \\cdot \\Delta f '
                            '= 4$, and at $50\\%$ overlap ($H = M = W/2$) obeys the constant-overlap-add (COLA) '
                            'identity $\\sum_{f \\in \\mathbb{Z}} w[n - fM] \\equiv 1$.',
  'deep_explanation': 'Time and frequency resolution satisfy the Heisenberg-Gabor limit ($\\Delta t \\cdot \\Delta f = '
                      '4$ for discrete Hann frames), while 50%-overlapped Hann windows partition unity exactly for '
                      'COLA reconstruction.',
  'proof_method': 'Plancherel identity, integration by parts, Cauchy-Schwarz, and half-period cosine cancellation',
  'proof_steps': ["Center $g$ at zero mean so Plancherel's theorem gives $\\sigma_\\omega^2 = \\int |g'(t)|^2 dt$.",
                  'Integrate $t |g(t)|^2$ by parts and apply Cauchy-Schwarz: $1 = \\int |g(t)|^2 dt = -2 \\mathrm{Re} '
                  "\\int t g(t) \\overline{g'(t)} dt \\leq 2 \\sigma_t \\sigma_\\omega$, proving $\\sigma_t "
                  '\\sigma_\\omega \\geq 1/2$.',
                  'Discretely, bin spacing $f_s / W$ and the $\\pm 2$-bin Hann main lobe give $\\Delta f = 4 f_s / W$ '
                  'and time-bandwidth product $\\Delta t \\cdot \\Delta f = (W/f_s)(4f_s/W) = 4$.',
                  'At $H = M = W/2$, every sample $n$ lies inside two overlapping windows at offsets $r = n \\ '
                  '\\mathrm{mod}\\ M$ and $r + M$, summing to $w[r] + w[r + M] = 1 - \\frac{1}{2}(\\cos(2\\pi r/W) + '
                  '\\cos(2\\pi r/W + \\pi)) = 1$.'],
  'key_example': 'At $f_s = 16{,}000$ Hz and $W = 256$, $\\Delta t = 16$ ms and $\\Delta f = 250$ Hz satisfy $\\Delta '
                 't \\cdot \\Delta f = 4$, while $50\\%$ overlap ($H = 128$) satisfies $w[r] + w[r + 128] = 1$ '
                 'identically for every $r$.'},
 {'id': 'FM09-L1',
  'code': 'FM09 · L1',
  'paper': 'FM09',
  'series': 'Fourier',
  'kind': 'lemma',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Peak-Tracking Stability and Complexity',
  'label_short': 'Ridge Stability & O(FW log W) Time',
  'plain_summary': 'Framed half-size radix-2 FFT processing runs in $\\Theta(FW \\log W)$ time and its IEEE-754 '
                   'backward error is over twelve orders of magnitude smaller than the $1.8\\times$ peak separation '
                   'margin.',
  'formal_statement_latex': 'Under the $1.8\\times$ power separation margin, double-precision FFT evaluation recovers '
                            'the exact trajectory $(k_0^*, \\dots, k_{F-1}^*)$ in $\\Theta(FW \\log W)$ arithmetic '
                            'operations.',
  'deep_explanation': 'Framed half-size radix-2 FFT processing runs in $\\Theta(FW \\log W)$ time and its IEEE-754 '
                      'backward error is over twelve orders of magnitude smaller than the $1.8\\times$ peak separation '
                      'margin.',
  'proof_method': 'Framewise flop counting and radix-2 backward error bounding',
  'proof_steps': ['Each frame executes one $M$-point radix-2 FFT ($M = W/2$), half-spectrum unpacking, and 3-point '
                  'Hann convolution in $\\Theta(W \\log W)$ flops.',
                  'Summing across $F \\leq 2{,}047$ complete frames gives $\\Theta(FW \\log W)$ total operations '
                  '(streaming in $O(N + W)$ space in Rust and $\\Theta(FW)$ vectorized space in Python).',
                  'By radix-2 backward stability, $\\|\\hat{Y}_f - Y_f\\|_2 \\leq c \\varepsilon_{\\mathrm{mach}} '
                  '(\\log_2 W) \\|s_f\\|_2$ ($\\varepsilon_{\\mathrm{mach}} = 2^{-52}$), bounding relative power error '
                  'below $10^{-13} \\ll 0.8/1.8$, which cannot invert the $1.8\\times$ peak margin.'],
  'key_example': 'At worst-case $N = 8192, W = 8, H = 4$, $F = 2047$ frames finish in $\\Theta(FW \\log W)$ flops '
                 'while relative f64 power error stays below $10^{-13} \\ll 0.8/1.8 \\approx 0.444$.'},
 {'id': 'FM12-T1',
  'code': 'FM12 · T1',
  'paper': 'FM12',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Orthogonal Projection and Zero-Phase Kernel',
  'label_short': 'Orthogonal Projection & Zero-Phase',
  'plain_summary': 'The ideal symmetric frequency mask defines a self-adjoint orthogonal projection equivalent to '
                   'circular convolution with a real, even, zero-phase cosine kernel.',
  'formal_statement_latex': 'The operator $P = F_N^* D_m F_N$ is a Hermitian orthogonal projection ($P^2 = P = P^*$) '
                            'onto $\\mathcal{V} = \\mathrm{span}\\{f_k : m_k = 1\\}$; moreover, $y = h * x$ is '
                            'circular convolution with the real, even ($h[(-n) \\ \\mathrm{mod}\\ N] = h[n]$), '
                            'zero-phase kernel $h[n] = \\frac{1}{N} \\sum_{m_k = 1} \\cos(2\\pi k n / N)$.',
  'deep_explanation': 'The ideal symmetric frequency mask defines a self-adjoint orthogonal projection equivalent to '
                      'circular convolution with a real, even, zero-phase cosine kernel.',
  'proof_method': 'Unitary diagonalization and conjugate-pair sine cancellation',
  'proof_steps': ['Since $m_k \\in \\{0, 1\\}$, the diagonal mask satisfies $D_m^2 = D_m = D_m^*$.',
                  'Using unitarity $F_N F_N^* = I_N$, verify $P^2 = F_N^* D_m (F_N F_N^*) D_m F_N = P$ and $P^* = '
                  'F_N^* D_m^* F_N = P$, proving $P$ is an idempotent self-adjoint orthogonal projection onto '
                  '$\\mathcal{V}$.',
                  'By the circular convolution theorem, the impulse response is $h[n] = \\frac{1}{N} \\sum_{k=0}^{N-1} '
                  'm_k e^{i 2\\pi k n / N}$.',
                  'Because $f(N - k) = f(k)$ enforces $m_{N-k} = m_k$ and $k_{\\mathrm{lo}} \\geq 1$ gives $m_0 = 0$, '
                  'pairing $k$ with $N - k$ cancels all sine terms (and $e^{i\\pi n} = \\cos(\\pi n) \\in \\mathbb{R}$ '
                  'at $k = M$), yielding the real, even, zero-phase kernel $h[n] = \\frac{1}{N} \\sum_{m_k = 1} '
                  '\\cos(2\\pi k n / N)$.'],
  'key_example': 'For $N = 8$ and passband $[1, 1]$, active bins $k \\in \\{1, 7\\}$ yield the real, even, zero-phase '
                 'impulse response $h[n] = \\frac{1}{4}\\cos(\\pi n / 4)$, and filtering twice leaves the output '
                 'unchanged ($P(Px) = Px$).'},
 {'id': 'FM12-T2',
  'code': 'FM12 · T2',
  'paper': 'FM12',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Hermitian Preservation and Parseval Attenuation',
  'label_short': 'Real Output & Parseval Attenuation',
  'plain_summary': 'A symmetric mask with $k_{\\mathrm{lo}} \\geq 1$ preserves Hermitian symmetry so the filtered '
                   'signal is strictly real, zero-mean, and non-expansive in $L^2$ energy.',
  'formal_statement_latex': 'For any $x \\in \\mathbb{R}^N$, $y = Px$ is strictly real-valued ($\\mathrm{Im}(y[n]) '
                            '\\equiv 0$), zero-mean ($\\sum_{n=0}^{N-1} y[n] = 0$), and satisfies $\\|y\\|_2^2 = '
                            '\\frac{1}{N} \\sum_{m_k = 1} |X[k]|^2 = \\|x\\|_2^2 - \\frac{1}{N} \\sum_{m_k = 0} '
                            '|X[k]|^2 \\leq \\|x\\|_2^2$.',
  'deep_explanation': 'A symmetric mask with $k_{\\mathrm{lo}} \\geq 1$ preserves Hermitian symmetry so the filtered '
                      'signal is strictly real, zero-mean, and non-expansive in $L^2$ energy.',
  'proof_method': 'Inverse DFT conjugation and unitary Parseval energy conservation',
  'proof_steps': ['Realness of $x$ gives $X[N - k] = \\overline{X[k]}$ ($1 \\leq k < N$) and $X[0], X[M] \\in '
                  '\\mathbb{R}$; since $m_{N-k} = m_k \\in \\mathbb{R}$ and $m_0 = 0$, the masked spectrum obeys '
                  '$\\tilde{X}[N - k] = \\overline{\\tilde{X}[k]}$, $\\tilde{X}[0] = 0$, and $\\tilde{X}[M] \\in '
                  '\\mathbb{R}$.',
                  'Conjugate the inverse DFT and substitute $r = (N - k) \\ \\mathrm{mod}\\ N$: $\\overline{y[n]} = '
                  '\\frac{1}{N} \\sum_{k=0}^{N-1} \\overline{\\tilde{X}[k]} W_N^{kn} = \\frac{1}{N} \\sum_{r=0}^{N-1} '
                  '\\tilde{X}[r] W_N^{-rn} = y[n]$, proving $y \\in \\mathbb{R}^N$.',
                  'Because $k_{\\mathrm{lo}} \\geq 1$ zeroes the DC bin, $\\sum_{n=0}^{N-1} y[n] = \\tilde{X}[0] = 0$.',
                  'Unitarity of $F_N$ gives $\\|x\\|_2^2 = \\frac{1}{N} \\sum_{k=0}^{N-1} |X[k]|^2$ and $\\|y\\|_2^2 = '
                  '\\frac{1}{N} \\sum_{m_k = 1} |X[k]|^2 = \\|x\\|_2^2 - \\frac{1}{N} \\sum_{m_k = 0} |X[k]|^2 \\leq '
                  '\\|x\\|_2^2$.'],
  'key_example': 'For $N = 4$, $x = (2, 1, 0, 1)$ ($X = (4, 2, 0, 2)$, $\\|x\\|_2^2 = 6$) with passband $[1, 1]$ gives '
                 '$\\tilde{X} = (0, 2, 0, 2)$ and strictly real, zero-mean $y = (1, 0, -1, 0)$ with $\\|y\\|_2^2 = 2 = '
                 '\\frac{1}{4}(4 + 4) \\leq 6$.'},
 {'id': 'FM12-T3',
  'code': 'FM12 · T3',
  'paper': 'FM12',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Half-Size Real IRFFT and Rounding Exactness',
  'label_short': 'Half-Size IRFFT & Exact Rounding',
  'plain_summary': 'A single half-size $M$-point inverse FFT synthesizes both even and odd samples of the '
                   'bandpass-filtered real signal with double-precision error below $10^{-8}$, guaranteeing exact '
                   'integer rounding.',
  'formal_statement_latex': 'From the masked half-spectrum $2\\tilde{X}[0..M]$, define for $0 \\leq k < M$: $U[k] = '
                            '(2\\tilde{X}[k] + \\overline{2\\tilde{X}[M - k]}) + i \\overline{W_N^k} (2\\tilde{X}[k] - '
                            '\\overline{2\\tilde{X}[M - k]})$. The unnormalized $M$-point inverse DFT of $U$ equals '
                            '$2N(y[2j] + i y[2j + 1])$, and under IEEE-754 double precision plus the $10^{-4}$ '
                            'integrality guarantee, nearest-integer rounding recovers exact $y$.',
  'deep_explanation': 'A single half-size $M$-point inverse FFT synthesizes both even and odd samples of the '
                      'bandpass-filtered real signal with double-precision error below $10^{-8}$, guaranteeing exact '
                      'integer rounding.',
  'proof_method': 'Inverse radix-2 real packing and normwise FFT roundoff bounding',
  'proof_steps': ['Let $E_y, O_y$ be the $M$-point DFTs of $(y[2j])$ and $(y[2j + 1])$; radix-2 decimation and '
                  'Hermitian symmetry give $\\tilde{X}[k] = E_y[k] + W_N^k O_y[k]$ and $\\overline{\\tilde{X}[M - k]} '
                  '= \\tilde{X}[M + k] = E_y[k] - W_N^k O_y[k]$.',
                  'Solve for $E_y[k] = \\frac{1}{2}(\\tilde{X}[k] + \\overline{\\tilde{X}[M - k]})$ and $O_y[k] = '
                  '\\frac{1}{2} \\overline{W_N^k}(\\tilde{X}[k] - \\overline{\\tilde{X}[M - k]})$, so the $M$-point '
                  'DFT of $y[2j] + i y[2j + 1]$ equals $E_y[k] + i O_y[k] = \\frac{1}{4} U[k]$.',
                  'An unnormalized $M$-point inverse DFT multiplies by $M$, returning $4M(y[2j] + i y[2j + 1]) = '
                  '2N(y[2j] + i y[2j + 1])$, so scaling by $0.5 / N$ recovers $y$ exactly.',
                  'Normwise radix-2 FFT roundoff satisfies $\\|\\hat{y} - y\\|_2 \\leq c '
                  '\\varepsilon_{\\mathrm{mach}}(\\log_2 N)\\|x\\|_2$ ($\\varepsilon_{\\mathrm{mach}} = 2^{-52}$); for '
                  '$N \\leq 8{,}192$ and $\\|x\\|_\\infty \\leq 10^4$ ($\\|x\\|_2 \\leq 9.05 \\times 10^5$), '
                  '$|\\hat{y}_n - y_n| < 10^{-8} \\ll 0.5 - 10^{-4}$, certifying exact integer recovery.'],
  'key_example': 'At $N = 8{,}192$ and $\\|x\\|_\\infty \\leq 10^4$, $\\|x\\|_2 \\leq 9.05 \\times 10^5$ bounds every '
                 "sample's roundoff error below $10^{-8} \\ll 0.5 - 10^{-4}$, so scaling the $4{,}096$-point "
                 'unnormalized IFFT output by $0.5/N$ and rounding recovers exact integer $y$.'},
 {'id': 'FM16-T1',
  'code': 'FM16 · T1',
  'paper': 'FM16',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Zero-Padded Discrete Wiener–Khinchin Theorem',
  'label_short': 'Zero-Padded Wiener–Khinchin Theorem',
  'plain_summary': 'Zero-padding an $N$-sample signal to length $2N$ makes the inverse DFT of its power spectrum equal '
                   'the exact alias-free linear autocorrelation, computable via half-size $N$-point complex FFTs with '
                   'guaranteed exact integer rounding.',
  'formal_statement_latex': 'For every lag $d \\in \\{0, \\ldots, N - 1\\}$, the linear autocorrelation equals the '
                            '$2N$-point inverse DFT of $|Z[k]|^2$: $R[d] = \\frac{1}{2N} \\sum_{k=0}^{2N-1} |Z[k]|^2 '
                            'W_{2N}^{-kd}$. Moreover, the half-size real-IRFFT pipeline in FM16_solution.rs produces '
                            '$8N(R[2j] + i R[2j + 1])$ before final scaling.',
  'deep_explanation': 'Zero-padding an $N$-sample signal to length $2N$ makes the inverse DFT of its power spectrum '
                      'equal the exact alias-free linear autocorrelation, computable via half-size $N$-point complex '
                      'FFTs with guaranteed exact integer rounding.',
  'proof_method': 'DFT orthogonality and even/odd half-size real-IRFFT packing',
  'proof_steps': ['Expand $|Z[k]|^2 = \\overline{Z[k]} Z[k]$ and swap finite sums to obtain $\\sum_{m=0}^{2N-1} '
                  '\\sum_{n=0}^{2N-1} z_m z_n \\left(\\frac{1}{2N} \\sum_{k=0}^{2N-1} W_{2N}^{k(n - m - d)}\\right)$.',
                  'Apply $2N$-point orthogonality $\\frac{1}{2N} \\sum_{k=0}^{2N-1} W_{2N}^{kr} = \\mathbf{1}_{r '
                  '\\equiv 0 \\;(\\mathrm{mod}\\; 2N)}$ to collapse the double sum to $\\sum_{m=0}^{2N-1} z_m z_{(m + '
                  'd)\\;\\mathrm{mod}\\; 2N}$.',
                  'For $0 \\leq d < N$, zero-padding ($z_n = 0$ for $n \\geq N$) eliminates both $m \\geq N$ and $N - '
                  'd \\leq m < N$, leaving $\\sum_{m=0}^{N-1-d} x_m x_{m+d} = R[d]$ with zero circular aliasing.',
                  'Because $P[k] = 4|Z[k]|^2 = 4\\mathcal{F}_{2N}(r)[k]$ is real and even ($P[2N - k] = P[k]$), '
                  'splitting $4r$ into even/odd $N$-point DFTs $E_r, O_r$ gives $2(E_r[k] + i O_r[k]) = (P[k] + P[N - '
                  'k]) + i\\overline{W_{2N}^k}(P[k] - P[N - k]) = 2 Z_{\\mathrm{back}}[k]$; an unnormalized $N$-point '
                  'IDFT returns $8N(R[2j] + i R[2j + 1])$, where $|8N R[d]| \\leq 8N^2 \\cdot 10^6 \\leq 2.15 \\times '
                  '10^{15} < 2^{51} < 2^{53}$ guarantees exact rounding after dividing by $8N$.'],
  'key_example': 'For $N = 4$ and $x = (1, 2, -1, 0)$, zero-padding to $z = (1, 2, -1, 0, 0, 0, 0, 0)$ yields exact '
                 'linear lags $R[0] = 6$, $R[1] = 0$, $R[2] = -1$, $R[3] = 0$, whereas unpadded length-$4$ circular '
                 'correlation gives $R_{\\mathrm{circ}}[2] = -2 \\neq -1$. At $N = 16{,}384$, $|8N R[d]| < 2^{51} < '
                 '2^{53}$ ensures roundoff $< 10^{-4} \\ll 0.5$.'},
 {'id': 'FM16-T2',
  'code': 'FM16 · T2',
  'paper': 'FM16',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Cauchy–Schwarz Maximum and Periodic Peak Dominance',
  'label_short': 'Cauchy–Schwarz & Periodic Peak Dominance',
  'plain_summary': 'Linear autocorrelation is globally maximized at zero lag by Cauchy–Schwarz, and its finite-window '
                   'taper makes the fundamental period strictly exceed all higher harmonic multiples.',
  'formal_statement_latex': 'For all $x \\in \\mathbb{R}^N$ and $d \\in \\{0, \\ldots, N - 1\\}$, $|R[d]| \\leq R[0] = '
                            '\\|x\\|_2^2$. If $x$ is $P$-periodic ($x_{n+P} = x_n$) with $N = qP$ ($q \\geq 2$) and '
                            'per-period energy $E_P > 0$, then every harmonic lag $mP$ ($1 \\leq m < q$) satisfies '
                            '$R[mP] = (q - m) E_P = \\left(1 - \\frac{mP}{N}\\right) R[0]$, so the fundamental period '
                            '$P$ strictly dominates $2P, 3P, \\ldots$ on $[P_{\\min}, P_{\\max}]$.',
  'deep_explanation': 'Linear autocorrelation is globally maximized at zero lag by Cauchy–Schwarz, and its '
                      'finite-window taper makes the fundamental period strictly exceed all higher harmonic multiples.',
  'proof_method': 'Cauchy–Schwarz inequality and triangular window taper',
  'proof_steps': ['Apply Cauchy–Schwarz to $R[d] = \\sum_{n=0}^{N-1-d} x_n x_{n+d}$ to bound $|R[d]| \\leq '
                  '\\left(\\sum_{n=0}^{N-1-d} x_n^2\\right)^{1/2} \\left(\\sum_{n=d}^{N-1} x_n^2\\right)^{1/2} \\leq '
                  '\\sum_{n=0}^{N-1} x_n^2 = R[0]$.',
                  'Observe that this global peak at $d = 0$ explains why pitch search restricts candidate lags to $d '
                  '\\geq P_{\\min}$.',
                  'When $x_{n+P} = x_n$ and $N = qP$, substituting $x_{n+mP} = x_n$ yields $R[mP] = '
                  '\\sum_{n=0}^{(q-m)P-1} x_n^2 = (q - m) E_P = \\left(1 - \\frac{mP}{N}\\right) R[0]$.',
                  'Because $q - 1 > q - 2 > \\cdots > 1$ and non-multiples of minimal period $P$ satisfy strict '
                  'Cauchy–Schwarz inequality, $P^* = P$ uniquely maximizes $R[d]$ among harmonics.'],
  'key_example': 'For the $P = 4$-periodic signal $x = (1, -1, 2, 0, 1, -1, 2, 0, 1, -1, 2, 0)$ ($N = 12$, $q = 3$, '
                 '$E_P = 6$, $R[0] = 18$), the harmonic lags decay linearly: $R[4] = 12 = \\frac{2}{3} R[0] > R[8] = 6 '
                 '= \\frac{1}{3} R[0]$, isolating fundamental period $P^* = 4$.'},
 {'id': 'FM16-L1',
  'code': 'FM16 · L1',
  'paper': 'FM16',
  'series': 'Fourier',
  'kind': 'lemma',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Exact Signed Kronecker Substitution Bound',
  'label_short': 'Signed Kronecker Substitution Bound',
  'plain_summary': 'Packing the signal and its reversal into base-$2^{36}$ integers with a $2^{35}$ limb offset '
                   'recovers every autocorrelation value exactly in a single big-integer multiplication with zero '
                   'floating-point error.',
  'formal_statement_latex': 'With $P(t) = \\sum_{n=0}^{N-1} x_n t^n$ and $Q(t) = \\sum_{n=0}^{N-1} x_{N-1-n} t^n$, '
                            '$R[d] = [t^{N-1+d}]\\, P(t) Q(t)$. Evaluating $P(B) Q(B)$ at $B = 2^{36}$ with limb '
                            'offset $2^{35}$ incurs zero inter-limb carry or borrow for all FM16 inputs.',
  'deep_explanation': 'Packing the signal and its reversal into base-$2^{36}$ integers with a $2^{35}$ limb offset '
                      'recovers every autocorrelation value exactly in a single big-integer multiplication with zero '
                      'floating-point error.',
  'proof_method': 'Polynomial coefficient extraction and signed radix carry bound',
  'proof_steps': ['Expand the degree-$(N - 1 + d)$ coefficient of $P(t) Q(t)$ as $[t^{N-1+d}]\\, P(t) Q(t) = '
                  '\\sum_{j=d}^{N-1} x_j x_{j-d} = R[d]$.',
                  'Bound every polynomial product coefficient $c_r = [t^r]\\, P(t) Q(t)$ by $|c_r| \\leq N \\max_n '
                  'x_n^2 \\leq 16{,}384 \\times 10^6 < 2^{34}$.',
                  'Note that $2^{34} < 2^{35} = B/2$ for base $B = 2^{36}$, so every shifted limb $c_r + 2^{35}$ lies '
                  'strictly inside $(0, B)$.',
                  'Conclude that $P(B) Q(B) + \\sum_{r=0}^{2N-2} 2^{35} B^r$ suffers zero carry or borrow across '
                  '9-hex-digit lanes, enabling exact big-integer extraction of $(P^*, R[P^*])$.'],
  'key_example': 'For $x = (2, -3)$ ($N = 2$), $P(t) = 2 - 3t$ and $Q(t) = -3 + 2t$ give $P(t) Q(t) = -6 + 13t - '
                 '6t^2$, recovering $R[0] = [t^1] = 13$ and $R[1] = [t^2] = -6$; at max FM16 scale, $|c_r| \\leq 1.64 '
                 '\\times 10^{10} < 2^{34} < 2^{35} = B/2$ prevents any borrow across $2^{36}$ limbs.'},
 {'id': 'FM20-T1',
  'code': 'FM20 · T1',
  'paper': 'FM20',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 2,
  'title': 'Orthonormality of the DCT-II Matrix',
  'label_short': 'DCT-II Matrix Orthonormality',
  'plain_summary': 'The DCT-II matrix is strictly orthogonal, ensuring energy preservation under transformation and '
                   'exact inversion via its transpose (DCT-III).',
  'formal_statement_latex': 'The orthonormal DCT-II matrix $C$ satisfies $C C^\\top = C^\\top C = I_N$, so $C^{-1} = '
                            'C^\\top$ (the Type-III DCT) and $\\|X\\|_2 = \\|x\\|_2$.',
  'deep_explanation': 'The DCT-II matrix is strictly orthogonal, ensuring energy preservation under transformation and '
                      'exact inversion via its transpose (DCT-III).',
  'proof_method': 'Complex geometric series and cosine product-to-sum identity',
  'proof_steps': ['For $1 \\leq m \\leq 2N - 1$ and $\\theta = \\frac{\\pi m}{2N} \\in (0, \\pi)$, sum the geometric '
                  'series $\\sum_{n=0}^{N-1} e^{i(2n+1)\\theta} = \\frac{1 - (-1)^m}{-2i \\sin\\theta}$, which is zero '
                  'for even $m$ and purely imaginary for odd $m$.',
                  'Take real parts to establish $S(m) = \\sum_{n=0}^{N-1} \\cos((2n + 1)\\theta) = 0$ for all $1 \\leq '
                  'm < 2N$, while $S(0) = N$.',
                  'Apply $2\\cos A \\cos B = \\cos(A - B) + \\cos(A + B)$ to write $(C C^\\top)_{k,\\ell} = '
                  '\\frac{\\alpha_k \\alpha_\\ell}{2} (S(|k - \\ell|) + S(k + \\ell))$.',
                  'Verify $(C C^\\top)_{k,\\ell} = 0$ for $k \\neq \\ell$, $\\alpha_0^2 S(0) = 1$ for $k = \\ell = 0$, '
                  'and $\\frac{\\alpha_k^2}{2} N = 1$ for $1 \\leq k = \\ell < N$, giving $C C^\\top = I_N$ and by '
                  'squareness $C^\\top C = I_N$.'],
  'key_example': 'For $N = 2$, $C = \\frac{1}{\\sqrt{2}} ((1, 1), (1, -1))$ satisfies $C C^\\top = I_2$; on $x = (3, '
                 '1)$, $X = C x = (2\\sqrt{2}, \\sqrt{2})$ preserves $\\|X\\|_2^2 = 8 + 2 = 10 = \\|x\\|_2^2$ and '
                 '$C^\\top X = x$.'},
 {'id': 'FM20-T2',
  'code': 'FM20 · T2',
  'paper': 'FM20',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Makhoul Length-N Reduction and Bluestein Equivalence',
  'label_short': 'Makhoul–Bluestein Length-N DCT-II',
  'plain_summary': 'Permuting even samples forward and odd samples backward reduces any arbitrary-length DCT-II to a '
                   'single length-$N$ DFT (via radix-2 or Bluestein FFT) followed by a half-sample phase rotation.',
  'formal_statement_latex': 'For arbitrary $N \\geq 1$, define $v \\in \\mathbb{R}^N$ by $v[m] = x_{2m}$ ($0 \\leq m < '
                            '\\lceil N/2 \\rceil$) and $v[N - 1 - m] = x_{2m+1}$ ($0 \\leq m < \\lfloor N/2 '
                            '\\rfloor$), with $N$-point DFT $V[k] = \\sum_{u=0}^{N-1} v[u] e^{-i 2\\pi k u / N}$. Then '
                            'for all $0 \\leq k < N$, $X[k] = \\alpha_k \\,\\mathrm{Re}\\left(e^{-i\\pi k / (2N)} '
                            "V[k]\\right)$, computable in $\\Theta(N \\log N)$ time for general $N$ via Bluestein's "
                            'convolution.',
  'deep_explanation': 'Permuting even samples forward and odd samples backward reduces any arbitrary-length DCT-II to '
                      'a single length-$N$ DFT (via radix-2 or Bluestein FFT) followed by a half-sample phase '
                      'rotation.',
  'proof_method': 'Even–odd index permutation and Bluestein chirp-convolution factoring',
  'proof_steps': ['Split $e^{-i\\pi k / (2N)} V[k]$ over the disjoint index ranges $\\{0, \\ldots, \\lceil N/2 \\rceil '
                  '- 1\\}$ and $\\{N - \\lfloor N/2 \\rfloor, \\ldots, N - 1\\}$ corresponding to even and '
                  'reversed-odd samples.',
                  'Simplify the reversed-odd exponent using $e^{-i 2\\pi k} = 1$ from $-i\\pi(4(N - 1 - m) + 1)k / '
                  '(2N)$ to $+i\\pi(4m + 3)k / (2N)$.',
                  'Take real parts via $\\cos(-\\phi) = \\cos\\phi$ to recombine even ($2m$) and odd ($2m + 1$) terms '
                  'into $\\sum_{n=0}^{N-1} x_n \\cos\\left(\\frac{\\pi(2n + 1)k}{2N}\\right) = X[k]/\\alpha_k$.',
                  'For non-power-of-two $N$, rewrite $-2uk = (k - u)^2 - u^2 - k^2$ to express $V[k] = e^{-i\\pi k^2 / '
                  'N} \\sum_{u=0}^{N-1} (v[u] e^{-i\\pi u^2 / N}) e^{i\\pi(k - u)^2 / N}$, evaluated alias-free via an '
                  '$M$-point radix-2 FFT ($M = 2^{\\lceil \\log_2(2N - 1) \\rceil} < 4N$).'],
  'key_example': "For non-power-of-two $N = 5$ and $x = (x_0, x_1, x_2, x_3, x_4)$, Makhoul's permutation forms $v = "
                 "(x_0, x_2, x_4, x_3, x_1)$, whose 5-point DFT runs via Bluestein's radix-2 FFT of length $M = 16$ "
                 '($< 20$) to recover all 5 DCT-II bins in $\\Theta(N \\log N)$ time.'},
 {'id': 'FM20-T3',
  'code': 'FM20 · T3',
  'paper': 'FM20',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Neumann Eigenbasis and Asymptotic KLT Optimality',
  'label_short': 'Neumann Laplacian & AR(1) KLT Limit',
  'plain_summary': 'DCT-II basis vectors exactly diagonalize the discrete Neumann Laplacian, causing DCT-II to '
                   'converge to the data-optimal Karhunen–Loève transform for strongly correlated AR(1) signals.',
  'formal_statement_latex': 'The rows $\\phi_k[n] = C_{k,n}$ are orthonormal eigenvectors of the discrete Neumann '
                            'Laplacian $L_N$ (tridiagonal with diagonal $(1, 2, \\ldots, 2, 1)$ and off-diagonals '
                            '$-1$) with eigenvalues $\\lambda_k = 2 - 2\\cos(\\pi k / N)$. For an AR(1) Markov '
                            'covariance $\\Sigma_{ij} = \\rho^{|i-j|}$ ($0 < \\rho < 1$), the DCT-II converges to the '
                            'optimal KLT as $\\rho \\to 1^-$.',
  'deep_explanation': 'DCT-II basis vectors exactly diagonalize the discrete Neumann Laplacian, causing DCT-II to '
                      'converge to the data-optimal Karhunen–Loève transform for strongly correlated AR(1) signals.',
  'proof_method': 'Half-sample even boundary reflection and tridiagonal precision-matrix decomposition',
  'proof_steps': ['Extend $\\phi_k[n]$ to ghost indices $n = -1$ and $n = N$, observing half-sample even symmetry '
                  '$\\phi_k[-1] = \\phi_k[0]$ and $\\phi_k[N] = \\phi_k[N - 1]$.',
                  'Apply the trigonometric recurrence $\\phi_k[n - 1] + \\phi_k[n + 1] = 2\\cos(\\pi k / N)\\phi_k[n]$ '
                  'so the second-difference operator $L_N$ satisfies $L_N \\phi_k = (2 - 2\\cos(\\pi k / N))\\phi_k$ '
                  'at interior and boundary nodes alike.',
                  'Verify by direct multiplication the exact AR(1) precision matrix identity $(1 - '
                  '\\rho^2)\\Sigma^{-1} = (1 - \\rho)^2 I_N + \\rho L_N + \\rho(1 - \\rho)(e_0 e_0^\\top + e_{N-1} '
                  'e_{N-1}^\\top)$.',
                  'Note that $C$ diagonalizes $(1 - \\rho)^2 I_N + \\rho L_N$ identically while the rank-2 boundary '
                  'term vanishes as $O(1 - \\rho)$ when $\\rho \\to 1^-$, so $C \\Sigma C^\\top$ becomes '
                  'asymptotically diagonal.'],
  'key_example': 'For $N = 4$, $L_4$ has eigenvalues $\\{0, 2 - \\sqrt{2}, 2, 2 + \\sqrt{2}\\}$; on typical natural '
                 'image rows ($\\rho \\approx 0.95$), the boundary rank-2 weight $\\rho(1 - \\rho) = 0.0475$ is 20x '
                 "smaller than $\\rho = 0.95$, explaining JPEG's near-KLT compaction."},
 {'id': 'XM17-T1',
  'code': 'XM17 · T1',
  'paper': 'XM17',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 2,
  'title': 'DCT-II Duality and Orthonormality of DST-II',
  'label_short': 'DCT-II Duality & DST-II Orthonormality',
  'plain_summary': 'The DST-II matrix equals the row-reversed, alternating-sign DCT-II matrix, inheriting exact '
                   'orthonormality and energy preservation immediately.',
  'formal_statement_latex': 'With orthonormal DCT-II matrix $C$, reversal matrix $(J_N)_{i,j} = \\delta_{i, N-1-j}$, '
                            'and sign matrix $D_{\\pm} = \\mathrm{diag}((-1)^n)_{n=0}^{N-1}$, $S = J_N C D_{\\pm}$ and '
                            '$S^\\top S = S S^\\top = I_N$. Hence $S^{-1} = S^\\top$ (the Type-III DST) and '
                            '$\\|Sx\\|_2 = \\|x\\|_2$.',
  'deep_explanation': 'The DST-II matrix equals the row-reversed, alternating-sign DCT-II matrix, inheriting exact '
                      'orthonormality and energy preservation immediately.',
  'proof_method': 'Phase-shift trigonometric identity and orthogonal matrix product',
  'proof_steps': ['Substitute $r = N - 1 - k \\in \\{0, \\ldots, N - 1\\}$ (so $k + 1 = N - r$) and apply '
                  '$\\sin\\left(\\frac{\\pi}{2} + \\pi n - \\phi\\right) = (-1)^n \\cos\\phi$ to rewrite '
                  '$\\sin\\left(\\frac{\\pi(2n+1)(k+1)}{2N}\\right) = (-1)^n '
                  '\\cos\\left(\\frac{\\pi(2n+1)r}{2N}\\right)$.',
                  'Match normalization factors: $k = N - 1 \\Leftrightarrow r = 0$ gives $\\beta_{N-1} = \\sqrt{1/N} = '
                  '\\alpha_0$, and $r \\geq 1$ gives $\\beta_k = \\sqrt{2/N} = \\alpha_r$.',
                  'Identify entrywise $S_{k,n} = C_{N-1-k, n} (-1)^n = (J_N C D_{\\pm})_{k,n}$.',
                  'Since $J_N$, $C$, and $D_{\\pm}$ are each orthogonal, conclude $S^\\top S = D_{\\pm}^\\top C^\\top '
                  'J_N^\\top J_N C D_{\\pm} = I_N$ and $S S^\\top = I_N$.'],
  'key_example': 'For $N = 4$ and alternating input $x = (1, -1, 1, -1)$, $D_{\\pm} x = (1, 1, 1, 1)$ concentrates '
                 '100% energy in DCT-II DC bin $0$, so reversal by $J_4$ gives $Sx = (0, 0, 0, 2)$ with $\\|Sx\\|_2^2 '
                 '= 4 = \\|x\\|_2^2$.'},
 {'id': 'XM17-T2',
  'code': 'XM17 · T2',
  'paper': 'XM17',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Signed Makhoul DFT Embedding and Conjugate Folding',
  'label_short': 'Signed Makhoul DFT & Conjugate Folding',
  'plain_summary': 'A signed even–odd permutation embeds any DST-II into a length-$N$ real DFT whose Hermitian '
                   'conjugate symmetry halves the work for even lengths and supports Bluestein FFT for general '
                   'lengths.',
  'formal_statement_latex': 'For arbitrary $N \\geq 1$, define $v[m] = x_{2m}$ ($0 \\leq m < \\lceil N/2 \\rceil$) and '
                            '$v[N - 1 - m] = -x_{2m+1}$ ($0 \\leq m < \\lfloor N/2 \\rfloor$), with $N$-point DFT '
                            '$V[r] = \\sum_{u=0}^{N-1} v[u] e^{-i 2\\pi r u / N}$. Then for every $1 \\leq r < N$ and '
                            'top bin $N - 1$, $S[r - 1] = -\\beta_{r-1}\\,\\mathrm{Im}\\left(e^{-i\\pi r / (2N)} '
                            'V[r]\\right)$ and $S[N - 1] = \\beta_{N-1} V[0]$. For even $N$, $V[N - r] = '
                            '\\overline{V[r]}$ recovers both $S[r - 1]$ and $S[N - r - 1]$ from $V[0 \\ldots N/2]$.',
  'deep_explanation': 'A signed even–odd permutation embeds any DST-II into a length-$N$ real DFT whose Hermitian '
                      'conjugate symmetry halves the work for even lengths and supports Bluestein FFT for general '
                      'lengths.',
  'proof_method': 'Signed even–odd permutation, imaginary-part extraction, and Hermitian conjugate symmetry',
  'proof_steps': ['At $k = N - 1$, note $\\sin\\left(\\frac{\\pi(2n+1)N}{2N}\\right) = (-1)^n$, giving $S[N - 1] = '
                  '\\beta_{N-1} \\sum_{n=0}^{N-1} (-1)^n x_n = \\beta_{N-1} \\sum_{u=0}^{N-1} v[u] = \\beta_{N-1} '
                  'V[0]$.',
                  'For $1 \\leq r < N$, split $e^{-i\\pi r / (2N)} V[r]$ into even terms $x_{2m} '
                  'e^{-i\\pi(4m+1)r/(2N)}$ and negated reversed-odd terms $-x_{2m+1} e^{-i\\pi(4(N-1-m)+1)r/(2N)}$.',
                  'Use $e^{-i 2\\pi r} = 1$ to reduce the odd-half phase to $+i\\pi(4m + 3)r / (2N)$; taking negative '
                  'imaginary parts ($-\\mathrm{Im}(e^{-i\\phi}) = \\sin\\phi$ and $-\\mathrm{Im}(-e^{i\\phi}) = '
                  '\\sin\\phi$) recombines both sums into $S[r - 1]/\\beta_{r-1}$.',
                  'For $N = 2^p$, Hermitian symmetry $V[N - r] = \\overline{V[r]} = a_r - i b_r$ yields both $|S[r - '
                  '1]|/\\sqrt{2/N} = |a_r \\sin\\theta_r + b_r \\cos\\theta_r|$ and $|S[N - r - 1]|/\\sqrt{2/N} = |a_r '
                  '\\sin\\theta_{N-r} - b_r \\cos\\theta_{N-r}|$ from one length-$(N/2)$ real FFT, while Bluestein '
                  'handles general $N$ in $\\Theta(N \\log N)$ time.'],
  'key_example': 'For $N = 6$, signed Makhoul packs $v = (x_0, x_2, x_4, -x_5, -x_3, -x_1)$; $V[0]$ yields $S[5] = '
                 '\\frac{1}{\\sqrt{6}}\\sum_{n=0}^5 (-1)^n x_n$, while conjugate folding $V[6 - r] = \\overline{V[r]}$ '
                 'recovers pairs $(S[0], S[4])$ from $V[1]$ and $(S[1], S[3])$ from $V[2]$.'},
 {'id': 'XM17-T3',
  'code': 'XM17 · T3',
  'paper': 'XM17',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Staggered Dirichlet Laplacian Eigenbasis',
  'label_short': 'Staggered Dirichlet Laplacian Eigenbasis',
  'plain_summary': 'DST-II basis vectors form the exact orthonormal eigenbasis of the strictly positive-definite '
                   'staggered Dirichlet Laplacian, reflecting clamped zero-boundary behavior.',
  'formal_statement_latex': 'The DST-II basis vectors $\\psi_k[n] = S_{k,n}$ are orthonormal eigenvectors of the '
                            'staggered-grid Dirichlet Laplacian $L_{\\mathrm{D}}$ (tridiagonal with diagonal $(3, 2, '
                            '\\ldots, 2, 3)$ and off-diagonals $-1$): $L_{\\mathrm{D}} \\psi_k = \\mu_k \\psi_k$ with '
                            '$\\mu_k = 2 - 2\\cos\\left(\\frac{\\pi(k + 1)}{N}\\right) > 0$.',
  'deep_explanation': 'DST-II basis vectors form the exact orthonormal eigenbasis of the strictly positive-definite '
                      'staggered Dirichlet Laplacian, reflecting clamped zero-boundary behavior.',
  'proof_method': 'Half-sample odd boundary reflection and second-difference evaluation',
  'proof_steps': ['Extend $\\psi_k[n]$ to $n = -1$ and $n = N$ to verify half-sample odd (Dirichlet) boundary '
                  'conditions $\\psi_k[-1] = -\\psi_k[0]$ and $\\psi_k[N] = -\\psi_k[N - 1]$, vanishing at $n = '
                  '-\\frac{1}{2}$ and $n = N - \\frac{1}{2}$.',
                  'Apply the sine recurrence $\\psi_k[n - 1] + \\psi_k[n + 1] = 2\\cos\\left(\\frac{\\pi(k + '
                  '1)}{N}\\right) \\psi_k[n]$.',
                  'Substitute the odd boundary reflections into the second difference $-\\psi_k[n - 1] + 2\\psi_k[n] - '
                  '\\psi_k[n + 1]$ to obtain $3\\psi_k[0] - \\psi_k[1]$ at $n = 0$ and $-\\psi_k[N - 2] + 3\\psi_k[N - '
                  '1]$ at $n = N - 1$.',
                  'Conclude $L_{\\mathrm{D}} \\psi_k = \\mu_k \\psi_k$, where strict positivity $\\mu_k > 0$ for all '
                  '$0 \\leq k < N$ reflects the absence of a constant DC null mode under clamped boundaries.'],
  'key_example': 'For $N = 4$, $L_{\\mathrm{D}}$ has diagonal $(3, 2, 2, 3)$ and strictly positive eigenvalues $\\{2 - '
                 '\\sqrt{2}, 2, 2 + \\sqrt{2}, 4\\}$, making $L_{\\mathrm{D}}$ directly invertible without a singular '
                 'zero mode.'},
 {'id': 'FH01-T1',
  'code': 'FH01 · T1',
  'paper': 'FH01',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 3,
  'title': 'Bluestein Algebraic Chirp Identity',
  'label_short': 'Bluestein Quadratic Chirp Identity',
  'plain_summary': 'Completing the square in the DFT exponent rewrites any arbitrary-length DFT as chirp '
                   'pre-modulation, linear convolution with a quadratic chirp, and chirp post-demodulation.',
  'formal_statement_latex': 'For every $N \\geq 1$ and $k \\in \\{0, \\ldots, N - 1\\}$, the $N$-point DFT satisfies '
                            '$X[k] = \\overline{w_k} \\sum_{n=0}^{N-1} (x_n \\overline{w_n}) w_{k-n}$, where $w_m = '
                            'e^{+i\\pi m^2 / N}$.',
  'deep_explanation': 'Completing the square in the DFT exponent rewrites any arbitrary-length DFT as chirp '
                      'pre-modulation, linear convolution with a quadratic chirp, and chirp post-demodulation.',
  'proof_method': 'Completing-the-square bilinear exponent factorization',
  'proof_steps': ['Expand $(k - n)^2 = k^2 - 2kn + n^2$ to isolate the cross term $2kn = k^2 + n^2 - (k - n)^2$.',
                  'Multiply by $-\\frac{i\\pi}{N}$ to write $-\\frac{2\\pi i k n}{N} = -\\frac{i\\pi k^2}{N} - '
                  '\\frac{i\\pi n^2}{N} + \\frac{i\\pi (k - n)^2}{N}$.',
                  'Exponentiate both sides to factor the DFT kernel as $e^{-i 2\\pi k n / N} = '
                  '\\overline{w_k}\\,\\overline{w_n}\\, w_{k-n}$.',
                  'Substitute into $X[k] = \\sum_{n=0}^{N-1} x_n e^{-i 2\\pi k n / N}$ and factor $\\overline{w_k}$ '
                  'outside the sum.'],
  'key_example': 'For prime $N = 5$ and $x = (1, 0, 1, 0, 0)$, the chirp identity expresses $X[k] = e^{-i\\pi k^2 / 5} '
                 '(w_k + e^{-i 4\\pi / 5} w_{k-2})$, converting the prime-length DFT directly into a linear '
                 'convolution with $w_m$.'},
 {'id': 'FH01-L1',
  'code': 'FH01 · L1',
  'paper': 'FH01',
  'series': 'Fourier',
  'kind': 'lemma',
  'difficulty': 'Hard',
  'layer': 3,
  'title': 'Modular Phase and Chirp Reflection Symmetry',
  'label_short': 'Chirp Modular Phase & Reflection',
  'plain_summary': 'Reducing $k^2$ modulo $2N$ prevents trigonometric precision loss while reflection symmetry '
                   '$w_{N-k} = (-1)^N w_k$ halves the number of chirp evaluations.',
  'formal_statement_latex': 'For all $k \\in \\{0, \\ldots, N\\}$, $w_k = e^{i\\pi (k^2 \\;\\mathrm{mod}\\; 2N) / N}$ '
                            'and $w_{N - k} = (-1)^N w_k$.',
  'deep_explanation': 'Reducing $k^2$ modulo $2N$ prevents trigonometric precision loss while reflection symmetry '
                      '$w_{N-k} = (-1)^N w_k$ halves the number of chirp evaluations.',
  'proof_method': 'Euclidean division modulo $2N$ and quadratic expansion',
  'proof_steps': ['Write $k^2 = 2N q + r$ with $r = k^2 \\;\\mathrm{mod}\\; 2N$ so $e^{i\\pi k^2 / N} = e^{i 2\\pi q} '
                  'e^{i\\pi r / N} = e^{i\\pi r / N}$, eliminating floating-point argument-reduction loss.',
                  'Expand $(N - k)^2 / N = N - 2k + k^2 / N$.',
                  'Exponentiate to get $w_{N-k} = e^{i\\pi N} e^{-i 2\\pi k} e^{i\\pi k^2 / N}$.',
                  'Use $e^{i\\pi N} = (-1)^N$ and $e^{-i 2\\pi k} = 1$ to obtain $w_{N - k} = (-1)^N w_k$, halving '
                  'trigonometric calls.'],
  'key_example': 'For prime $N = 9{,}973$ and $k = 5{,}000$, reducing $k^2 = 2.5 \\times 10^7$ modulo $2N = 19{,}946$ '
                 'to $r = 7{,}662$ preserves full double-precision phase accuracy, and $w_{4{,}973} = -w_{5{,}000}$ '
                 'avoids recomputing $\\sin/\\cos$.'},
 {'id': 'FH01-T2',
  'code': 'FH01 · T2',
  'paper': 'FH01',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Alias-Free Cyclic Embedding',
  'label_short': 'Half-Spectrum Alias-Free Cyclic Embedding',
  'plain_summary': "Exploiting real Hermitian symmetry tightens Bluestein's alias-free power-of-two size from $M \\geq "
                   '2N - 1$ down to $M \\geq N + \\lfloor N/2 \\rfloor$ and eliminates post-chirp multiplication for '
                   'magnitudes.',
  'formal_statement_latex': 'Let $M = 2^p$ and $c[k] = \\sum_{n=0}^{M-1} a[n] b[(k - n)\\;\\mathrm{mod}\\; M]$ be the '
                            'length-$M$ cyclic convolution. (1) With $b$ from Definition 2 and $M \\geq N + H$, $X[k] '
                            '= \\overline{w_k} c[k]$ and $|X[k]| = |c[k]|$ hold for all $0 \\leq k \\leq H$. (2) '
                            'Extending $b[j] = w_j$ to $0 \\leq j \\leq N - 1$ with $M \\geq 2N - 1$ recovers $X[k] = '
                            '\\overline{w_k} c[k]$ for all $0 \\leq k \\leq N - 1$.',
  'deep_explanation': "Exploiting real Hermitian symmetry tightens Bluestein's alias-free power-of-two size from $M "
                      '\\geq 2N - 1$ down to $M \\geq N + \\lfloor N/2 \\rfloor$ and eliminates post-chirp '
                      'multiplication for magnitudes.',
  'proof_method': 'Modular index-block disjointness analysis',
  'proof_steps': ['Since $a[n] = 0$ for $n \\geq N$, restrict the cyclic sum to $c[k] = \\sum_{n=0}^{N-1} a[n] b[(k - '
                  'n)\\;\\mathrm{mod}\\; M]$.',
                  'For $0 \\leq k \\leq K_{\\max}$ ($K_{\\max} \\in \\{H, N - 1\\}$) and $0 \\leq n < N$, offsets $d = '
                  'k - n$ span $[-(N - 1), K_{\\max}]$: nonnegative $d$ map to $[0, K_{\\max}]$ and negative $d$ wrap '
                  'to $[M - N + 1, M - 1]$.',
                  'Verify these two blocks are disjoint iff $K_{\\max} < M - N + 1 \\Leftrightarrow M \\geq N + '
                  'K_{\\max}$, giving $M \\geq N + H$ for half-spectrum and $M \\geq 2N - 1$ for the full DFT.',
                  'Under disjointness, $b[d\\;\\mathrm{mod}\\; M] = w_{|d|} = w_d$ (since $w_{-d} = w_d$), so Theorem '
                  '1 gives $X[k] = \\overline{w_k} c[k]$, and unit modulus $|\\overline{w_k}| = 1$ yields $|X[k]| = '
                  '|c[k]|$.'],
  'key_example': 'For prime $N = 9{,}973$ ($H = 4{,}986$), full-DFT embedding requires $M \\geq 19{,}945$ ($M = '
                 '32{,}768$), whereas half-spectrum embedding only needs $M \\geq 14{,}959$ ($M = 16{,}384$), halving '
                 'the FFT size and skipping post-chirp scaling.'},
 {'id': 'FH01-C1',
  'code': 'FH01 · C1',
  'paper': 'FH01',
  'series': 'Fourier',
  'kind': 'corollary',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Universal O(N log N) Complexity',
  'label_short': 'Universal O(N log N) Bluestein Bound',
  'plain_summary': 'Every prime or composite DFT length executes in guaranteed $O(N \\log N)$ time and $O(N)$ memory '
                   'using standard power-of-two FFT kernels without bit-reversal overhead.',
  'formal_statement_latex': "For every $N \\geq 1$, Bluestein's algorithm evaluates $\\{|X[k]|\\}_{k=1}^H$ (or the "
                            'full DFT) in $O(N \\log N)$ arithmetic operations and $O(N)$ memory.',
  'deep_explanation': 'Every prime or composite DFT length executes in guaranteed $O(N \\log N)$ time and $O(N)$ '
                      'memory using standard power-of-two FFT kernels without bit-reversal overhead.',
  'proof_method': 'Power-of-two padding bound and DIF/DIT bit-reversal cancellation',
  'proof_steps': ['Bound the smallest power of two $M \\geq N + H$ by $M < 2(N + H) \\leq 3N$ (or $M < 4N$ for '
                  'full-spectrum $M \\geq 2N - 1$).',
                  'Evaluate $c = \\mathcal{F}_M^{-1}(\\mathcal{F}_M(a) \\odot \\mathcal{F}_M(b))$ via three length-$M$ '
                  'radix-2/4 FFTs in $\\Theta(M \\log M) = \\Theta(N \\log N)$ time and $O(M) = O(N)$ space.',
                  'Include $O(N)$ chirp table construction via Lemma 1.',
                  'Pair DIF forward FFTs with a DIT inverse FFT so bit-reversed frequency orders cancel without '
                  'explicit bit-reversal permutations.'],
  'key_example': 'At Mersenne length $N = 16{,}383$ ($H = 8{,}191$), direct DFT costs $N H \\approx 1.34 \\times 10^8$ '
                 'complex operations, while Bluestein runs three length-$32{,}768$ FFTs in 18.64 ms in Rust.'},
 {'id': 'FH02-T1',
  'code': 'FH02 · T1',
  'paper': 'FH02',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 3,
  'title': 'Kronecker Separability and Complexity',
  'label_short': '2D DFT Kronecker Separability',
  'plain_summary': 'Kronecker separability decomposes a 2D DFT into independent 1D row and column FFTs, cutting '
                   'image-registration complexity from $O(R^2 C^2)$ to $O(RC \\log(RC))$.',
  'formal_statement_latex': 'Let $\\mathrm{vec}(X) \\in \\mathbb{C}^{RC}$ stack the rows of $X \\in \\mathbb{C}^{R '
                            '\\times C}$. Then $\\mathrm{vec}(\\hat{X}) = (F_R \\otimes F_C)\\,\\mathrm{vec}(X) = (F_R '
                            '\\otimes I_C)(I_R \\otimes F_C)\\,\\mathrm{vec}(X)$, enabling evaluation in $O(RC '
                            '\\log(RC))$ operations and $O(RC)$ space.',
  'deep_explanation': 'Kronecker separability decomposes a 2D DFT into independent 1D row and column FFTs, cutting '
                      'image-registration complexity from $O(R^2 C^2)$ to $O(RC \\log(RC))$.',
  'proof_method': 'Kronecker mixed-product factorization',
  'proof_steps': ['Apply the Kronecker mixed-product identity $(F_R \\otimes I_C)(I_R \\otimes F_C) = (F_R I_R) '
                  '\\otimes (I_C F_C) = F_R \\otimes F_C$.',
                  'Interpret $I_R \\otimes F_C$ as applying length-$C$ 1D DFTs independently across all $R$ rows to '
                  'form $X F_C^\\top$.',
                  'Interpret $F_R \\otimes I_C$ as applying length-$R$ 1D DFTs independently down all $C$ columns to '
                  'form $F_R (X F_C^\\top) = \\hat{X}$.',
                  'Count radix-2 FFT work as $\\Theta(RC \\log C + CR \\log R) = \\Theta(RC \\log(RC))$ arithmetic '
                  'operations in $O(RC)$ memory.'],
  'key_example': 'At $R = C = 128$, direct 2D spatial correlation evaluates $128^4 = 2.68 \\times 10^8$ products, '
                 'whereas separable 2D FFT executes 128 row FFTs plus 128 column FFTs of length 128, reducing work by '
                 'over three orders of magnitude.'},
 {'id': 'FH02-T2',
  'code': 'FH02 · T2',
  'paper': 'FH02',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': '2D Circular Shift, Correlation, and Peak Localization',
  'label_short': '2D Shift, Correlation & Peak Theorem',
  'plain_summary': 'Circular cross-correlation diagonalizes into pointwise conjugated spectral multiplication, and '
                   'Frobenius Cauchy–Schwarz guarantees the true translation achieves the global peak.',
  'formal_statement_latex': 'Define $(S_{\\Delta r, \\Delta c} X)[r, c] = X[(r - \\Delta r)\\;\\mathrm{mod}\\; R, (c - '
                            '\\Delta c)\\;\\mathrm{mod}\\; C]$. Then: (1) $\\mathcal{F}_{\\mathrm{2D}}\\{S_{\\Delta r, '
                            '\\Delta c} X\\}[u, v] = e^{-i 2\\pi(u\\Delta r/R + v\\Delta c/C)} \\hat{X}[u, v]$; (2) '
                            '$C(\\Delta r, \\Delta c) = \\mathcal{F}_{\\mathrm{2D}}^{-1}\\{\\overline{\\hat{A}} \\odot '
                            '\\hat{B}\\}[\\Delta r, \\Delta c]$; and (3) if $B[r + \\Delta r^*, c + \\Delta c^*] = '
                            'A[r, c]$, then $C(\\Delta r, \\Delta c) \\leq \\|A\\|_F^2$, achieving its global maximum '
                            'at $(\\Delta r^*, \\Delta c^*)$.',
  'deep_explanation': 'Circular cross-correlation diagonalizes into pointwise conjugated spectral multiplication, and '
                      'Frobenius Cauchy–Schwarz guarantees the true translation achieves the global peak.',
  'proof_method': 'Modular index substitution, 2D DFT orthogonality, and Frobenius Cauchy–Schwarz',
  'proof_steps': ["Substitute $r' = (r - \\Delta r)\\;\\mathrm{mod}\\; R$ and $c' = (c - \\Delta c)\\;\\mathrm{mod}\\; "
                  'C$ into the 2D DFT to factor out the linear phase $e^{-i 2\\pi(u\\Delta r/R + v\\Delta c/C)}$, '
                  'proving (1).',
                  'Expand $\\mathcal{F}_{\\mathrm{2D}}^{-1}\\{\\overline{\\hat{A}} \\odot \\hat{B}\\}[\\Delta r, '
                  '\\Delta c]$ and isolate the $u$- and $v$-exponential sums $\\sum_{u=0}^{R-1} e^{i 2\\pi u(r + '
                  "\\Delta r - r')/R}$ and $\\sum_{v=0}^{C-1} e^{i 2\\pi v(c + \\Delta c - c')/C}$.",
                  "Apply discrete orthogonality to collapse those sums to $R\\,\\delta_{r', r + \\Delta r}$ and "
                  "$C\\,\\delta_{c', c + \\Delta c}$ (modulo $R, C$), recovering $C(\\Delta r, \\Delta c)$ and proving "
                  '(2).',
                  'Because circular shifts are Frobenius isometries ($\\|S_{-\\Delta r, -\\Delta c} B\\|_F = \\|B\\|_F '
                  '= \\|A\\|_F$), Cauchy–Schwarz gives $C(\\Delta r, \\Delta c) = \\langle A, S_{-\\Delta r, -\\Delta '
                  'c} B \\rangle_F \\leq \\|A\\|_F^2$ with equality at $(\\Delta r^*, \\Delta c^*)$.'],
  'key_example': 'If a $4 \\times 4$ frame $B$ satisfies $B[(r + 1)\\;\\mathrm{mod}\\; 4, (c + 2)\\;\\mathrm{mod}\\; '
                 '4] = A[r, c]$, then $\\hat{B}[u, v] = e^{-i 2\\pi(u/4 + 2v/4)} \\hat{A}[u, v]$, so '
                 '$\\mathcal{F}_{\\mathrm{2D}}^{-1}\\{\\overline{\\hat{A}} \\odot \\hat{B}\\}$ peaks uniquely at '
                 '$(\\Delta r^*, \\Delta c^*) = (1, 2)$ with value $\\|A\\|_F^2$.'},
 {'id': 'FH02-T3',
  'code': 'FH02 · T3',
  'paper': 'FH02',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Hermitian Packing Extraction and Exact Recovery',
  'label_short': 'Two-FFT Hermitian Packing & Exactness',
  'plain_summary': 'Packing two real images into $A + iB$ extracts their exact cross-spectrum from a single forward 2D '
                   'FFT, reducing total cost to two 2D FFTs with guaranteed exact integer rounding.',
  'formal_statement_latex': 'Let $\\hat{Z} = \\mathcal{F}_{\\mathrm{2D}}\\{A + iB\\}$ for real $A, B \\in '
                            '\\mathbb{Z}^{R \\times C}$, and set $\\hat{Z}_-[u, v] = \\hat{Z}[(-u)\\;\\mathrm{mod}\\; '
                            'R, (-v)\\;\\mathrm{mod}\\; C]$. Pointwise at every $(u, v)$, '
                            '$\\overline{\\hat{A}}\\,\\hat{B} = -\\frac{i}{4}(\\overline{\\hat{Z}} + '
                            '\\hat{Z}_-)(\\hat{Z} - \\overline{\\hat{Z}_-})$, and IEEE-754 double precision recovers '
                            'every integer $C(\\Delta r, \\Delta c)$ exactly upon rounding.',
  'deep_explanation': 'Packing two real images into $A + iB$ extracts their exact cross-spectrum from a single forward '
                      '2D FFT, reducing total cost to two 2D FFTs with guaranteed exact integer rounding.',
  'proof_method': '2D Hermitian conjugate symmetry and IEEE-754 backward error analysis',
  'proof_steps': ['Since $A$ and $B$ are real, Hermitian symmetry gives $\\overline{\\hat{A}} = \\hat{A}_-$ and '
                  '$\\overline{\\hat{B}} = \\hat{B}_-$, whence $\\overline{\\hat{Z}_-} = \\hat{A} - i\\hat{B}$.',
                  'Solve the linear pair $\\hat{Z} = \\hat{A} + i\\hat{B}$ and $\\overline{\\hat{Z}_-} = \\hat{A} - '
                  'i\\hat{B}$ to obtain $\\hat{A} = \\frac{1}{2}(\\hat{Z} + \\overline{\\hat{Z}_-})$ and $\\hat{B} = '
                  '\\frac{1}{2i}(\\hat{Z} - \\overline{\\hat{Z}_-})$.',
                  'Multiply $\\overline{\\hat{A}} = \\frac{1}{2}(\\overline{\\hat{Z}} + \\hat{Z}_-)$ by $\\hat{B}$ to '
                  'yield $\\overline{\\hat{A}}\\,\\hat{B} = \\frac{1}{4i}(\\overline{\\hat{Z}} + \\hat{Z}_-)(\\hat{Z} '
                  '- \\overline{\\hat{Z}_-}) = -\\frac{i}{4}(\\overline{\\hat{Z}} + \\hat{Z}_-)(\\hat{Z} - '
                  '\\overline{\\hat{Z}_-})$.',
                  'Under $R, C \\leq 128$ and $|A|, |B| \\leq 1{,}000$, bound $|C| \\leq RC \\cdot 10^6 \\leq 1.64 '
                  '\\times 10^{10} \\ll 2^{53}$ and backward FFT error $O(u \\log(RC) \\|A\\|_F \\|B\\|_F) < 10^{-4} '
                  '\\ll 0.5$ ($u = 2^{-53}$), certifying exact rounding.'],
  'key_example': 'Packing two $128 \\times 128$ integer images into $Z = A + iB$ requires only two 2D FFTs total (one '
                 'forward on $Z$, one inverse), with peak $|C| \\leq 1.64 \\times 10^{10} \\ll 2^{53}$ and roundoff $< '
                 '10^{-4} \\ll 0.5$.'},
 {'id': 'FH07-T1',
  'code': 'FH07 · T1',
  'paper': 'FH07',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 3,
  'title': 'Circulant Diagonalization, Invertibility, and Conditioning',
  'label_short': 'Circulant Diagonalization & Conditioning',
  'plain_summary': 'The unitary DFT diagonalizes every circulant convolution matrix, turning $O(N^3)$ linear inversion '
                   'into pointwise spectral division with exact $\\ell_2$ noise amplification governed by $1 / \\min_k '
                   '|H[k]|$.',
  'formal_statement_latex': 'Let $U \\in \\mathbb{C}^{N \\times N}$ be the unitary DFT matrix $U_{k,n} = '
                            '\\frac{1}{\\sqrt{N}} \\omega_N^{kn}$. Then: (1) $C_h = U^* \\mathrm{diag}(H_0, \\ldots, '
                            'H_{N-1}) U$, so $Y[k] = H[k] X[k]$; (2) $C_h$ is invertible iff $H[k] \\neq 0$ for all '
                            '$k$, with condition number $\\kappa_2(C_h) = (\\max_k |H[k]|) / (\\min_k |H[k]|)$; and '
                            '(3) any perturbation $\\delta y$ induces error $\\|\\delta x\\|_2 \\leq \\|\\delta y\\|_2 '
                            '/ \\min_k |H[k]|$.',
  'deep_explanation': 'The unitary DFT diagonalizes every circulant convolution matrix, turning $O(N^3)$ linear '
                      'inversion into pointwise spectral division with exact $\\ell_2$ noise amplification governed by '
                      '$1 / \\min_k |H[k]|$.',
  'proof_method': 'Unitary DFT eigenvector verification and spectral norm bounds',
  'proof_steps': ['For column $u_k$ of $U^*$ ($(u_k)_n = \\frac{1}{\\sqrt{N}} \\omega_N^{-kn}$), substitute $j = (n - '
                  'm)\\;\\mathrm{mod}\\; N$ to show $(C_h u_k)_n = \\frac{1}{\\sqrt{N}} \\sum_{j=0}^{N-1} h[j] '
                  '\\omega_N^{-k(n-j)} = H[k](u_k)_n$.',
                  'Because $U^* U = I_N$, conclude $C_h = U^* \\Lambda U$ ($\\Lambda = \\mathrm{diag}(H)$), so '
                  'left-multiplying $y = C_h x$ by $\\sqrt{N} U$ yields $Y = \\Lambda X$.',
                  'By unitarity of $U$, the singular values of $C_h$ are $\\{|H[k]|\\}$, giving $\\det C_h = \\prod_k '
                  'H[k] \\neq 0 \\Leftrightarrow \\forall k,\\, H[k] \\neq 0$ and $\\kappa_2(C_h) = (\\max_k '
                  '|H[k]|)/(\\min_k |H[k]|)$.',
                  'From $C_h \\delta x = \\delta y$, bound $\\|\\delta x\\|_2 = \\|\\Lambda^{-1} U \\delta y\\|_2 '
                  '\\leq (\\min_k |H[k]|)^{-1} \\|U \\delta y\\|_2 = \\|\\delta y\\|_2 / \\min_k |H[k]|$.'],
  'key_example': 'For $N = 4$ and $h = (2, 1, 0, 0)$, $H = (3, 2 - i, 1, 2 + i)$ has $|H[k]| \\in \\{1, \\sqrt{5}, '
                 '3\\}$, so $C_h$ is invertible with $\\kappa_2(C_h) = 3$ and $\\|\\delta x\\|_2 \\leq \\|\\delta '
                 'y\\|_2$; in contrast, $h = (1, 1, 0, 0)$ yields $H[2] = 0$, making $C_h$ singular.'},
 {'id': 'FH07-T2',
  'code': 'FH07 · T2',
  'paper': 'FH07',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Correctness of Packed Quotients and Half-Size IFFT',
  'label_short': '1.5-FFT Packed Quotients & Half-IFFT',
  'plain_summary': 'Dual-real forward packing and half-size real-IFFT packing evaluate exact spectral deconvolution in '
                   'just $1.5$ complex FFTs instead of three.',
  'formal_statement_latex': 'Under Definition 2, $X[k] = i \\frac{Z[k] + \\overline{Z[N-k]}}{Z[k] - '
                            '\\overline{Z[N-k]}}$ equals $Y[k] / H[k]$ for $0 \\leq k \\leq M$ (with real ratios at $k '
                            '\\in \\{0, M\\}$), and $p[n] = x[2n] + i x[2n + 1]$ for all $0 \\leq n < M$.',
  'deep_explanation': 'Dual-real forward packing and half-size real-IFFT packing evaluate exact spectral deconvolution '
                      'in just $1.5$ complex FFTs instead of three.',
  'proof_method': 'Dual-real Hermitian unpacking and decimation-in-time half-size IFFT packing',
  'proof_steps': ['For real $y, h$, Hermitian symmetry gives $Z[k] = Y[k] + i H[k]$ and $\\overline{Z[N - k]} = Y[k] - '
                  'i H[k]$, so $Y[k] = \\frac{1}{2}(Z[k] + \\overline{Z[N - k]})$ and $H[k] = \\frac{1}{2i}(Z[k] - '
                  '\\overline{Z[N - k]})$.',
                  'Divide $Y[k]$ by $H[k]$ to cancel the factor of $1/2$ and obtain $X[k] = i \\frac{Z[k] + '
                  '\\overline{Z[N - k]}}{Z[k] - \\overline{Z[N - k]}}$ (reducing to $\\mathrm{Re}\\, Z[k] / '
                  '\\mathrm{Im}\\, Z[k]$ at $k \\in \\{0, M\\}$).',
                  'Split $x$ into even/odd halves $x_{\\mathrm{e}}[n] = x[2n]$ and $x_{\\mathrm{o}}[n] = x[2n + 1]$ '
                  'with length-$M$ DFTs $E, O$; decimation-in-time and $X[k + M] = \\overline{X[M - k]}$ give $2E[k] = '
                  'X[k] + \\overline{X[M - k]}$ and $2O[k] = \\omega_N^{-k}(X[k] - \\overline{X[M - k]})$.',
                  'Form $W[k] = 2(E[k] + i O[k])$: its unnormalized length-$M$ IFFT yields $2M(x_{\\mathrm{e}}[n] + i '
                  'x_{\\mathrm{o}}[n]) = N(x[2n] + i x[2n + 1])$, so dividing by $N$ recovers $p[n] = x[2n] + i x[2n + '
                  '1]$ in $1.5$ complex FFTs total.'],
  'key_example': 'At $N = 8{,}192$, packing $z = y + ih$ for one length-$8{,}192$ forward FFT and inverting $W$ with '
                 'one length-$4{,}096$ IFFT cuts cost from three full FFTs to $1.5$ FFTs, solving FH07 in 15.88 ms in '
                 'Rust.'},
 {'id': 'FH07-C1',
  'code': 'FH07 · C1',
  'paper': 'FH07',
  'series': 'Fourier',
  'kind': 'corollary',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Double-Precision Exact Integer Recovery',
  'label_short': 'IEEE-754 Exact Deconvolution Rounding',
  'plain_summary': 'The spectral floor $|H[k]| > 0.5$ keeps IEEE-754 double-precision FFT deconvolution error below '
                   '$10^{-3}$, guaranteeing exact rounding of every integer sample.',
  'formal_statement_latex': 'Under $|H[k]| > 0.5$, $|y_n| \\leq 4 \\times 10^8$, and $N \\leq 8{,}192$, IEEE-754 '
                            'double precision ($u = 2^{-53}$) satisfies $\\|\\hat{x} - x\\|_\\infty < 0.5$, '
                            'guaranteeing $\\mathrm{round}(\\hat{x}[n]) = x[n]$ for all $n$.',
  'deep_explanation': 'The spectral floor $|H[k]| > 0.5$ keeps IEEE-754 double-precision FFT deconvolution error below '
                      '$10^{-3}$, guaranteeing exact rounding of every integer sample.',
  'proof_method': 'Radix-2 FFT backward error bound combined with Theorem 1 perturbation bound',
  'proof_steps': ['Apply the standard radix-2 FFT backward error bound $\\|\\delta Z\\|_2 \\leq c u \\log_2(N) '
                  '\\|z\\|_2$ ($c \\approx 6$, $u = 2^{-53}$).',
                  'Bound the signal norm at maximum input scale: $\\|y\\|_2 \\leq \\sqrt{8192} \\cdot 4 \\times 10^8 < '
                  '3.63 \\times 10^{10}$.',
                  'Combine $\\min_k |H[k]| > 0.5$ with Theorem 1(3) to obtain $\\|\\hat{x} - x\\|_\\infty \\leq '
                  '\\|\\hat{x} - x\\|_2 \\leq 4 c u \\log_2(N) \\|y\\|_2$ up to lower-order terms.',
                  'Evaluate the numerical bound as $< 10^{-3} \\ll 0.5$ (leaving over a $500\\times$ margin to the '
                  'half-integer boundary), guaranteeing exact integer recovery on rounding.'],
  'key_example': 'At worst-case FH07 parameters ($N = 8{,}192$, $|y_n| = 4 \\times 10^8$, $|H[k]| > 0.5$), $\\|y\\|_2 '
                 '< 3.63 \\times 10^{10}$ and $u = 2^{-53} \\approx 1.11 \\times 10^{-16}$ keep max sample error below '
                 '$10^{-3} \\ll 0.5$.'},
 {'id': 'FH11-T1',
  'code': 'FH11 · T1',
  'paper': 'FH11',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Orthonormality and Zigzag Energy Conservation',
  'label_short': '8×8 DCT-II Parseval Conservation',
  'plain_summary': 'Orthogonality of the $8 \\times 8$ DCT-II preserves exact Frobenius energy across all 64 JPEG '
                   'zigzag bins, with total DC energy determined solely by block pixel sums.',
  'formal_statement_latex': 'Matrix $C$ is orthogonal ($C^\\top C = C C^\\top = I_8$). Across all $K$ blocks, '
                            '$E_{\\mathrm{DC}} + E_{\\mathrm{AC}} = \\sum_{z=0}^{63} E[z] = \\sum_{r=0}^{R-1} '
                            '\\sum_{c=0}^{C-1} B[r, c]^2$, with $E_{\\mathrm{DC}} = \\frac{1}{64} \\sum_{b=1}^K '
                            '\\left(\\sum_{r,c} B^{(b)}_{r,c}\\right)^2$.',
  'deep_explanation': 'Orthogonality of the $8 \\times 8$ DCT-II preserves exact Frobenius energy across all 64 JPEG '
                      'zigzag bins, with total DC energy determined solely by block pixel sums.',
  'proof_method': 'Cosine orthogonality and Frobenius-norm orthogonal invariance',
  'proof_steps': ['Apply product-to-sum to $(C C^\\top)_{u,w} = \\frac{\\alpha(u)\\alpha(w)}{2} \\sum_{r=0}^7 '
                  '\\left[\\cos\\frac{\\pi(2r+1)(u-w)}{16} + \\cos\\frac{\\pi(2r+1)(u+w)}{16}\\right]$.',
                  'Show $\\sum_{r=0}^7 e^{i\\pi(2r+1)m/16} = \\frac{1 - (-1)^m}{e^{-i\\pi m/16} - e^{i\\pi m/16}}$ is '
                  'purely imaginary for $1 \\leq |m| \\leq 14$, giving $\\sum_{r=0}^7 '
                  '\\cos\\left(\\frac{\\pi(2r+1)m}{16}\\right) = 8\\,\\delta_{m,0}$ and hence $(C C^\\top)_{u,w} = '
                  '\\delta_{u,w}$.',
                  'Invoke orthogonal invariance of the Frobenius norm: $\\|D^{(b)}\\|_F^2 = \\mathrm{tr}(C B^{(b)} '
                  'C^\\top C (B^{(b)})^\\top C^\\top) = \\|B^{(b)}\\|_F^2$.',
                  'Sum over $b = 1, \\ldots, K$ using the bijection $\\zeta$ to prove $E_{\\mathrm{DC}} + '
                  'E_{\\mathrm{AC}} = \\sum_{r,c} B[r, c]^2$, and evaluate $D^{(b)}_{0,0} = \\frac{1}{8}\\sum_{r,c} '
                  'B^{(b)}_{r,c}$ from $C_{0,r} = 1/\\sqrt{8}$.'],
  'key_example': 'For a constant $8 \\times 8$ block $B^{(1)}_{r,c} = 10$, spatial energy is $64 \\times 10^2 = '
                 '6{,}400$; $D^{(1)}_{0,0} = \\frac{1}{8}(640) = 80$ gives $E_{\\mathrm{DC}} = 6{,}400$ and '
                 '$E_{\\mathrm{AC}} = 0$, conserving total energy identically.'},
 {'id': 'FH11-T2',
  'code': 'FH11 · T2',
  'paper': 'FH11',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'AAN Factorization and Deferred Scaling',
  'label_short': 'AAN 5-Mult Deferred Scaling',
  'plain_summary': 'Factoring $C = S A$ cuts each 8-point DCT to five multiplications and defers all diagonal scaling '
                   'factors $s_u^2 s_v^2$ out of the per-block energy loop.',
  'formal_statement_latex': 'Matrix $C$ factors as $C = S A$ with diagonal $S = \\mathrm{diag}(s_0, \\ldots, s_7)$ and '
                            '5-multiplication butterfly matrix $A$. Thus for every frequency $(u, v)$, $\\sum_{b=1}^K '
                            '(D^{(b)}_{u,v})^2 = s_u^2 s_v^2 \\sum_{b=1}^K (A B^{(b)} A^\\top)_{u,v}^2$.',
  'deep_explanation': 'Factoring $C = S A$ cuts each 8-point DCT to five multiplications and defers all diagonal '
                      'scaling factors $s_u^2 s_v^2$ out of the per-block energy loop.',
  'proof_method': 'Even–odd symmetry split and 8-point Winograd AAN reduction',
  'proof_steps': ['Split inputs into symmetric sums $s_r = x_r + x_{7-r}$ and antisymmetric differences $d_r = x_r - '
                  'x_{7-r}$ ($r = 0, \\ldots, 3$) using $\\cos\\left(\\frac{\\pi(15-2r)u}{16}\\right) = (-1)^u '
                  '\\cos\\left(\\frac{\\pi(2r+1)u}{16}\\right)$.',
                  'Evaluate the even half with one multiplication ($C_4$) via $e_{0,1} = s_{0,1} + s_{3,2}$, $f_{0,1} '
                  '= s_{0,1} - s_{3,2}$, and $z_1 = (f_0 + f_1) C_4$, verifying $(Ax)_u = s_u^{-1}(Cx)_u$ for $u \\in '
                  '\\{0, 2, 4, 6\\}$.',
                  "Reduce the odd half via Arai–Agui–Nakajima's 8-point Winograd core using four multiplications "
                  '($C_4, C_6, M_2, M_4$) to obtain $(Ax)_u = 4\\cos(u\\pi/16)(Cx)_u$ for $u \\in \\{1, 3, 5, 7\\}$ (5 '
                  'scalar multiplications total).',
                  'Substitute $C = S A$ into $D^{(b)} = C B^{(b)} C^\\top = S(A B^{(b)} A^\\top)S$ so $D^{(b)}_{u,v} = '
                  's_u s_v (A B^{(b)} A^\\top)_{u,v}$; squaring and summing over $b$ pulls $s_u^2 s_v^2$ outside the '
                  'block loop.'],
  'key_example': 'On a $128 \\times 128$ image ($K = 256$ blocks), direct 4D DCT uses $4{,}096 K = 1{,}048{,}576$ '
                 'multiplications, whereas separable 2D AAN uses $80 K = 20{,}480$ multiplications (51.2x fewer) plus '
                 'just 64 deferred scalings by $s_u^2 s_v^2$.'},
 {'id': 'FH11-T3',
  'code': 'FH11 · T3',
  'paper': 'FH11',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Gram-Matrix Collapse Equivalence',
  'label_short': 'Gram-Matrix Vertical Transform Collapse',
  'plain_summary': 'Accumulating eight $8 \\times 8$ symmetric Gram matrices after horizontal AAN eliminates per-block '
                   'vertical transforms completely, computing all 64 zigzag energies in $O(RC)$ time.',
  'formal_statement_latex': 'Let $Y^{(b)} = B^{(b)} A^\\top$, let $c_u^\\top$ be row $u$ of $C$, and let '
                            "$G^{(v)}_{r,r'} = \\sum_{b=1}^K Y^{(b)}_{r,v} Y^{(b)}_{r',v}$. Then for all $(u, v) \\in "
                            '\\{0, \\ldots, 7\\}^2$, $\\sum_{b=1}^K (D^{(b)}_{u,v})^2 = s_v^2 c_u^\\top G^{(v)} c_u = '
                            "s_v^2 \\sum_{0 \\leq r \\leq r' \\leq 7} (2 - \\delta_{r,r'}) C_{u,r} C_{u,r'} "
                            "G^{(v)}_{r,r'}$, executing in $O(RC)$ arithmetic operations overall.",
  'deep_explanation': 'Accumulating eight $8 \\times 8$ symmetric Gram matrices after horizontal AAN eliminates '
                      'per-block vertical transforms completely, computing all 64 zigzag energies in $O(RC)$ time.',
  'proof_method': 'Quadratic-form factorization and symmetric upper-triangular accumulation',
  'proof_steps': ['Write $D^{(b)} = C B^{(b)} C^\\top = C (B^{(b)} A^\\top) S = C Y^{(b)} S$ so column $v$ satisfies '
                  '$D^{(b)}_{u,v} = s_v (c_u^\\top y^{(b)}_{\\cdot, v})$.',
                  'Square and sum over blocks $b = 1, \\ldots, K$, pulling $s_v^2 c_u^\\top$ and $c_u$ outside to form '
                  '$s_v^2 c_u^\\top \\left(\\sum_{b=1}^K y^{(b)}_{\\cdot, v} (y^{(b)}_{\\cdot, v})^\\top\\right) c_u = '
                  's_v^2 c_u^\\top G^{(v)} c_u$.',
                  "Exploit symmetry $G^{(v)}_{r,r'} = G^{(v)}_{r',r}$ to group off-diagonal pairs $r < r'$ with weight "
                  "$2 - \\delta_{r,r'}$, reducing each $G^{(v)}$ to 36 upper-triangular dot products.",
                  'Sum work: horizontal AAN costs $O(K)$, eight 36-entry Gram matrices cost $288 K = O(RC)$ '
                  'multiply-adds, and the 64 final contractions cost $O(1)$.'],
  'key_example': 'For $K = 256$ blocks ($128 \\times 128$ image), Gram-matrix collapse avoids all $2{,}048$ per-block '
                 'vertical 1D DCTs by accumulating 8 symmetric $8 \\times 8$ Gram matrices ($288 \\times 256 = '
                 '73{,}728$ multiply-adds via math.sumprod) and contracting once.'},
 {'id': 'FH15-T1',
  'code': 'FH15 · T1',
  'paper': 'FH15',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Homomorphic Echo Deconvolution and Rahmonic Series',
  'label_short': 'Homomorphic Log-Spectrum Rahmonic Series',
  'plain_summary': 'Taking the regularized log power spectrum homomorphically turns multiplicative comb-filter echo '
                   'interference into a uniformly convergent additive cosine ripple without null singularities.',
  'formal_statement_latex': 'Let $y[n] = x[n] + \\alpha x[(n - d)\\;\\mathrm{mod}\\; N]$ ($|\\alpha| < 1$, $0 < d < '
                            'M$) and $\\omega_k = 2\\pi k / N$. Whenever $|Y[k]|^2 > 0$, $\\ln|Y[k]|^2 = \\ln|X[k]|^2 '
                            '+ 2\\sum_{m=1}^{\\infty} \\frac{(-1)^{m-1} \\alpha^m}{m} \\cos(m \\omega_k d)$, '
                            'converging uniformly in $k$. Moreover, $L_y[k] = \\ln|Y[k]|^2 + O(|Y[k]|^{-2})$ on active '
                            'bins while remaining finite at spectral nulls.',
  'deep_explanation': 'Taking the regularized log power spectrum homomorphically turns multiplicative comb-filter echo '
                      'interference into a uniformly convergent additive cosine ripple without null singularities.',
  'proof_method': 'Circular shift factorization and complex Maclaurin logarithm expansion',
  'proof_steps': ['By circular shift invariance, factor the spectrum as $Y[k] = X[k](1 + \\alpha e^{-i\\omega_k d})$ '
                  'so $\\ln|Y[k]|^2 = \\ln|X[k]|^2 + \\ln|1 + \\alpha e^{-i\\omega_k d}|^2$.',
                  'Because $|\\alpha e^{-i\\omega_k d}| = |\\alpha| < 1$, expand the principal logarithm uniformly as '
                  '$\\ln(1 + z) = \\sum_{m=1}^{\\infty} \\frac{(-1)^{m-1}}{m} z^m$ with $z = \\alpha e^{-i\\omega_k '
                  'd}$.',
                  'Apply $\\ln|w|^2 = 2\\,\\mathrm{Re}\\ln(w)$ to obtain $\\ln|1 + \\alpha e^{-i\\omega_k d}|^2 = '
                  '2\\sum_{m=1}^{\\infty} \\frac{(-1)^{m-1} \\alpha^m}{m} \\cos(m \\omega_k d)$.',
                  'For regularization $s = |Y[k]|^2 > 0$, note $0 < \\ln(s + 1) - \\ln s \\leq s^{-1}$ while $\\ln(0 + '
                  '1) = 0$ prevents $-\\infty$ singularities at spectral nulls.'],
  'key_example': 'For an echo $y[n] = x[n] + 0.5 x[(n - 20)\\;\\mathrm{mod}\\; N]$, the comb-filter ripple expands as '
                 '$\\cos(20\\omega_k) - \\frac{1}{4}\\cos(40\\omega_k) + \\frac{1}{12}\\cos(60\\omega_k) - \\cdots$, '
                 'while $+1$ regularization alters bins with $|Y[k]|^2 = 10^4$ by $< 10^{-4}$ and maps nulls to $0$.'},
 {'id': 'FH15-T2',
  'code': 'FH15 · T2',
  'paper': 'FH15',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Rahmonic Impulses and Primary Peak Dominance',
  'label_short': 'Rahmonic Impulses & Peak Dominance',
  'plain_summary': "The inverse DFT converts the echo's log-spectral ripple into an alternating impulse train whose "
                   'positive primary spike at quefrency $q = d$ is at least three times larger than every higher '
                   'positive rahmonic.',
  'formal_statement_latex': 'The $N$-point inverse DFT of $E[k] = \\ln|1 + \\alpha e^{-i\\omega_k d}|^2$ equals '
                            '$c_{\\mathrm{echo}}[q] = \\sum_{m=1}^{\\infty} \\frac{(-1)^{m-1} \\alpha^m}{m} '
                            '(\\delta_{q, \\,md\\;\\mathrm{mod}\\; N} + \\delta_{q, \\,(-md)\\;\\mathrm{mod}\\; N})$. '
                            'For $\\alpha \\in (0, 1)$ and unaliased low-order multiples, the primary spike at $q = d$ '
                            'has positive height $\\alpha$, the second rahmonic at $q = 2d$ is negative ($-\\alpha^2 / '
                            '2$), and every odd rahmonic $m \\geq 3$ satisfies $\\alpha^m / m \\leq \\alpha^3 / 3 < '
                            '\\alpha / 3$.',
  'deep_explanation': "The inverse DFT converts the echo's log-spectral ripple into an alternating impulse train whose "
                      'positive primary spike at quefrency $q = d$ is at least three times larger than every higher '
                      'positive rahmonic.',
  'proof_method': 'Term-by-term inverse DFT and alternating rahmonic amplitude comparison',
  'proof_steps': ['Justify term-by-term inverse DFT of the rahmonic cosine series via uniform convergence from Theorem '
                  '1.',
                  'Write $2\\cos(m\\omega_k d) = e^{i 2\\pi k m d / N} + e^{-i 2\\pi k m d / N}$ and apply '
                  '$\\frac{1}{N} \\sum_{k=0}^{N-1} e^{i 2\\pi k(q \\pm md)/N} = \\delta_{q, \\,(\\mp '
                  'md)\\;\\mathrm{mod}\\; N}$ to obtain the impulse train $c_{\\mathrm{echo}}[q]$.',
                  'Evaluate amplitudes $a_m = (-1)^{m-1} \\alpha^m / m$ for $\\alpha \\in (0, 1)$: $a_1 = +\\alpha > '
                  '0$, $a_2 = -\\alpha^2 / 2 < 0$, and $0 < a_m \\leq \\alpha^3 / 3 < \\alpha / 3$ for all odd $m '
                  '\\geq 3$.',
                  'Since smooth source log-spectra concentrate below $Q_{\\min}$, maximizing $c[q]$ over $[Q_{\\min}, '
                  'Q_{\\max}]$ cleanly isolates the primary delay $q = d$.'],
  'key_example': 'For $\\alpha = 0.6$ and delay $d = 25$, $c_{\\mathrm{echo}}[q]$ places $+0.600$ at $q = 25$, a '
                 'negative spike $-0.180$ at $q = 50$, and $+0.072 < 0.200$ at $q = 75$, ensuring '
                 '$\\mathrm{arg\\,max}\\, c[q]$ uniquely picks $q = 25$.'},
 {'id': 'FH15-T3',
  'code': 'FH15 · T3',
  'paper': 'FH15',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Even Symmetry and Half-Size FFT Reduction',
  'label_short': 'Even Cepstrum & Dual N/2-FFT Packing',
  'plain_summary': 'Real-even symmetry halves both the forward real FFT and inverse real-even IFFT to length-$N/2$ '
                   'complex transforms, cutting total cepstral FLOPs in half.',
  'formal_statement_latex': 'For real $x \\in \\mathbb{R}^N$, $c[q] \\in \\mathbb{R}$ is even ($c[q] = c[(N - '
                            'q)\\;\\mathrm{mod}\\; N]$). Definition 2 computes exact $L[0 \\ldots M]$ and '
                            '$\\tilde{c}[n] = N(c[2n] + i c[2n + 1])$ ($0 \\leq n < M$) in $O(N \\log N)$ time.',
  'deep_explanation': 'Real-even symmetry halves both the forward real FFT and inverse real-even IFFT to length-$N/2$ '
                      'complex transforms, cutting total cepstral FLOPs in half.',
  'proof_method': 'Real-even DFT symmetry and even/odd decimation-in-time packing',
  'proof_steps': ['From realness of $x$, $|X[N - k]|^2 = |X[k]|^2$ implies $L[N - k] = L[k] \\in \\mathbb{R}$, so '
                  '$c[q] = \\frac{1}{N} \\sum_{k=0}^{N-1} L[k] \\cos(2\\pi k q / N) \\in \\mathbb{R}$ obeys $c[N - q] '
                  '= c[q]$, justifying $Q_{\\max} < N/2$.',
                  'For forward packing, let $E = \\mathcal{F}_M\\{x_{\\mathrm{even}}\\}$ and $O = '
                  '\\mathcal{F}_M\\{x_{\\mathrm{odd}}\\}$; solving $Z[k] = E[k] + i O[k]$ and $\\overline{Z[M - k]} = '
                  'E[k] - i O[k]$ gives $E[k], O[k]$, and substituting into $X[k] = E[k] + \\omega_N^k O[k]$ proves '
                  'the forward formula.',
                  'For inverse packing, split $c$ into $c_{\\mathrm{e}}[n] = c[2n]$ and $c_{\\mathrm{o}}[n] = c[2n + '
                  '1]$ with DFTs $C_{\\mathrm{e}}, C_{\\mathrm{o}}$; real-even symmetry gives $L[M - k] = L[k + M] = '
                  'C_{\\mathrm{e}}[k] - \\omega_N^k C_{\\mathrm{o}}[k]$, so $W[k] = 2(C_{\\mathrm{e}}[k] + i '
                  'C_{\\mathrm{o}}[k])$ matches Definition 2.',
                  'An unnormalized length-$M$ IFFT of $W$ produces $\\tilde{c}[n] = 2M(c_{\\mathrm{e}}[n] + i '
                  'c_{\\mathrm{o}}[n]) = N(c[2n] + i c[2n + 1])$, executing both transforms as two length-$N/2$ FFTs '
                  'in $O(N \\log N)$ time with half the FLOPs.'],
  'key_example': 'At $N = 8{,}192$ ($M = 4{,}096$), real-even symmetry restricts search to $q < 4{,}096$, and dual '
                 'packing runs two length-$4{,}096$ complex FFTs instead of two length-$8{,}192$ transforms, peaking '
                 'at 15.25 ms in Rust.'},
 {'id': 'XH17-T1',
  'code': 'XH17 · T1',
  'paper': 'XH17',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Bandlimited Fractional Delay and Peak Uniqueness',
  'label_short': 'Bandlimited Delay & Peak Uniqueness',
  'plain_summary': 'A bandlimited fractional circular shift rotates each Fourier bin linearly in phase, and the '
                   'continuous cross-correlation attains a unique global maximum at $\\delta$ iff the active frequency '
                   'indices are coprime with $N$.',
  'formal_statement_latex': 'Let $x(\\tau) = \\frac{1}{N}\\left(X[0] + 2\\sum_{k=1}^{M-1} \\mathrm{Re}(X[k] e^{i 2\\pi '
                            'k \\tau / N}) + X[M]\\cos(\\pi\\tau)\\right)$ be the periodic-sinc interpolant of $x \\in '
                            '\\mathbb{R}^N$. If $X[M] = 0$ and $y[n] = x(n - \\delta)$ ($\\delta \\in [0, N)$), then: '
                            '(1) $Y[k] = X[k] e^{-i 2\\pi k \\delta / N}$ ($0 \\leq k < M$), $Y[M] = 0$; and (2) '
                            '$R(\\tau) \\leq R(\\delta) = \\sum_{k=0}^{N-1} |X[k]|^2$, with strict inequality for all '
                            '$\\tau \\not\\equiv \\delta \\;(\\mathrm{mod}\\; N)$ iff $\\gcd(\\{k \\in [1, M - 1] : '
                            'X[k] \\neq 0\\} \\cup \\{N\\}) = 1$.',
  'deep_explanation': 'A bandlimited fractional circular shift rotates each Fourier bin linearly in phase, and the '
                      'continuous cross-correlation attains a unique global maximum at $\\delta$ iff the active '
                      'frequency indices are coprime with $N$.',
  'proof_method': "Periodic-sinc DFT uniqueness, half-angle identity, and Bézout's identity",
  'proof_steps': ['Write $x(\\tau) = \\frac{1}{N} \\sum_{|k| < M} X[k] e^{i 2\\pi k \\tau / N}$ and evaluate at $\\tau '
                  '= n - \\delta$ to get $y[n] = \\frac{1}{N} \\sum_{|k| < M} (X[k] e^{-i 2\\pi k \\delta / N}) e^{i '
                  '2\\pi k n / N}$; DFT uniqueness fixes $Y[k] = X[k] e^{-i 2\\pi k \\delta / N}$ and $Y[M] = 0$.',
                  'Substitute $C[k] = |X[k]|^2 e^{-i 2\\pi k \\delta / N}$ into $R(\\tau)$ and apply $1 - \\cos\\theta '
                  '= 2\\sin^2(\\theta/2)$ to derive $R(\\delta) - R(\\tau) = 4\\sum_{k=1}^{M-1} |X[k]|^2 '
                  '\\sin^2\\left(\\frac{\\pi k(\\tau - \\delta)}{N}\\right) \\geq 0$.',
                  'Note that equality holds iff $k(\\tau - \\delta)/N \\in \\mathbb{Z}$ for every active frequency $k$ '
                  'with $X[k] \\neq 0$.',
                  "By Bézout's identity, this is equivalent to $g(\\tau - \\delta)/N \\in \\mathbb{Z}$ where $g = "
                  '\\gcd(\\{k : X[k] \\neq 0\\} \\cup \\{N\\})$, forcing $\\tau \\equiv \\delta \\;(\\mathrm{mod}\\; '
                  'N)$ iff $g = 1$.'],
  'key_example': 'For $N = 8$ and $x[n] = \\cos(2\\pi n / 8)$ (active $k = 1$, $\\gcd(1, 8) = 1$) shifted by $\\delta '
                 '= 1.25$, $R(\\tau)$ peaks uniquely at $\\tau = 1.25$ with $R(1.25) = 32$; if only $k = 2$ is active, '
                 '$\\gcd(2, 8) = 2 > 1$ creates duplicate peaks at $1.25$ and $5.25$.'},
 {'id': 'XH17-T2',
  'code': 'XH17 · T2',
  'paper': 'XH17',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Two-FFT Exact 2N-Point Half-Sample Packing',
  'label_short': 'Two-FFT Exact 2N-Grid Packing',
  'plain_summary': 'Packing the cross-spectrum and its half-sample phase-shifted copy into one length-$N$ array '
                   'recovers all $2N$ integer and half-integer correlation values from only two length-$N$ FFTs.',
  'formal_statement_latex': 'In Definition 2, $U[k] = 4i\\, C[k]$ ($1 \\leq k < M$), $c_{\\mathrm{nyq}} = 4\\, C[M]$, '
                            'and $h = \\mathcal{F}_N\\{H\\}$ evaluates integer and half-integer lags simultaneously: '
                            '$h[m] = 4\\left(R(m + \\frac{1}{2}) - \\mathrm{Re}\\, C[0]\\right) + 4i\\left(R(m) - '
                            '\\mathrm{Re}\\, C[0]\\right)$.',
  'deep_explanation': 'Packing the cross-spectrum and its half-sample phase-shifted copy into one length-$N$ array '
                      'recovers all $2N$ integer and half-integer correlation values from only two length-$N$ FFTs.',
  'proof_method': 'Hermitian cross-spectrum unpacking and conjugate-pair real/imaginary folding',
  'proof_steps': ['Use real symmetry $X[k] = \\frac{1}{2}(Z[k] + \\overline{Z[N - k]})$ and $Y[k] = \\frac{1}{2i}(Z[k] '
                  '- \\overline{Z[N - k]})$ to verify $4i\\,\\overline{X[k]} Y[k] = U[k]$ and $4 C[M] = '
                  'c_{\\mathrm{nyq}}$.',
                  'Rewrite $\\sin(\\pi k / N) - i\\cos(\\pi k / N) = -i e^{i\\pi k / N}$ so $V[k] = 4 C[k] e^{i\\pi k '
                  '/ N}$ carries the exact half-sample phase shift.',
                  'In $h[m] = \\sum_{j=0}^{N-1} H[j] e^{-i 2\\pi m j / N}$, bin $j = M$ contributes $i '
                  'c_{\\mathrm{nyq}} \\cos(\\pi m)$, while each pair $(k, N - k)$ contributes $\\overline{(V[k] - '
                  'U[k]) e^{i 2\\pi m k / N}} + (V[k] + U[k]) e^{i 2\\pi m k / N} = 2\\,\\mathrm{Re}(V[k] e^{i 2\\pi m '
                  'k / N}) + 2i\\,\\mathrm{Im}(U[k] e^{i 2\\pi m k / N})$.',
                  'Identify $\\mathrm{Re}(V[k] e^{i 2\\pi m k / N}) = 4\\,\\mathrm{Re}(C[k] e^{i 2\\pi k(m + 1/2)/N})$ '
                  '(with $\\cos(\\pi(m + 1/2)) = 0$) and $\\mathrm{Im}(U[k] e^{i 2\\pi m k / N}) = '
                  '4\\,\\mathrm{Re}(C[k] e^{i 2\\pi m k / N})$ to recover $4(R(m + \\frac{1}{2}) - \\mathrm{Re}\\, '
                  'C[0])$ and $4(R(m) - \\mathrm{Re}\\, C[0])$ in $\\mathrm{Re}\\, h[m]$ and $\\mathrm{Im}\\, h[m]$.'],
  'key_example': 'At $N = 4{,}096$, zero-padded IFFT to 0.01-sample spacing requires $\\geq 128 N = 524{,}288$ points, '
                 'whereas Theorem 2 computes the entire exact $8{,}192$-point half-sample correlation grid using just '
                 'two length-$4{,}096$ radix-4 FFTs.'},
 {'id': 'XH17-T3',
  'code': 'XH17 · T3',
  'paper': 'XH17',
  'series': 'Fourier',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Safeguarded Secant Convergence and Complexity',
  'label_short': 'Safeguarded Secant–Bisection Convergence',
  'plain_summary': 'Sampling $R(\\tau)$ at $2\\times$ Nyquist brackets the global peak within width 1, where '
                   'safeguarded secant–bisection on the exact trigonometric derivative converges superlinearly to $< '
                   '10^{-6}$-sample accuracy in $O(N \\log N)$ time.',
  'formal_statement_latex': "Function $\\tilde{R}'(\\tau)$ obeys $\\tilde{R}'(\\tau) = \\frac{2N}{\\pi} R'(\\tau)$. On "
                            'any local-maximum bracket $[\\tau_0 - 0.5, \\tau_0 + 0.5]$ enclosing a root $\\delta$ of '
                            "$\\tilde{R}'(\\tau) = 0$ with $R''(\\delta) < 0$, safeguarded secant–bisection maintains "
                            '$\\delta \\in [\\mathrm{lo}_t, \\mathrm{hi}_t]$, achieves superlinear order $\\varphi = '
                            '(1 + \\sqrt{5})/2 \\approx 1.618$ near $\\delta$, and guarantees $|\\tau_t - \\delta| '
                            '\\leq 2^{-t}$ ($2^{-16} \\approx 1.53 \\times 10^{-5} \\ll 0.005$) in $O(N \\log N)$ '
                            'total time.',
  'deep_explanation': 'Sampling $R(\\tau)$ at $2\\times$ Nyquist brackets the global peak within width 1, where '
                      'safeguarded secant–bisection on the exact trigonometric derivative converges superlinearly to '
                      '$< 10^{-6}$-sample accuracy in $O(N \\log N)$ time.',
  'proof_method': 'Termwise differentiation, 2x-Nyquist lobe isolation, and bracketed secant–bisection analysis',
  'proof_steps': ['Differentiate $4(R(\\tau) - \\mathrm{Re}\\, C[0]) = 2\\sum_{k=1}^{M-1} \\mathrm{Im}(U[k] e^{i 2\\pi '
                  "k \\tau / N}) + c_{\\mathrm{nyq}} \\cos(\\pi\\tau)$ termwise to obtain $4 R'(\\tau) = "
                  "\\frac{2\\pi}{N} \\tilde{R}'(\\tau)$, matching stationary points exactly.",
                  'Observe that $R(\\tau)$ has maximum harmonic $M = N/2$, so the $2N$-point half-sample grid samples '
                  '$R$ at $2\\times$ its Nyquist rate and isolates each main lobe within width $1$ around its coarse '
                  'peak $\\tau_0$.',
                  "Update $\\mathrm{lo} \\leftarrow \\tau$ when $\\tilde{R}'(\\tau) > 0$ and $\\mathrm{hi} \\leftarrow "
                  "\\tau$ when $\\tilde{R}'(\\tau) < 0$, falling back to bisection whenever a secant (or initial "
                  'parabolic/discrete-Newton) step leaves $(\\mathrm{lo}, \\mathrm{hi})$.',
                  'Guarantee worst-case error $\\leq 2^{-16} \\approx 1.53 \\times 10^{-5} \\ll 0.005$ while accepted '
                  'secant steps converge at golden-ratio order $\\varphi \\approx 1.618$ to $|\\Delta\\tau| < '
                  '10^{-6}$; two length-$N$ FFTs plus $\\leq 8 \\times 16$ $O(N)$ evaluations run in $O(N \\log N)$ '
                  'time.'],
  'key_example': 'Starting from a coarse half-sample bracket of width $1$, at most 16 safeguarded secant–bisection '
                 'steps guarantee error $\\leq 1.53 \\times 10^{-5}$ (more than $300\\times$ tighter than the $0.005$ '
                 'rounding margin for $0.01$-multiples), finishing in 7.27 ms in Rust.'}]
