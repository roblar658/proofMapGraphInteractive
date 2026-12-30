"""All 55 theorems, lemmas, and corollaries extracted from the 18 FFT IEEE papers."""

from __future__ import annotations

FFT_NODES: list[dict] = [{'id': 'FE02-T1',
  'code': 'FE02 · T1',
  'paper': 'FE02',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Involution and Fixed-Point Structure',
  'label_short': 'Involution & Palindrome Fixed Points',
  'plain_summary': 'Bit reversal is its own inverse, decomposing into palindromic fixed points and disjoint index '
                   'swaps that enable O(1)-extra-space in-place reordering.',
  'formal_statement_latex': 'For every $k \\geq 0$, $\\mathrm{rev}_k$ is an involutory bijection '
                            '($\\mathrm{rev}_k(\\mathrm{rev}_k(i)) = i$), so $P_k = P_k^\\top = P_k^{-1}$ is symmetric '
                            'orthogonal, possessing exactly $2^{\\lceil k/2 \\rceil}$ fixed points and $(2^k - '
                            '2^{\\lceil k/2 \\rceil})/2$ disjoint $2$-cycles.',
  'deep_explanation': 'Bit reversal is its own inverse, decomposing into palindromic fixed points and disjoint index '
                      'swaps that enable O(1)-extra-space in-place reordering.',
  'proof_method': 'Direct index substitution and palindromic bit counting',
  'proof_steps': ['Base case $k = 0$: $\\mathrm{rev}_0(\\mathrm{rev}_0(0)) = 0$ has $2^0 = 1$ fixed point.',
                  'For $k \\geq 1$, re-index $r = k - 1 - j$ to get $\\mathrm{rev}_k(i) = \\sum_{r=0}^{k-1} b_{k-1-r} '
                  '2^r$, so its $r$-th bit is $c_r = b_{k-1-r}$; applying $\\mathrm{rev}_k$ again gives '
                  '$\\sum_{r=0}^{k-1} c_r 2^{k-1-r} = \\sum_{r=0}^{k-1} b_{k-1-r} 2^{k-1-r} = i$.',
                  'Because $(P_k)_{i,m} = 1 \\Leftrightarrow m = \\mathrm{rev}_k(i) \\Leftrightarrow i = '
                  '\\mathrm{rev}_k(m) \\Leftrightarrow (P_k)_{m,i} = 1$, $P_k = P_k^\\top$ and $P_k^2 = I_N$, proving '
                  'symmetry and orthogonality.',
                  'Fixed points satisfy $b_j = b_{k-1-j}$ for $0 \\leq j < \\lfloor k/2 \\rfloor$, leaving $\\lceil '
                  'k/2 \\rceil$ free bits ($2^{\\lceil k/2 \\rceil}$ palindromes); remaining indices partition into '
                  '$(2^k - 2^{\\lceil k/2 \\rceil})/2$ disjoint swaps $(i, \\mathrm{rev}_k(i))$ with $i < '
                  '\\mathrm{rev}_k(i)$.'],
  'key_example': 'For $k = 3$ ($N = 8$), $\\mathrm{rev}_3 = (0, 4, 2, 6, 1, 5, 3, 7)$ has $2^{\\lceil 3/2 \\rceil} = '
                 '4$ palindromic fixed points $\\{0, 2, 5, 7\\}$ ($000, 010, 101, 111$) and $(8 - 4)/2 = 2$ disjoint '
                 '$2$-cycles $(1 \\leftrightarrow 4)$ and $(3 \\leftrightarrow 6)$.'},
 {'id': 'FE02-L1',
  'code': 'FE02 · L1',
  'paper': 'FE02',
  'series': 'FFT',
  'kind': 'lemma',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Gold–Rader Recurrence and Parity Equivalence',
  'label_short': 'Gold–Rader DP & Parity Split',
  'plain_summary': 'The k-bit reversal satisfies both the O(N) Gold–Rader shift recurrence and exact concatenation of '
                   '(k-1)-bit reversals on even and odd subsequences.',
  'formal_statement_latex': 'For $k \\geq 1$, $N = 2^k$, and all $i \\in \\mathbb{Z}_N$: (1) $\\mathrm{rev}_k(i) = '
                            '\\lfloor \\mathrm{rev}_k(\\lfloor i/2 \\rfloor)/2 \\rfloor + (i\\ \\mathrm{mod}\\ 2) '
                            '2^{k-1}$; (2) with $x_{\\mathrm{even}} = (x_{2m})_{m=0}^{N/2-1}$ and $x_{\\mathrm{odd}} = '
                            '(x_{2m+1})_{m=0}^{N/2-1}$, $\\Pi_k(x) = \\Pi_{k-1}(x_{\\mathrm{even}}) \\Vert '
                            '\\Pi_{k-1}(x_{\\mathrm{odd}})$.',
  'deep_explanation': 'The k-bit reversal satisfies both the O(N) Gold–Rader shift recurrence and exact concatenation '
                      'of (k-1)-bit reversals on even and odd subsequences.',
  'proof_method': 'Binary LSB and MSB decomposition',
  'proof_steps': ['Write $i = \\sum_{j=0}^{k-1} b_j 2^j$ so $b_0 = i\\ \\mathrm{mod}\\ 2$ and $\\lfloor i/2 \\rfloor = '
                  '\\sum_{r=0}^{k-2} b_{r+1} 2^r$.',
                  'Evaluate $\\mathrm{rev}_k(\\lfloor i/2 \\rfloor) = \\sum_{r=0}^{k-2} b_{r+1} 2^{k-1-r} = 2 '
                  '\\sum_{j=1}^{k-1} b_j 2^{k-1-j}$; halving and adding $b_0 2^{k-1}$ recovers $\\mathrm{rev}_k(i)$, '
                  'proving the Gold–Rader recurrence.',
                  'For (2), split on the MSB: $i = b_{k-1} 2^{k-1} + q$ with $q = \\sum_{j=0}^{k-2} b_j 2^j \\in '
                  '\\mathbb{Z}_{2^{k-1}}$, yielding $\\mathrm{rev}_k(i) = 2\\,\\mathrm{rev}_{k-1}(q) + b_{k-1}$.',
                  'Hence $y_i = x_{2\\,\\mathrm{rev}_{k-1}(q)} = (\\Pi_{k-1}(x_{\\mathrm{even}}))_q$ when $b_{k-1} = '
                  '0$ and $y_i = x_{2\\,\\mathrm{rev}_{k-1}(q)+1} = (\\Pi_{k-1}(x_{\\mathrm{odd}}))_q$ when $b_{k-1} = '
                  '1$; concatenating halves proves parity equivalence.'],
  'key_example': 'For $k = 3$ ($N = 8$) and $i = 5 = (101)_2$: $\\lfloor i/2 \\rfloor = 2$, $\\mathrm{rev}_3(2) = 2$, '
                 'so $\\lfloor 2/2 \\rfloor + 1 \\cdot 4 = 5 = \\mathrm{rev}_3(5)$; recursively splitting '
                 '$[x_0,\\dots,x_7]$ by even/odd parity produces $[x_0, x_4, x_2, x_6, x_1, x_5, x_3, x_7]$.'},
 {'id': 'FE02-T2',
  'code': 'FE02 · T2',
  'paper': 'FE02',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 2,
  'title': 'Radix-2 DIT Leaf-Order Isomorphism',
  'label_short': 'Cooley–Tukey DIT Leaf Order',
  'plain_summary': 'Bit-reversing an input array places every sample at the exact leaf position of the Cooley–Tukey '
                   'DIT recursion tree so iterative stages operate contiguously in place.',
  'formal_statement_latex': 'In a length-$2^k$ radix-2 DIT recursion tree where depth $d \\in \\{0, \\dots, k-1\\}$ '
                            'routes even indices left ($c_d = 0$) and odd indices right ($c_d = 1$), the leaf at path '
                            '$i = (c_0 c_1 \\dots c_{k-1})_2$ receives input $x_{\\mathrm{rev}_k(i)}$.',
  'deep_explanation': 'Bit-reversing an input array places every sample at the exact leaf position of the Cooley–Tukey '
                      'DIT recursion tree so iterative stages operate contiguously in place.',
  'proof_method': 'Mathematical induction on k via Lemma 1',
  'proof_steps': ['Base case $k = 0$: the single leaf $0$ receives $x_0 = x_{\\mathrm{rev}_0(0)}$.',
                  'Inductive hypothesis: assume the leaf isomorphism holds for all length-$2^{k-1}$ radix-2 DIT trees.',
                  'At depth $0$, the root routes $x_{\\mathrm{even}}$ to $c_0 = 0$ and $x_{\\mathrm{odd}}$ to $c_0 = '
                  '1$; leaf $i = c_0 2^{k-1} + q$ ($q = (c_1 \\dots c_{k-1})_2$) sits at local index $q$ of its '
                  'subtree.',
                  'By the inductive hypothesis, leaf $i$ receives element $\\mathrm{rev}_{k-1}(q)$ of '
                  '$x_{\\mathrm{even}}$ or $x_{\\mathrm{odd}}$, i.e., $x_{2\\,\\mathrm{rev}_{k-1}(q) + c_0} = '
                  'x_{\\mathrm{rev}_k(i)}$ by Lemma 1.'],
  'key_example': 'For $k = 3$ ($N = 8$), leaf path $i = 3 = (011)_2$ branches even ($c_0=0$), odd ($c_1=1$), odd '
                 '($c_2=1$), landing on input index $2(2\\cdot 1 + 1) + 0 = 6 = (110)_2 = \\mathrm{rev}_3(3)$, so leaf '
                 '$3$ receives $x_6$.'},
 {'id': 'FE06-T1',
  'code': 'FE06 · T1',
  'paper': 'FE06',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Circular Aliasing Wrap-Around Equivalence',
  'label_short': 'Circular Wrap-Around Aliasing Criterion',
  'plain_summary': 'Circular convolution aliases tail samples at offset M onto leading samples, matching exact linear '
                   'convolution for all inputs if and only if M >= L_1 + L_2 - 1.',
  'formal_statement_latex': 'For any $M \\geq \\max(L_1, L_2)$ and $n \\in \\{0, \\dots, M-1\\}$, '
                            '$y_{\\mathrm{cyc}}^{(M)}[n] = \\sum_{r=0}^{\\infty} y_{\\mathrm{lin}}[n + rM] = '
                            'y_{\\mathrm{lin}}[n] + y_{\\mathrm{lin}}[n + M]$, where $y_{\\mathrm{lin}}[m] = 0$ for $m '
                            '\\geq L_1 + L_2 - 1$. Hence $y_{\\mathrm{cyc}}^{(M)}[n] = y_{\\mathrm{lin}}[n]$ for all '
                            '$0 \\leq n \\leq L_1 + L_2 - 2$ and arbitrary $(x, h)$ if and only if $M \\geq L_1 + L_2 '
                            '- 1$.',
  'deep_explanation': 'Circular convolution aliases tail samples at offset M onto leading samples, matching exact '
                      'linear convolution for all inputs if and only if M >= L_1 + L_2 - 1.',
  'proof_method': 'Modular index splitting and extremal impulse counterexample',
  'proof_steps': ['Since $\\tilde{x}_k = 0$ for $k \\geq L_1$, the $M$-point circular sum reduces to '
                  '$\\sum_{k=0}^{L_1-1} x_k \\tilde{h}_{(n-k)\\ \\mathrm{mod}\\ M}$ with $n - k \\in (-M, M)$.',
                  'Split at $k \\leq n$ (where $(n-k)\\ \\mathrm{mod}\\ M = n-k$) and $k > n$ (where $(n-k)\\ '
                  '\\mathrm{mod}\\ M = n-k+M$) to obtain $y_{\\mathrm{cyc}}^{(M)}[n] = y_{\\mathrm{lin}}[n] + '
                  'y_{\\mathrm{lin}}[n+M]$; all $r \\geq 2$ terms vanish since $n + rM \\geq 2M > L_1 + L_2 - 2$.',
                  'Sufficiency: if $M \\geq L_1 + L_2 - 1$, then $n + M \\geq L_1 + L_2 - 1$ for all $n \\geq 0$, '
                  'forcing $y_{\\mathrm{lin}}[n+M] = 0$ and $y_{\\mathrm{cyc}}^{(M)}[n] = y_{\\mathrm{lin}}[n]$.',
                  'Necessity: if $\\max(L_1, L_2) \\leq M \\leq L_1 + L_2 - 2$, impulses $x = e_{L_1-1}$ and $h = '
                  'e_{L_2-1}$ give $y_{\\mathrm{lin}}[m] = \\delta_{m, L_1+L_2-2}$, causing $y_{\\mathrm{lin}}[n_0] = '
                  '0 \\neq 1 = y_{\\mathrm{cyc}}^{(M)}[n_0]$ at $n_0 = L_1 + L_2 - 2 - M$.'],
  'key_example': 'For $L_1 = L_2 = 4$ and undersized $M = 6 < 7$, impulses $x = e_3, h = e_3$ yield '
                 '$y_{\\mathrm{lin}}[6] = 1$, which wraps to $n_0 = 6 - 6 = 0$ so $y_{\\mathrm{cyc}}^{(6)}[0] = 1 '
                 '\\neq 0 = y_{\\mathrm{lin}}[0]$.'},
 {'id': 'FE06-T2',
  'code': 'FE06 · T2',
  'paper': 'FE06',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Minimal Radix-2 Size and Bit-Length Identity',
  'label_short': 'Bit-Length Minimal Power-of-Two Formula',
  'plain_summary': 'The minimal radix-2 FFT length equals 2^(bit_length(S - 2)) for S >= 3, enabling exact O(1) '
                   'bit-level computation with zero floating-point rounding risk.',
  'formal_statement_latex': 'For $S = L_1 + L_2 \\geq 2$, the minimal power of two $N = 2^k \\geq S - 1$ is uniquely '
                            '$N = 2^{\\lceil \\log_2(S-1) \\rceil}$, satisfying $N = 1$ for $S = 2$ and $N = '
                            '2^{\\mathrm{bit\\_length}(S-2)}$ for $S \\geq 3$, where $\\mathrm{bit\\_length}(u) = '
                            '\\lfloor \\log_2 u \\rfloor + 1$ for $u \\in \\mathbb{Z}_{\\geq 1}$.',
  'deep_explanation': 'The minimal radix-2 FFT length equals 2^(bit_length(S - 2)) for S >= 3, enabling exact O(1) '
                      'bit-level computation with zero floating-point rounding risk.',
  'proof_method': 'Strict monotonicity of powers of two and integer interval equivalence',
  'proof_steps': ['By strict monotonicity of $k \\mapsto 2^k$, the minimal integer exponent with $2^k \\geq S - 1$ is '
                  'uniquely $k^* = \\lceil \\log_2(S - 1) \\rceil$.',
                  'For the boundary case $S = 2$ ($L_1 = L_2 = 1$), $S - 1 = 1$ gives $N = 2^0 = 1$.',
                  'For $S \\geq 3$, let $m = \\mathrm{bit\\_length}(S - 2) \\geq 1$; by definition of bit length, '
                  '$2^{m-1} \\leq S - 2 < 2^m$.',
                  'Adding $1$ gives $2^{m-1} < S - 1 \\leq 2^m$, hence $m - 1 < \\log_2(S - 1) \\leq m$, so $\\lceil '
                  '\\log_2(S - 1) \\rceil = m$ and $N = 2^m = 1 \\ll \\mathrm{bit\\_length}(S - 2)$.'],
  'key_example': 'For $L_1 = 5, L_2 = 5$ ($S = 10$), $S - 2 = 8 = (1000)_2$ has $\\mathrm{bit\\_length}(8) = 4$, '
                 'giving $N = 2^4 = 16 \\geq 9$ and $Z = 2(16) - 10 = 22$ via exact integer bit operations without '
                 'floating-point logarithms.'},
 {'id': 'FE06-C1',
  'code': 'FE06 · C1',
  'paper': 'FE06',
  'series': 'FFT',
  'kind': 'corollary',
  'difficulty': 'Easy',
  'layer': 2,
  'title': 'Padding Overhead and 64-Bit Overflow Safety',
  'label_short': 'Padding Bounds & 64-Bit Safety',
  'plain_summary': 'Total zero-padding overhead stays tightly within [S - 2, 3S - 4), while worst-case 10^9 inputs '
                   'reach 2N = 2^32 and require 64-bit unsigned arithmetic.',
  'formal_statement_latex': 'With $N = 2^k$ from Theorem 2 and $Z = 2N - S$: $Z = 0$ for $k = 0$, and $S - 2 \\leq Z '
                            '\\leq \\frac{3}{2} N - 2 < 3S - 4$ for $k \\geq 1$. For $L_1, L_2 \\leq 10^9$, $N \\leq '
                            '2^{31}$, $2N \\leq 2^{32}$, and $Z \\leq 3 \\cdot 2^{30} - 2 = 3{,}221{,}225{,}470$, so '
                            '$32$-bit signed/unsigned arithmetic overflows and $64$-bit unsigned arithmetic is '
                            'strictly required.',
  'deep_explanation': 'Total zero-padding overhead stays tightly within [S - 2, 3S - 4), while worst-case 10^9 inputs '
                      'reach 2N = 2^32 and require 64-bit unsigned arithmetic.',
  'proof_method': 'Extremal minimality inequalities on S - 1',
  'proof_steps': ['Since $N \\geq S - 1$, $Z = 2N - S \\geq 2(S - 1) - S = S - 2$, attained tightly when $S - 1 = '
                  '2^k$.',
                  'For $k \\geq 1$, minimality of $N = 2^k$ forces $S - 1 \\geq 2^{k-1} + 1$, so $S \\geq \\frac{1}{2} '
                  'N + 2$ and $Z = 2N - S \\leq \\frac{3}{2} N - 2$.',
                  'For $S \\geq 3$, $N \\leq 2(S - 2)$ implies $Z \\leq 3S - 8 < 3S - 4$.',
                  'Under $L_1, L_2 \\leq 10^9$, $S - 1 \\leq 2 \\cdot 10^9 - 1 < 2^{31}$, so $N \\leq 2^{31}$; at $S = '
                  '2^{30} + 2$, $N = 2^{31}$, $2N = 2^{32}$, and $Z = 3 \\cdot 2^{30} - 2 > 2^{31} - 1$, overflowing '
                  'both signed and unsigned $32$-bit types.'],
  'key_example': 'At $S = 2^{30} + 2$ (e.g., $L_1 = L_2 = 2^{29} + 1 \\leq 10^9$), $N = 2^{31}$ overflows i32, $2N = '
                 '2^{32}$ overflows u32, and $Z = 3{,}221{,}225{,}470$ fits cleanly in u64.'},
 {'id': 'FE09-T1',
  'code': 'FE09 · T1',
  'paper': 'FE09',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'LTI Impulse Response and Ring Isomorphism',
  'label_short': 'LTI Convolution & Z[z] Isomorphism',
  'plain_summary': 'Every discrete-time LTI FIR filter acts identically to linear convolution and is algebraically '
                   'isomorphic to exact polynomial multiplication in Z[z].',
  'formal_statement_latex': 'Any discrete-time LTI operator $\\mathcal{T}$ with unit-impulse response $h = '
                            '\\mathcal{T}(\\delta)$ supported on $\\{0, \\dots, M-1\\}$ satisfies $(\\mathcal{T} x)_n '
                            '= (x * h)_n$ for every $x$ supported on $\\{0, \\dots, N-1\\}$, and $Y(z) = X(z) H(z)$ in '
                            '$\\mathbb{Z}[z]$.',
  'deep_explanation': 'Every discrete-time LTI FIR filter acts identically to linear convolution and is algebraically '
                      'isomorphic to exact polynomial multiplication in Z[z].',
  'proof_method': 'Unit-impulse basis decomposition and polynomial Cauchy expansion',
  'proof_steps': ['Decompose $x = \\sum_{k=0}^{N-1} x_k \\delta_k$, where $\\delta_k[n] = \\delta[n - k]$ is the '
                  'shifted unit impulse.',
                  'Apply linearity and time-invariance ($\\mathcal{T}(\\delta_k)[n] = h[n - k]$) to obtain '
                  '$(\\mathcal{T} x)[n] = \\sum_{k=0}^{N-1} x_k h[n - k]$.',
                  'Restrict to the support $0 \\leq n - k < M$ where $h[n - k]$ can be nonzero, matching $k \\in '
                  '[k_{\\min}(n), k_{\\max}(n)]$ identically.',
                  'In $\\mathbb{Z}[z]$, expand $X(z)H(z) = \\sum_{k=0}^{N-1}\\sum_{j=0}^{M-1} x_k h_j z^{k+j}$ and '
                  'collect terms with $k + j = n$ to yield $\\sum_{n=0}^{N+M-2} y_n z^n = Y(z)$.'],
  'key_example': 'For $x = (1, 2)$ ($X(z) = 1 + 2z$) and $h = (3, -1, 4)$ ($H(z) = 3 - z + 4z^2$), $X(z)H(z) = 3 + 5z '
                 '+ 2z^2 + 8z^3$, matching $(x * h) = (3, 5, 2, 8)$ identically.'},
 {'id': 'FE09-T2',
  'code': 'FE09 · T2',
  'paper': 'FE09',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Exact 64-Bit Bounds and Carry-Free Packing',
  'label_short': 'Karatsuba i64 & Kronecker Packing Safety',
  'plain_summary': 'Tight magnitude bounds prove both 5-level Karatsuba recursion stays safely within signed 64-bit '
                   'integers and base-2^64 Kronecker packing recovers all outputs carry-free.',
  'formal_statement_latex': 'Under $|x_i|, |h_j| \\leq A$, every output obeys $|y_n| \\leq \\min(N, M) A^2$. For FE09 '
                            '($N, M \\leq 800, A = 10^5$): (1) $|y_n| \\leq 8 \\times 10^{12} < 2^{43} \\ll 2^{63} - '
                            '1$ and all Karatsuba intermediates stay strictly within i64; (2) with $B = 2^{64}$ and $H '
                            '= 2^{63}$, $Q = X(B)H(B) + \\sum_{n=0}^{L-1} H B^n = \\sum_{n=0}^{L-1} (y_n + H) B^n$ '
                            'satisfies $0 < y_n + H < B$, uniquely recovering every $y_n$ with zero cross-limb '
                            'carries.',
  'deep_explanation': 'Tight magnitude bounds prove both 5-level Karatsuba recursion stays safely within signed 64-bit '
                      'integers and base-2^64 Kronecker packing recovers all outputs carry-free.',
  'proof_method': 'Triangle inequality, recursive depth-doubling bound, and base-B uniqueness',
  'proof_steps': ['Each convolution entry sums at most $\\min(N, M)$ products bounded by $A^2$, so $|y_n| \\leq 800 '
                  '\\cdot 10^{10} = 8 \\times 10^{12} < 2^{43}$.',
                  'Halving $S \\leq 800$ down to cutoff $32$ takes at most $d = \\lceil \\log_2(800/32) \\rceil = 5$ '
                  'Karatsuba levels; each level at most doubles entries via $a_0 + a_1$, keeping leaf operands $\\leq '
                  '2^5 A = 3.2 \\times 10^6$.',
                  'Length-$32$ leaf products stay below $32(3.2 \\times 10^6)^2 \\approx 3.28 \\times 10^{14}$, and '
                  'recombination $z_1 - z_0 - z_2$ keeps all intermediates under $10^{16} \\ll 2^{63} - 1$, certifying '
                  'exact i64 arithmetic.',
                  'Evaluating $Y(z) = X(z)H(z)$ at $z = B = 2^{64}$ and adding $\\sum H B^n$ gives $Q = '
                  '\\sum_{n=0}^{L-1}(y_n + 2^{63})B^n$ with $0 < y_n + 2^{63} < 2^{64} = B$, so base-$B$ uniqueness '
                  'recovers each $y_n$ carry-free.'],
  'key_example': 'At worst case $N = M = 800, A = 10^5$, $5$ Karatsuba levels cap leaf sums at $3.28 \\times 10^{14}$ '
                 'and recombinations at $< 10^{16} \\ll 9.22 \\times 10^{18}$, while $y_n + 2^{63} \\in (2^{63} - '
                 '8\\times 10^{12}, 2^{63} + 8\\times 10^{12}) \\subset (0, 2^{64})$ avoids carries completely.'},
 {'id': 'FE09-T3',
  'code': 'FE09 · T3',
  'paper': 'FE09',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 2,
  'title': 'Direct, Karatsuba, and FFT Crossover',
  'label_short': 'Schoolbook vs. Karatsuba vs. FFT Scaling',
  'plain_summary': 'At short-to-medium filter lengths N <= 800, exact integer Karatsuba and Kronecker methods '
                   'outperform floating-point FFTs without rounding risk while beating O(N^2) schoolbook loops.',
  'formal_statement_latex': 'For $N = M$, direct convolution requires $N^2$ multiplications; Karatsuba takes '
                            '$\\Theta(N^{\\log_2 3}) \\approx \\Theta(N^{1.585})$ integer operations; and radix-2 FFT '
                            'convolution of length $K = 2^{\\lceil \\log_2(2N-1) \\rceil}$ requires $\\frac{3}{2} K '
                            '\\log_2 K + K$ complex multiplications.',
  'deep_explanation': 'At short-to-medium filter lengths N <= 800, exact integer Karatsuba and Kronecker methods '
                      'outperform floating-point FFTs without rounding risk while beating O(N^2) schoolbook loops.',
  'proof_method': 'Master Theorem recurrence and FFT butterfly counting',
  'proof_steps': ['Direct schoolbook evaluation visits every index pair $(k, j) \\in \\mathbb{Z}_N^2$ once, executing '
                  'exactly $N^2$ scalar multiplications.',
                  'Splitting $A = A_0 + z^m A_1$ and $B = B_0 + z^m B_1$ ($m = \\lfloor N/2 \\rfloor$) computes $AB = '
                  'Z_0 + z^m(Z_1 - Z_0 - Z_2) + z^{2m} Z_2$ from three half-size products $Z_0 = A_0 B_0$, $Z_2 = A_1 '
                  'B_1$, $Z_1 = (A_0 + A_1)(B_0 + B_1)$.',
                  'The recurrence $T(N) = 3T(\\lceil N/2 \\rceil) + O(N)$ solves to $\\Theta(N^{\\log_2 3}) \\approx '
                  '\\Theta(N^{1.585})$ by the Master Theorem.',
                  'FFT convolution pads to $K \\in [2N - 1, 4N - 4]$ and runs three length-$K$ radix-2 FFTs '
                  '($\\frac{1}{2} K \\log_2 K$ mults each) plus $K$ pointwise products, totaling $\\frac{3}{2} K '
                  '\\log_2 K + K = \\Theta(N \\log N)$, which wins asymptotically while exact Karatsuba/Kronecker wins '
                  'for $N \\leq 800$.'],
  'key_example': 'At $N = M = 800$, schoolbook needs $6.4 \\times 10^5$ mults, Karatsuba uses $800^{1.585} \\approx '
                 '3.96 \\times 10^4$ exact integer ops, and FFT needs $K = 2048$ ($\\approx 3.58 \\times 10^4$ complex '
                 'mults plus trig/padding overhead and rounding error).'},
 {'id': 'FE10-T1',
  'code': 'FE10 · T1',
  'paper': 'FE10',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Bit-Insertion Bijection and Disjoint Partition',
  'label_short': 'Bit-Insertion Butterfly Address Bijection',
  'plain_summary': 'Inserting a 0 or 1 at bit position s - 1 maps each butterfly rank directly to disjoint operand '
                   'pairs in O(1) bitwise logic without division or nested loops.',
  'formal_statement_latex': 'For every stage $s \\in \\{1, \\dots, k\\}$ and rank $t \\in \\{0, \\dots, N/2 - 1\\}$ '
                            'with $\\mathrm{mask} = H - 1 = 2^{s-1} - 1$ and $\\mathrm{hi} = '
                            '\\overline{\\mathrm{mask}}$: (1) $i(t) = ((t \\wedge \\mathrm{hi}) \\ll 1) \\mid (t '
                            '\\wedge \\mathrm{mask})$ and $j(t) = i(t) + H = i(t) \\mid 2^{s-1}$ identically equal '
                            '$(gL + r, gL + r + H)$, inserting bit $0$ (resp. $1$) at position $s - 1$; (2) the $N/2$ '
                            'unordered pairs $\\{\\{i(t), j(t)\\} : 0 \\leq t < N/2\\}$ partition $\\mathbb{Z}_N$ into '
                            'pairwise disjoint $2$-element sets.',
  'deep_explanation': 'Inserting a 0 or 1 at bit position s - 1 maps each butterfly rank directly to disjoint operand '
                      'pairs in O(1) bitwise logic without division or nested loops.',
  'proof_method': 'Bitwise Euclidean decomposition and explicit inverse rank mapping',
  'proof_steps': ['Write $t = gH + r$ with $g = \\lfloor t / 2^{s-1} \\rfloor \\in [0, G - 1]$ and $r = t\\ '
                  '\\mathrm{mod}\\ 2^{s-1} \\in [0, H - 1]$; since $\\mathrm{mask} = 2^{s-1} - 1$ has $(s - 1)$ '
                  'trailing ones, $t \\wedge \\mathrm{mask} = r$ and $t \\wedge \\overline{\\mathrm{mask}} = g \\cdot '
                  '2^{s-1}$.',
                  'Shifting left by $1$ yields $(t \\wedge \\overline{\\mathrm{mask}}) \\ll 1 = g \\cdot 2^s = gL$ '
                  'with lowest $s$ bits zero, so bitwise OR with $r < 2^{s-1}$ equals integer addition $gL + r = '
                  'i(t)$.',
                  'Because bit $(s - 1)$ of $i(t) = g \\cdot 2^s + r$ is $0$, adding $H = 2^{s-1}$ produces no carry '
                  'and sets bit $(s - 1)$ to $1$: $j(t) = i(t) + H = i(t) \\mid 2^{s-1} < N$.',
                  'Conversely, any $u = \\sum_{p=0}^{k-1} b_p 2^p \\in \\mathbb{Z}_N$ uniquely determines $r(u) = '
                  '\\sum_{p=0}^{s-2} b_p 2^p$, $g(u) = \\sum_{p=s}^{k-1} b_p 2^{p-s}$, and rank $t(u) = g(u)H + r(u)$, '
                  'mapping to $i(t(u))$ if $b_{s-1} = 0$ and $j(t(u))$ if $b_{s-1} = 1$.'],
  'key_example': 'For $N = 8$ ($k = 3$) at stage $s = 2$ ($H = 2, L = 4, G = 2, \\mathrm{mask} = 1$), inserting bit '
                 '$0$/$1$ at bit position $1$ maps ranks $t = 0, 1, 2, 3$ to disjoint pairs $\\{0, 2\\}, \\{1, 3\\}, '
                 '\\{4, 6\\}, \\{5, 7\\}$ partitioning $\\mathbb{Z}_8$.'},
 {'id': 'FE10-T2',
  'code': 'FE10 · T2',
  'paper': 'FE10',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Twiddle Schedule and Stage-Wise DFT Invariance',
  'label_short': 'Stage-Wise In-Place DFT Invariant',
  'plain_summary': 'Applying in-place radix-2 butterflies with twiddle W_N^(rG) inductively merges contiguous H-point '
                   'DFTs into exact L-point DFTs until stage k yields the full N-point DFT.',
  'formal_statement_latex': 'Let $A^{(0)}[u] = x_{\\mathrm{rev}_k(u)}$ and $W_m = e^{-2\\pi i/m}$. At stage $s \\in '
                            '\\{1, \\dots, k\\}$, updating each pair $(i, j) = (gL + r, gL + r + H)$ in place via '
                            '$A^{(s)}[i] = A^{(s-1)}[i] + W_L^r A^{(s-1)}[j]$ and $A^{(s)}[j] = A^{(s-1)}[i] - W_L^r '
                            'A^{(s-1)}[j]$ with $W_L^r = W_N^{rG}$ maintains that block $A^{(s)}[gL \\dots (g+1)L - '
                            '1]$ holds the $L$-point DFT of $(x_{m \\cdot 2^{k-s} + '
                            '\\mathrm{rev}_{k-s}(g)})_{m=0}^{L-1}$; hence $A^{(k)}$ is the $N$-point DFT of $x$.',
  'deep_explanation': 'Applying in-place radix-2 butterflies with twiddle W_N^(rG) inductively merges contiguous '
                      'H-point DFTs into exact L-point DFTs until stage k yields the full N-point DFT.',
  'proof_method': 'Induction on stage s via the Danielson–Lanczos identity',
  'proof_steps': ['Base case $s = 0$ ($L = 1, G = N$): $A^{(0)}[g] = x_{\\mathrm{rev}_k(g)}$ is its own $1$-point DFT.',
                  'Assuming the invariant at stage $s - 1$ ($H = 2^{s-1}$, $2G$ groups), stage-$s$ group $g$ merges '
                  'stage-$(s-1)$ blocks $2g$ and $2g + 1$; using $\\mathrm{rev}_{k-s+1}(2g + c) = '
                  '\\mathrm{rev}_{k-s}(g) + c \\cdot 2^{k-s}$ ($c \\in \\{0, 1\\}$), those blocks hold the $H$-point '
                  "DFTs $E[r]$ and $O[r]$ of the even and odd entries of group $g$'s length-$L$ subsequence.",
                  'By the Danielson–Lanczos identity with $W_L^H = -1$ and $W_L^r = e^{-2\\pi i r/(N/G)} = W_N^{rG}$, '
                  '$Y[r] = E[r] + W_L^r O[r]$ and $Y[r+H] = E[r] - W_L^r O[r]$ for $0 \\leq r < H$.',
                  'Because $(gL + r, gL + r + H)$ are pairwise disjoint by Theorem 1, updates occur strictly in place; '
                  'at $s = k$ ($L = N, G = 1$), $A^{(k)}$ equals the full $N$-point DFT.'],
  'key_example': 'For $N = 8$ ($k = 3$) at stage $s = 2$ ($L = 4, H = 2, G = 2$), group $g = 0$ merges the $2$-point '
                 'DFTs of $(x_0, x_4)$ and $(x_2, x_6)$ with twiddles $W_4^0 = W_8^0 = 1$ and $W_4^1 = W_8^2 = -i$ '
                 'into the $4$-point DFT of $(x_0, x_2, x_4, x_6)$.'},
 {'id': 'FE10-C1',
  'code': 'FE10 · C1',
  'paper': 'FE10',
  'series': 'FFT',
  'kind': 'corollary',
  'difficulty': 'Easy',
  'layer': 2,
  'title': 'Exact Operation Count and Parallel Depth',
  'label_short': 'Exact Butterfly Count & Depth',
  'plain_summary': 'The iterative radix-2 schedule uses exactly (N/2) log_2 N complex multiplications, N log_2 N '
                   'complex additions, parallel depth log_2 N, and O(1) address generation per butterfly.',
  'formal_statement_latex': 'Across all $k = \\log_2 N$ stages, the schedule executes exactly $(N/2)\\log_2 N$ '
                            'butterflies, requiring $(N/2)\\log_2 N$ complex multiplications and $N\\log_2 N$ complex '
                            'additions with parallel depth $\\log_2 N$, while bit-insertion generates each pair in '
                            '$O(1)$ combinational time ($O(M)$ total for FE10).',
  'deep_explanation': 'The iterative radix-2 schedule uses exactly (N/2) log_2 N complex multiplications, N log_2 N '
                      'complex additions, parallel depth log_2 N, and O(1) address generation per butterfly.',
  'proof_method': 'Summation over k = log_2 N independent stages',
  'proof_steps': ['Each stage $s \\in \\{1, \\dots, k\\}$ executes $G \\cdot H = N/2$ mutually disjoint butterflies by '
                  'Theorem 1.',
                  'Each butterfly performs $1$ complex multiplication $W_L^r A^{(s-1)}[j]$ and $2$ complex '
                  'additions/subtractions.',
                  'Summing over $k = \\log_2 N$ stages yields exactly $(N/2)\\log_2 N$ complex multiplications and '
                  '$N\\log_2 N$ complex additions.',
                  'Within-stage disjointness gives parallel depth $\\log_2 N$, and constant-width bitwise insertion '
                  'produces $M$ pairs in $O(M)$ time.'],
  'key_example': 'At $N = 65{,}536$ ($k = 16$), the full iterative FFT executes $32{,}768 \\times 16 = 524{,}288$ '
                 'butterflies ($524{,}288$ complex multiplications and $1{,}048{,}576$ complex additions) across '
                 'parallel depth $16$.'},
 {'id': 'FE16-T1',
  'code': 'FE16 · T1',
  'paper': 'FE16',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Shift Unitarity, Fourier Diagonalization, and Symmetry',
  'label_short': 'Shift Unitarity & Lag Symmetry',
  'plain_summary': 'Circular shifts are unitary operators diagonalized by the DFT into linear phase rotations, and '
                   'autocorrelation at lag d equals the direct inner product <x, S_d x> = R(N - d).',
  'formal_statement_latex': 'Let $\\omega_N = e^{-2\\pi i/N}$ and $(F_N)_{k,n} = \\omega_N^{kn}$. For every $d \\in '
                            '\\mathbb{Z}_N$: (1) $S_d$ is unitary on $\\mathbb{C}^N$ with $S_d^* = S_d^\\top = '
                            'S_d^{-1} = S_{(N-d)\\ \\mathrm{mod}\\ N}$, and $F_N S_d F_N^{-1} = \\mathrm{diag}(1, '
                            '\\omega_N^d, \\dots, \\omega_N^{(N-1)d})$; (2) for any $x \\in \\mathbb{R}^N$, $R(d) = '
                            '\\langle x, S_d x \\rangle = R((N-d)\\ \\mathrm{mod}\\ N)$, where $\\langle x, S_d x '
                            '\\rangle = \\sum_{i=0}^{N-1} x_i y_i$.',
  'deep_explanation': 'Circular shifts are unitary operators diagonalized by the DFT into linear phase rotations, and '
                      'autocorrelation at lag d equals the direct inner product <x, S_d x> = R(N - d).',
  'proof_method': 'Permutation bijectivity and modular index substitution',
  'proof_steps': ['Because $i \\mapsto (i - d)\\ \\mathrm{mod}\\ N$ is a bijection on $\\mathbb{Z}_N$, $S_d$ is a real '
                  'permutation matrix, so $S_d^* = S_d^\\top = S_d^{-1}$; composing $S_{(N-d)\\ \\mathrm{mod}\\ N}$ '
                  'with $S_d$ shifts by $-(N-d) - d \\equiv 0\\ (\\mathrm{mod}\\ N)$, proving $S_d^{-1} = S_{(N-d)\\ '
                  '\\mathrm{mod}\\ N}$.',
                  'Applying $F_N$ to $S_d x$ and substituting $m = (n - d)\\ \\mathrm{mod}\\ N$ yields $(F_N S_d x)_k '
                  '= \\omega_N^{kd} \\sum_{m=0}^{N-1} x_m \\omega_N^{km} = \\omega_N^{kd} (F_N x)_k$, establishing '
                  '$F_N S_d F_N^{-1} = \\mathrm{diag}(\\omega_N^{kd})_{k=0}^{N-1}$.',
                  'Re-index $R(d) = \\sum_{i=0}^{N-1} x_i x_{(i+d)\\ \\mathrm{mod}\\ N}$ by $j = (i + d)\\ '
                  '\\mathrm{mod}\\ N$ so $i = (j - d)\\ \\mathrm{mod}\\ N$ and $x_i = y_j$, giving $R(d) = '
                  '\\sum_{j=0}^{N-1} x_j y_j = \\langle x, S_d x \\rangle$.',
                  'Since $(j - d)\\ \\mathrm{mod}\\ N = (j + (N - d))\\ \\mathrm{mod}\\ N$, the same sum equals $R((N '
                  '- d)\\ \\mathrm{mod}\\ N)$, proving even circular lag symmetry and branch-free inner-product '
                  'evaluation.'],
  'key_example': 'For $x = (1, 2, 3, 4)$, $N = 4$, and $d = 1$: $y = S_1 x = (4, 1, 2, 3)$, so $\\langle x, S_1 x '
                 '\\rangle = 1\\cdot 4 + 2\\cdot 1 + 3\\cdot 2 + 4\\cdot 3 = 24 = R(1) = R(3)$.'},
 {'id': 'FE16-T2',
  'code': 'FE16 · T2',
  'paper': 'FE16',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Discrete Wiener–Khinchin Theorem',
  'label_short': 'Discrete Wiener–Khinchin PSD Duality',
  'plain_summary': 'The circular autocorrelation and the power spectral density |X|^2 form an exact N-point DFT pair.',
  'formal_statement_latex': 'Let $X = F_N x$ be the $N$-point DFT of $x \\in \\mathbb{R}^N$. Then the DFT of the '
                            'circular autocorrelation vector $R$ equals the power spectral density $|X|^2$: $(F_N R)_k '
                            '= |X_k|^2$ and $R(d) = \\frac{1}{N} \\sum_{k=0}^{N-1} |X_k|^2 \\omega_N^{-dk}$.',
  'deep_explanation': 'The circular autocorrelation and the power spectral density |X|^2 form an exact N-point DFT '
                      'pair.',
  'proof_method': 'Double-sum modular substitution and real-signal conjugate factorization',
  'proof_steps': ['Expand $(F_N R)_k = \\sum_{d=0}^{N-1} (\\sum_{i=0}^{N-1} x_i x_{(i+d)\\ \\mathrm{mod}\\ N}) '
                  '\\omega_N^{kd}$.',
                  'Substitute $m = (i + d)\\ \\mathrm{mod}\\ N$ (so $d \\equiv m - i\\ (\\mathrm{mod}\\ N)$ and '
                  '$\\omega_N^{kd} = \\omega_N^{km} \\omega_N^{-ki}$).',
                  'Factor the double sum into $(\\sum_{i=0}^{N-1} x_i \\omega_N^{-ki})(\\sum_{m=0}^{N-1} x_m '
                  '\\omega_N^{km}) = \\overline{X_k} X_k = |X_k|^2$, using $x \\in \\mathbb{R}^N$ so $\\sum x_i '
                  '\\omega_N^{-ki} = \\overline{X_k}$.',
                  'Apply the inverse DFT $F_N^{-1} = \\frac{1}{N} F_N^*$ to recover $R(d) = \\frac{1}{N} '
                  '\\sum_{k=0}^{N-1} |X_k|^2 \\omega_N^{-dk}$.'],
  'key_example': 'For $x = (1, 0, -1, 0)$ ($N = 4$), $X = (0, 2, 0, 2)$ has power spectral density $|X|^2 = (0, 4, 0, '
                 '4)$, whose inverse DFT yields $R = (2, 0, -2, 0)$ matching direct lags $d = 0, 1, 2, 3$.'},
 {'id': 'FE16-C1',
  'code': 'FE16 · C1',
  'paper': 'FE16',
  'series': 'FFT',
  'kind': 'corollary',
  'difficulty': 'Easy',
  'layer': 2,
  'title': 'Peak Bound, Overflow Safety, and Complexity Trade-off',
  'label_short': 'Cauchy–Schwarz Peak & i64/i128 Safety',
  'plain_summary': 'Autocorrelation magnitude is maximized at zero lag R(0) = ||x||_2^2 <= 1.6384e16, ensuring exact '
                   'O(N) integer single-lag evaluation that beats FFT overhead.',
  'formal_statement_latex': 'For all $x \\in \\mathbb{R}^N$ and $d \\in \\mathbb{Z}_N$, $|R(d)| \\leq R(0) = '
                            '\\|x\\|_2^2$, with equality if and only if $S_d x = \\pm x$. Under FE16 constraints ($N '
                            '\\leq 16{,}384, |x_i| \\leq 10^6$), $|R(d)| \\leq 1.6384 \\times 10^{16} < 2^{63} - 1$, '
                            'guaranteeing exact signed $64$-bit (and Rust i128) evaluation in $\\Theta(N)$ time, '
                            'beating $\\Theta(N \\log N)$ Wiener–Khinchin FFT for single-lag queries.',
  'deep_explanation': 'Autocorrelation magnitude is maximized at zero lag R(0) = ||x||_2^2 <= 1.6384e16, ensuring '
                      'exact O(N) integer single-lag evaluation that beats FFT overhead.',
  'proof_method': 'Cauchy–Schwarz inequality and shift unitarity',
  'proof_steps': ['Apply Cauchy–Schwarz and unitarity of $S_d$ (Theorem 1): $|R(d)| = |\\langle x, S_d x \\rangle| '
                  '\\leq \\|x\\|_2 \\|S_d x\\|_2 = \\|x\\|_2^2 = R(0)$.',
                  'Equality holds if and only if $S_d x = \\lambda x$ for real $\\lambda$ with $|\\lambda| = 1$, i.e., '
                  '$S_d x = \\pm x$.',
                  'Substitute $N \\leq 16{,}384$ and $|x_i| \\leq 10^6$ to bound $|R(d)| \\leq 16{,}384 \\cdot 10^{12} '
                  '= 1.6384 \\times 10^{16} < 2^{54} \\ll 2^{63} - 1$.',
                  'Single-lag direct accumulation executes $N$ integer MACs ($\\Theta(N)$), strictly improving over '
                  'two $\\Theta(N \\log N)$ FFTs when only one lag $d$ is queried.'],
  'key_example': 'At $N = 16{,}384$ and constant $x_i = 10^6$, $S_d x = x$ attains equality $R(d) = R(0) = 1.6384 '
                 '\\times 10^{16} < 2^{54}$, safely inside signed i64 and Rust i128.'},
 {'id': 'XE18-T1',
  'code': 'XE18 · T1',
  'paper': 'XE18',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Norm Multiplicativity and Parseval Energy Duality',
  'label_short': 'Gaussian Norm & Parseval Duality',
  'plain_summary': 'Gaussian integer norm multiplicativity makes per-bin spectral energy equal the product of input '
                   'bin energies and ties total energy E directly to time-domain cyclic convolution energy.',
  'formal_statement_latex': 'For all $u, v \\in \\mathbb{Z}[i]^N$, the norm $\\mathcal{N} : \\mathbb{Z}[i] \\to '
                            '\\mathbb{Z}_{\\geq 0}$ is strictly multiplicative, $\\mathcal{N}(u_k v_k) = '
                            '\\mathcal{N}(u_k) \\mathcal{N}(v_k)$, yielding $E = \\sum_{k=0}^{N-1} (a_k^2 + '
                            'b_k^2)(c_k^2 + d_k^2)$. Moreover, if $x = F_N^{-1} u$ and $h = F_N^{-1} v$ are the '
                            'inverse DFT time-domain signals, then $E = N \\| x *_N h \\|_2^2$.',
  'deep_explanation': 'Gaussian integer norm multiplicativity makes per-bin spectral energy equal the product of input '
                      'bin energies and ties total energy E directly to time-domain cyclic convolution energy.',
  'proof_method': 'Brahmagupta–Fibonacci expansion and unitary Parseval identity',
  'proof_steps': ['Expand $\\mathcal{N}(z_k) = (a_k c_k - b_k d_k)^2 + (a_k d_k + b_k c_k)^2$.',
                  'Cancel the opposite cross terms $-2 a_k b_k c_k d_k$ and $+2 a_k b_k c_k d_k$ to obtain $a_k^2 '
                  'c_k^2 + b_k^2 d_k^2 + a_k^2 d_k^2 + b_k^2 c_k^2 = (a_k^2 + b_k^2)(c_k^2 + d_k^2) = '
                  '\\mathcal{N}(u_k) \\mathcal{N}(v_k)$.',
                  'Sum over $k = 0, \\dots, N - 1$ to obtain $E = \\sum_{k=0}^{N-1} (a_k^2 + b_k^2)(c_k^2 + d_k^2)$.',
                  'By the circular convolution theorem $F_N(x *_N h) = u \\odot v = z$ and unitarity of '
                  "$\\frac{1}{\\sqrt{N}} F_N$, Parseval's identity gives $\\|x *_N h\\|_2^2 = \\frac{1}{N} \\|z\\|_2^2 "
                  '= \\frac{E}{N}$, hence $E = N \\|x *_N h\\|_2^2$.'],
  'key_example': 'For $u_0 = 3 + 4i$ ($\\mathcal{N} = 25$) and $v_0 = 1 - 2i$ ($\\mathcal{N} = 5$), the product $z_0 = '
                 '11 - 2i$ has norm $\\mathcal{N}(z_0) = 11^2 + (-2)^2 = 125 = 25 \\times 5$.'},
 {'id': 'XE18-T2',
  'code': 'XE18 · T2',
  'paper': 'XE18',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 1,
  'title': 'Exact Dynamic Range and Overflow Safety Bounds',
  'label_short': 'f64 Precision Loss vs. i64/i128 Safety',
  'plain_summary': 'Total spectral energy reaches 1.327e18—exceeding IEEE-754 f64 exactness by 147x—so 64-bit or '
                   '128-bit integer arithmetic is mandatory for exact results.',
  'formal_statement_latex': 'Under $1 \\leq N \\leq 4{,}096$ and $|a_k|, |b_k|, |c_k|, |d_k| \\leq M = 3{,}000$: (1) '
                            '$|\\mathrm{re}_k|, |\\mathrm{im}_k| \\leq 2M^2 = 1.8 \\times 10^7 < 2^{25}$; (2) '
                            '$\\mathcal{N}(z_k) \\leq 4M^4 = 3.24 \\times 10^{14}$ and $0 \\leq E \\leq 4NM^4 \\leq '
                            '1.327104 \\times 10^{18}$; (3) IEEE-754 f64 (exact only up to $2^{53} \\approx 9.01 '
                            '\\times 10^{15}$) loses up to $8$ low-order bits on $E$, whereas i64 ($< 2^{63} - 1 '
                            '\\approx 9.22 \\times 10^{18}$) has $6.95\\times$ headroom and i128 scales up to $1.7 '
                            '\\times 10^{38}$.',
  'deep_explanation': 'Total spectral energy reaches 1.327e18—exceeding IEEE-754 f64 exactness by 147x—so 64-bit or '
                      '128-bit integer arithmetic is mandatory for exact results.',
  'proof_method': 'Triangle inequality, sharp multiplicative norm bound, and mantissa width comparison',
  'proof_steps': ['By the triangle inequality, $|\\mathrm{re}_k| \\leq |a_k||c_k| + |b_k||d_k| \\leq 2M^2 = 1.8 '
                  '\\times 10^7$, and identically $|\\mathrm{im}_k| \\leq 2M^2$.',
                  'Because $|\\mathrm{re}_k|$ and $|\\mathrm{im}_k|$ cannot simultaneously reach $2M^2$, use Theorem '
                  '1: $a_k^2 + b_k^2 \\leq 2M^2$ and $c_k^2 + d_k^2 \\leq 2M^2$ yield the sharp bound '
                  '$\\mathcal{N}(z_k) \\leq 4M^4 = 3.24 \\times 10^{14}$.',
                  'Summing over $N \\leq 4{,}096$ yields $E_{\\max} = 4{,}096 \\times 3.24 \\times 10^{14} = '
                  '1{,}327{,}104{,}000{,}000{,}000{,}000$.',
                  'Since $2^{53} \\approx 9.007 \\times 10^{15} < E_{\\max}/147$, f64 has ULP spacing $256$ near '
                  '$E_{\\max}$ and fails exactness, while $E_{\\max} < 2^{63} - 1 < 2^{127} - 1$ certifies exact '
                  'i64/i128 evaluation.'],
  'key_example': 'Equality attains at $a_k = b_k = c_k = d_k = 3{,}000$ across $N = 4{,}096$ bins: $\\mathrm{re}_k = '
                 '0, \\mathrm{im}_k = 1.8 \\times 10^7, \\mathcal{N}(z_k) = 3.24 \\times 10^{14}$, and $E_{\\max} = '
                 '1.327104 \\times 10^{18}$, where f64 loses $8$ low-order bits (ULP $= 256$).'},
 {'id': 'XE18-T3',
  'code': 'XE18 · T3',
  'paper': 'XE18',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Easy',
  'layer': 2,
  'title': "Gauss's 3-Multiplication Identity vs. 4-Multiplication Bilinear Form",
  'label_short': 'Gauss 3-Mult vs. SIMD 4-Mult Trade-off',
  'plain_summary': "Gauss's identity reduces complex multiplication from 4 to 3 products at the cost of 3 extra "
                   'additions, favoring FPGA/big-int hardware while direct 4-mult SIMD wins on CPUs.',
  'formal_statement_latex': 'Defining $p_1 = a_k c_k$, $p_2 = b_k d_k$, and $p_3 = (a_k + b_k)(c_k + d_k)$, the '
                            'complex product satisfies $\\mathrm{re}_k = p_1 - p_2$ and $\\mathrm{im}_k = p_3 - p_1 - '
                            'p_2$, trading one integer multiplication for three additions ($3$ multiplications and $5$ '
                            'additions/subtractions versus $4$ multiplications and $2$ additions/subtractions).',
  'deep_explanation': "Gauss's identity reduces complex multiplication from 4 to 3 products at the cost of 3 extra "
                      'additions, favoring FPGA/big-int hardware while direct 4-mult SIMD wins on CPUs.',
  'proof_method': 'Direct algebraic expansion and instruction/dependency comparison',
  'proof_steps': ['Compute $p_1 - p_2 = a_k c_k - b_k d_k = \\mathrm{re}_k$ directly.',
                  'Expand $p_3 - p_1 - p_2 = (a_k c_k + a_k d_k + b_k c_k + b_k d_k) - a_k c_k - b_k d_k = a_k d_k + '
                  'b_k c_k = \\mathrm{im}_k$.',
                  'Count operations per bin: Gauss uses $3$ mults and $5$ adds/subs ($8$ ops) versus $4$ mults and $2$ '
                  'adds/subs ($6$ ops) for the direct bilinear form.',
                  "Conclude that Gauss's trick wins on FPGA DSP slices and big-integer rings where multiplication "
                  'dominates, whereas the direct $4$-mult form wins on modern SIMD/FMA CPUs with shorter dependency '
                  'chains.'],
  'key_example': 'For $(3 + 4i)(1 - 2i)$: $p_1 = 3$, $p_2 = -8$, $p_3 = 7 \\cdot (-1) = -7$, giving $\\mathrm{re} = 3 '
                 '- (-8) = 11$ and $\\mathrm{im} = -7 - 3 - (-8) = -2$; on CPUs, the direct $4\\times, 2\\pm$ kernel '
                 'cuts ops/bin from $8$ to $6$.'},
 {'id': 'FM01-T1',
  'code': 'FM01 · T1',
  'paper': 'FM01',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 2,
  'title': 'Two-FFT Complex-Packing Squaring Identity',
  'label_short': 'Two-FFT Complex Packing Squaring',
  'plain_summary': 'Packing two real polynomials into a single complex vector and squaring its FFT recovers their '
                   'exact convolution from half the inverse imaginary part in 2 FFTs instead of 3.',
  'formal_statement_latex': 'Zero-pad $a, b$ to length $L = 2^{\\lceil \\log_2(N+M-1) \\rceil}$ and pack $z_n = a_n + '
                            'i b_n$. Letting $Z = \\mathcal{F}_L\\{z\\}$ and $W = \\mathcal{F}_L^{-1}\\{Z \\odot '
                            'Z\\}$, we have $c_k = \\frac{1}{2} \\mathrm{Im}(W_k)$ for $0 \\leq k \\leq N + M - 2$.',
  'deep_explanation': 'Packing two real polynomials into a single complex vector and squaring its FFT recovers their '
                      'exact convolution from half the inverse imaginary part in 2 FFTs instead of 3.',
  'proof_method': 'Cyclic convolution theorem and complex quadratic expansion',
  'proof_steps': ['By the cyclic convolution theorem, $W = \\mathcal{F}_L^{-1}\\{Z \\odot Z\\} = z \\circledast_L z$.',
                  'Expand $W_k = \\sum_{m=0}^{L-1} (a_m + i b_m)(a_{(k-m)\\ \\mathrm{mod}\\ L} + i b_{(k-m)\\ '
                  '\\mathrm{mod}\\ L}) = [(a \\circledast_L a)_k - (b \\circledast_L b)_k] + 2i(a \\circledast_L b)_k$ '
                  'using commutativity $a \\circledast_L b = b \\circledast_L a$.',
                  'Taking half the imaginary part extracts $\\frac{1}{2} \\mathrm{Im}(W_k) = (a \\circledast_L b)_k$.',
                  'Since $a_m = 0$ for $m \\geq N$, $b_j = 0$ for $j \\geq M$, and $L \\geq N + M - 1$, no wrap-around '
                  'pair satisfies $m + j = k + L \\geq N + M - 1$, so $(a \\circledast_L b)_k = c_k$ using $2$ FFTs '
                  'instead of $3$.'],
  'key_example': 'Packing $a = (1, 2, 0, 0)$ and $b = (3, 4, 0, 0)$ into $z = (1 + 3i, 2 + 4i, 0, 0)$ gives $z '
                 '\\circledast_4 z = (-8 + 6i, -20 + 20i, -12 + 16i, 0)$, whose half-imaginary part $(3, 10, 8)$ '
                 'recovers $a * b$ with 33% fewer FFT passes.'},
 {'id': 'FM01-T2',
  'code': 'FM01 · T2',
  'paper': 'FM01',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'IEEE 754 binary64 Exact Integer Recovery',
  'label_short': 'f64 Rounding Error Bound << 1/2',
  'plain_summary': 'A tight Schatzman-Parseval error bound proves IEEE 754 f64 two-FFT squaring stays within 3.27e-4 '
                   'of exact integer coefficients, guaranteeing zero rounding failures.',
  'formal_statement_latex': 'Under FM01 bounds ($N, M \\leq 16{,}384$, $L \\leq 32{,}768$, $|a_i|, |b_j| \\leq '
                            '1{,}000$) in IEEE 754 f64 arithmetic ($u = 2^{-53}$) with direct trigonometric twiddles, '
                            '$\\hat{c}_k = \\mathrm{round}(\\frac{1}{2} \\mathrm{Im}(\\widehat{W}_k))$ satisfies '
                            '$\\hat{c}_k = c_k$ for all $k$.',
  'deep_explanation': 'A tight Schatzman-Parseval error bound proves IEEE 754 f64 two-FFT squaring stays within '
                      '3.27e-4 of exact integer coefficients, guaranteeing zero rounding failures.',
  'proof_method': "Schatzman l_2 FFT error bound, Parseval's theorem, and Cauchy–Schwarz",
  'proof_steps': ['Bound energy $\\|z\\|_2^2 = \\|a\\|_2^2 + \\|b\\|_2^2 \\leq (N + M)V^2 \\leq 3.2768 \\times '
                  '10^{10}$, with Parseval identity $\\|Z\\|_2^2 = L \\|z\\|_2^2$.',
                  "By Schatzman's radix-2 FFT normwise error bound with direct sin_cos twiddles, forward/inverse "
                  'relative $\\ell_2$ errors obey $\\epsilon_f, \\epsilon_b \\leq c_1 u \\log_2 L$ ($c_1 \\leq 4$), '
                  'and pointwise squaring introduces $|\\delta_r| \\leq 4u |\\widehat{Z}_r|^2$.',
                  'Apply Cauchy–Schwarz and $|\\omega_L^{-kr}| = 1$ to obtain $|\\mathrm{Im}(\\widehat{W}_k - W_k)| '
                  '\\leq (2\\epsilon_f + \\epsilon_b + 5u) \\|Z\\|_2^2 / L = (2\\epsilon_f + \\epsilon_b + '
                  '5u)\\|z\\|_2^2$ (absorbing $O(u^2)$).',
                  'Divide by $2$ and substitute $c_1 = 4, \\log_2 L \\leq 15, u = 2^{-53}$ to get '
                  '$|\\frac{1}{2}\\mathrm{Im}(\\widehat{W}_k) - c_k| \\leq 6 u (\\log_2 L)\\|z\\|_2^2 \\approx 3.27 '
                  '\\times 10^{-4} \\ll \\frac{1}{2}$, guaranteeing exact integer rounding.'],
  'key_example': 'At worst case $N = M = 16{,}384, L = 32{,}768, |a_i| = |b_j| = 1{,}000$, $\\|z\\|_2^2 = 3.2768 '
                 '\\times 10^{10}$ gives worst-case rounding error $\\leq 3.27 \\times 10^{-4}$, more than '
                 '$1{,}500\\times$ below the $0.5$ rounding threshold.'},
 {'id': 'FM01-T3',
  'code': 'FM01 · T3',
  'paper': 'FM01',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Carry-Free Signed Kronecker Substitution',
  'label_short': 'Base-2^36 Signed Kronecker Packing',
  'plain_summary': 'Packing signed coefficients into 36-bit (9-hex-digit) limbs with bias 2^35 reduces polynomial '
                   'multiplication to one exact big-integer product with zero inter-limb carries.',
  'formal_statement_latex': 'Let $\\beta = 2^{36}$, $H = 2^{35}$, $\\tilde{A} = \\sum_{i=0}^{N-1} a_i \\beta^i$, '
                            '$\\tilde{B} = \\sum_{j=0}^{M-1} b_j \\beta^j$, and $\\tilde{P} = \\tilde{A}\\tilde{B} + H '
                            '\\sum_{k=0}^{N+M-2} \\beta^k$. Then $d_k = \\lfloor \\tilde{P} / \\beta^k \\rfloor\\ '
                            '\\mathrm{mod}\\ \\beta$ recovers $c_k = d_k - H$ exactly for all $k$.',
  'deep_explanation': 'Packing signed coefficients into 36-bit (9-hex-digit) limbs with bias 2^35 reduces polynomial '
                      'multiplication to one exact big-integer product with zero inter-limb carries.',
  'proof_method': 'Worst-case coefficient bound and unique base-beta expansion',
  'proof_steps': ['Expand $\\tilde{P} = \\tilde{A}\\tilde{B} + H \\sum_{k=0}^{N+M-2} \\beta^k = \\sum_{k=0}^{N+M-2} '
                  '(c_k + H) \\beta^k$.',
                  'Bound $|c_k| \\leq \\min(N, M) V^2 \\leq 16{,}384 \\cdot 10^6 = 1.6384 \\times 10^{10} < 2^{34}$.',
                  'Add bias $H = 2^{35}$ to place every limb strictly inside $(2^{34}, 3 \\cdot 2^{34}) \\subset [0, '
                  '2^{36} - 1] = [0, \\beta - 1]$.',
                  'By uniqueness of base-$\\beta$ representation, zero inter-limb carries occur and limb $d_k$ equals '
                  '$c_k + H$ identically (exactly $9$ hex digits since $\\beta = 16^9$).'],
  'key_example': 'With $|c_k| \\leq 1.6384 \\times 10^{10} < 2^{34}$ and $\\beta = 2^{36} = 16^9$, each biased '
                 "coefficient $c_k + 2^{35}$ occupies exactly $9$ hexadecimal digits in Python's single big-integer "
                 'product with zero carries.'},
 {'id': 'FM02-L1',
  'code': 'FM02 · L1',
  'paper': 'FM02',
  'series': 'FFT',
  'kind': 'lemma',
  'difficulty': 'Medium',
  'layer': 2,
  'title': 'Primality of p and Primitivity of g = 3',
  'label_short': 'Proth Primality & Primitive Root g = 3',
  'plain_summary': "Proth's criterion and prime-divisor exponent checks prove from first principles that 998,244,353 "
                   'is prime with primitive root g = 3.',
  'formal_statement_latex': 'The Proth integer $p = 998{,}244{,}353 = 119 \\cdot 2^{23} + 1$ is prime, and $g = 3$ '
                            'generates the cyclic multiplicative group $\\mathbb{F}_p^\\times$.',
  'deep_explanation': "Proth's criterion and prime-divisor exponent checks prove from first principles that "
                      '998,244,353 is prime with primitive root g = 3.',
  'proof_method': "Proth's primality theorem and prime-factor order verification on p - 1",
  'proof_steps': ['Write $p = m \\cdot 2^{23} + 1$ with odd $m = 119 < 2^{23}$ and verify by modular exponentiation '
                  'that $3^{(p-1)/2} \\equiv 998{,}244{,}352 \\equiv -1\\ (\\mathrm{mod}\\ p)$.',
                  'For any prime divisor $q \\mid p$, $3^{p-1} \\equiv 1$ while $3^{(p-1)/2} \\not\\equiv 1\\ '
                  '(\\mathrm{mod}\\ q)$, forcing $2^{23} \\mid \\mathrm{ord}_q(3) \\mid (q - 1)$, so $q \\geq 2^{23} + '
                  '1 > 2^{15} > \\sqrt{p}$ ($p < 2^{30}$); hence $p$ is prime.',
                  'Factor $p - 1 = 2^{23} \\cdot 7 \\cdot 17$; in the cyclic group $\\mathbb{F}_p^\\times$, $3$ has '
                  'order $p - 1$ if and only if $3^{(p-1)/r} \\not\\equiv 1\\ (\\mathrm{mod}\\ p)$ for each prime $r '
                  '\\in \\{2, 7, 17\\}$.',
                  'Evaluate $3^{(p-1)/2} \\equiv 998{,}244{,}352$, $3^{(p-1)/7} \\equiv 779{,}057{,}549$, and '
                  '$3^{(p-1)/17} \\equiv 337{,}827{,}833\\ (\\mathrm{mod}\\ p)$, all distinct from $1$, proving '
                  '$\\mathrm{ord}_p(3) = p - 1$.'],
  'key_example': 'Direct witnesses modulo $p = 998{,}244{,}353$: $3^{(p-1)/2} \\equiv -1$, $3^{(p-1)/7} \\equiv '
                 '779{,}057{,}549$, and $3^{(p-1)/17} \\equiv 337{,}827{,}833$, simultaneously certifying primality of '
                 '$p$ and primitivity of $g = 3$.'},
 {'id': 'FM02-T1',
  'code': 'FM02 · T1',
  'paper': 'FM02',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Existence, Orthogonality, and Exact Inversion',
  'label_short': 'NTT Root Order & Exact Inversion',
  'plain_summary': 'Every power-of-two N <= 2^23 admits an exact-order primitive root modulo 998,244,353 whose '
                   'geometric orthogonality guarantees exact NTT inversion.',
  'formal_statement_latex': 'For every $N = 2^k$ ($0 \\leq k \\leq 23$), $\\omega_N = g^{(p-1)/N}\\ \\mathrm{mod}\\ p$ '
                            'has exact order $N$, and $\\mathcal{T}_N^{-1}(\\mathcal{T}_N(a)) = a$ identically for all '
                            '$a \\in \\mathbb{F}_p^N$.',
  'deep_explanation': 'Every power-of-two N <= 2^23 admits an exact-order primitive root modulo 998,244,353 whose '
                      'geometric orthogonality guarantees exact NTT inversion.',
  'proof_method': "Cyclic group order, geometric series orthogonality, and Fermat's Little Theorem",
  'proof_steps': ['Since $N \\mid (p - 1)$ and $\\mathrm{ord}_p(g) = p - 1$, $\\mathrm{ord}_p(\\omega_N) = (p - '
                  '1)/\\gcd(p - 1, (p - 1)/N) = N$.',
                  'For $d \\in \\{-(N-1), \\dots, N-1\\}$, consider $S(d) = \\sum_{k=0}^{N-1} \\omega_N^{kd}\\ '
                  '(\\mathrm{mod}\\ p)$: $S(0) \\equiv N$, while for $d \\neq 0$, $\\omega_N^d \\not\\equiv 1$ and $(1 '
                  '- \\omega_N^d) S(d) \\equiv 1 - \\omega_N^{Nd} \\equiv 0\\ (\\mathrm{mod}\\ p)$, forcing $S(d) '
                  '\\equiv 0$ in the integral domain $\\mathbb{F}_p$.',
                  'Substitute forward NTT into inverse NTT: $\\tilde{a}_j \\equiv N^{-1} \\sum_{m=0}^{N-1} a_m '
                  '\\sum_{k=0}^{N-1} \\omega_N^{k(m-j)} \\equiv N^{-1} \\cdot N a_j \\equiv a_j\\ (\\mathrm{mod}\\ '
                  'p)$.',
                  "Because $N < p$ implies $\\gcd(N, p) = 1$, Fermat's Little Theorem guarantees unique $N^{-1} "
                  '\\equiv N^{p-2}\\ (\\mathrm{mod}\\ p)$, so $\\tilde{a} = a$ identically.'],
  'key_example': 'For $N = 4$, $\\omega_4 = 3^{(p-1)/4}\\ \\mathrm{mod}\\ p = 911{,}660{,}635$ has order $4$ '
                 '($\\omega_4^2 \\equiv -1$, $\\sum_{k=0}^3 \\omega_4^k \\equiv 0$), and $4^{-1} \\equiv '
                 '748{,}683{,}265\\ (\\mathrm{mod}\\ p)$ inverts $\\mathcal{T}_4$ with zero rounding error.'},
 {'id': 'FM02-T2',
  'code': 'FM02 · T2',
  'paper': 'FM02',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Radix-4 DIT Butterfly Factorization',
  'label_short': 'Radix-4 Finite-Field Butterfly Factoring',
  'plain_summary': 'Using the finite-field quarter-turn root j_NTT = 911,660,635 (with j_NTT^2 = -1 mod p), radix-4 '
                   'DIT butterflies halve memory passes to ceil((log_2 N)/2).',
  'formal_statement_latex': 'Let $N = 4q$ and $j_{\\mathrm{NTT}} = \\omega_N^q \\equiv g^{(p-1)/4} \\equiv '
                            '911{,}660{,}635\\ (\\mathrm{mod}\\ p)$. Defining four length-$q$ sub-transforms $E_r = '
                            '\\mathcal{T}_q(a_{4m+r})$ ($0 \\leq r < 4$) gives, for $0 \\leq k < q$ and $s \\in \\{0, '
                            '1, 2, 3\\}$, $A_{k+sq} \\equiv \\sum_{r=0}^3 j_{\\mathrm{NTT}}^{sr} (\\omega_N^{rk} '
                            'E_r[k])\\ (\\mathrm{mod}\\ p)$, with $j_{\\mathrm{NTT}}^2 \\equiv -1\\ (\\mathrm{mod}\\ '
                            'p)$, halving memory passes from $\\log_2 N$ to $\\lceil \\frac{1}{2} \\log_2 N \\rceil$.',
  'deep_explanation': 'Using the finite-field quarter-turn root j_NTT = 911,660,635 (with j_NTT^2 = -1 mod p), radix-4 '
                      'DIT butterflies halve memory passes to ceil((log_2 N)/2).',
  'proof_method': 'Modulo-4 index decomposition and quarter-turn butterfly algebra',
  'proof_steps': ['Substitute $j = 4m + r$ ($0 \\leq m < q, 0 \\leq r < 4$) into the forward NTT and use $\\omega_N^4 '
                  '= \\omega_q$ and $\\omega_N^{4mq} = \\omega_N^{mN} \\equiv 1\\ (\\mathrm{mod}\\ p)$.',
                  'Factor out $(\\omega_N^q)^{sr} \\omega_N^{rk}$ to obtain $A_{k+sq} \\equiv \\sum_{r=0}^3 '
                  'j_{\\mathrm{NTT}}^{sr} (\\omega_N^{rk} \\sum_{m=0}^{q-1} a_{4m+r} \\omega_q^{mk}) = \\sum_{r=0}^3 '
                  'j_{\\mathrm{NTT}}^{sr} (\\omega_N^{rk} E_r[k])\\ (\\mathrm{mod}\\ p)$.',
                  'Verify $j_{\\mathrm{NTT}}^2 \\equiv g^{(p-1)/2} \\equiv -1\\ (\\mathrm{mod}\\ p)$, serving as the '
                  'finite-field imaginary unit.',
                  'Set $x_r = \\omega_N^{rk} E_r[k]$, $s_0 = x_0 + x_2$, $d_0 = x_0 - x_2$, $s_1 = x_1 + x_3$, and '
                  '$d_1 = j_{\\mathrm{NTT}}(x_1 - x_3)$ to compute $A_k = s_0 + s_1$, $A_{k+q} = d_0 + d_1$, $A_{k+2q} '
                  '= s_0 - s_1$, $A_{k+3q} = d_0 - d_1$; for INV, $j_{\\mathrm{NTT}}^{-1} \\equiv p - '
                  'j_{\\mathrm{NTT}} = 86{,}583{,}718$.'],
  'key_example': 'Using quarter-turn root $j_{\\mathrm{NTT}} = 911{,}660{,}635$ (and $p - j_{\\mathrm{NTT}} = '
                 '86{,}583{,}718$ for INV), $N = 32{,}768 = 2^{15}$ executes $1$ radix-2 stage plus $7$ radix-4 '
                 'stages—$8$ memory passes instead of $15$.'},
 {'id': 'FM06-T1',
  'code': 'FM06 · T1',
  'paper': 'FM06',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Circular Cross-Correlation and Time-Reversal Identity',
  'label_short': 'Spectral Cross-Correlation & Time Reversal',
  'plain_summary': 'Circular cross-correlation equals the inverse DFT of conjugate-spectrum products and is identical '
                   'to cyclic convolution with the modularly time-reversed signal.',
  'formal_statement_latex': 'For real sequences $x, y \\in \\mathbb{R}^N$ with DFTs $X = \\mathcal{F}_N\\{x\\}$ and $Y '
                            '= \\mathcal{F}_N\\{y\\}$, the circular cross-correlation $C = x \\star y$ satisfies '
                            '$\\mathcal{F}_N\\{C\\}_r = \\overline{X_r} Y_r = \\mathcal{F}_N\\{\\tilde{x}\\}_r Y_r$ '
                            '($0 \\leq r < N$), and therefore $C = \\mathcal{F}_N^{-1}\\{\\overline{X} \\odot Y\\} = '
                            '\\tilde{x} \\circledast_N y$.',
  'deep_explanation': 'Circular cross-correlation equals the inverse DFT of conjugate-spectrum products and is '
                      'identical to cyclic convolution with the modularly time-reversed signal.',
  'proof_method': 'DFT double-sum substitution and modular time-reversal re-indexing',
  'proof_steps': ['Take the length-$N$ DFT of $C[d]$: $\\mathcal{F}_N\\{C\\}_r = \\sum_{n=0}^{N-1} x_n \\omega_N^{-nr} '
                  '\\sum_{d=0}^{N-1} y_{(n+d)\\ \\mathrm{mod}\\ N} \\omega_N^{(n+d)r}$.',
                  'Substitute $s = (n + d)\\ \\mathrm{mod}\\ N$ and use $\\omega_N^N = 1$ so the inner sum collapses '
                  'to $Y_r$.',
                  'Because $x_n \\in \\mathbb{R}$ and $\\omega_N^{-nr} = \\overline{\\omega_N^{nr}}$, the outer sum '
                  'equals $\\overline{X_r}$; equivalently, re-indexing $m = (-n)\\ \\mathrm{mod}\\ N$ yields '
                  '$\\sum_{m=0}^{N-1} \\tilde{x}_m \\omega_N^{mr} = \\mathcal{F}_N\\{\\tilde{x}\\}_r$.',
                  'Apply the inverse DFT and cyclic convolution theorem to conclude $C = '
                  '\\mathcal{F}_N^{-1}\\{\\overline{X} \\odot Y\\} = \\tilde{x} \\circledast_N y$.'],
  'key_example': 'For $N = 4$, $x = (1, 2, 0, 0)$, and shifted $y = (0, 0, 1, 2)$ ($d^* = 2$): $\\tilde{x} = (1, 0, 0, '
                 '2)$ and $\\tilde{x} \\circledast_4 y = (0, 2, 5, 2)$, peaking at $d^* = 2$ with $C[2] = 5$.'},
 {'id': 'FM06-T2',
  'code': 'FM06 · T2',
  'paper': 'FM06',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Two-FFT Squaring and Argmax Delay Invariance',
  'label_short': 'Zero-Padding-Free 2-FFT & Argmax Invariance',
  'plain_summary': 'Packing x_tilde + i y into a length-N two-FFT squaring pipeline eliminates zero-padding while '
                   'guaranteeing exact f64 argmax invariance and exact peak rounding.',
  'formal_statement_latex': 'Pack $z_m = \\tilde{x}_m + i y_m$ ($0 \\leq m < N$), let $Z = \\mathcal{F}_N\\{z\\}$, and '
                            'set $W_d^{\\mathrm{raw}} = \\sum_{r=0}^{N-1} Z_r^2 \\omega_N^{-dr}$. Then: (i) '
                            '$\\mathrm{Im}(W_d^{\\mathrm{raw}}) = 2N\\,C[d]$ for all $d$; and (ii) under FM06 '
                            'constraints ($N \\leq 16{,}384, |x_n|, |y_n| \\leq 1{,}000$) in IEEE 754 f64 with exact '
                            'sin_cos twiddles, $\\widehat{C}[d] = \\mathrm{Im}(\\widehat{W}_d^{\\mathrm{raw}})/(2N)$ '
                            'obeys $|\\widehat{C}[d] - C[d]| < 10^{-3} \\ll 1/2$, preserving both $\\arg\\max_d '
                            '\\mathrm{Im}(\\widehat{W}_d^{\\mathrm{raw}}) = d^*$ and '
                            '$\\mathrm{round}(\\widehat{C}[d^*]) = C[d^*]$.',
  'deep_explanation': 'Packing x_tilde + i y into a length-N two-FFT squaring pipeline eliminates zero-padding while '
                      'guaranteeing exact f64 argmax invariance and exact peak rounding.',
  'proof_method': 'Cyclic squaring decomposition, Schatzman bound, and integer gap separation',
  'proof_steps': ['By Theorem 1 and cyclic convolution, $N^{-1} W_d^{\\mathrm{raw}} = (z \\circledast_N z)_d = '
                  '[(\\tilde{x} \\circledast_N \\tilde{x})_d - (y \\circledast_N y)_d] + 2i(\\tilde{x} \\circledast_N '
                  'y)_d$, so $\\mathrm{Im}(W_d^{\\mathrm{raw}}) = 2N\\,C[d]$ with zero padding.',
                  'Bound $\\|z\\|_2^2 = \\|x\\|_2^2 + \\|y\\|_2^2 \\leq 2NV^2 \\leq 3.2768 \\times 10^{10}$ and '
                  '$\\log_2 N \\leq 14$.',
                  "By Schatzman's radix-2 FFT normwise error bound ($u = 2^{-53}$, direct twiddles), $|\\widehat{C}[d] "
                  '- C[d]| \\leq 6u(\\log_2 N)\\|z\\|_2^2 \\approx 3.05 \\times 10^{-4} < \\frac{1}{2}$ uniformly over '
                  'all $d$.',
                  'Since $C[d] \\in \\mathbb{Z}$ and $d^*$ is unique, every $d \\neq d^*$ satisfies $C[d^*] - C[d] '
                  '\\geq 1$, so $\\widehat{C}[d^*] - \\widehat{C}[d] > 1 - 10^{-3} > 0$; multiplying by $2N > 0$ '
                  'preserves strict order, proving exact $\\arg\\max$ and peak rounding.'],
  'key_example': 'At $N = 16{,}384$ and $|x_n|, |y_n| \\leq 1{,}000$, uniform error is $\\leq 3.05 \\times 10^{-4}$, '
                 'so any unique integer peak ($C[d^*] - C[d] \\geq 1$) maintains separation $> 0.999 > 0$ directly on '
                 'raw unnormalized imaginary parts.'},
 {'id': 'FM06-C1',
  'code': 'FM06 · C1',
  'paper': 'FM06',
  'series': 'FFT',
  'kind': 'corollary',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Big-Integer Circular Folding in Base 2^36',
  'label_short': 'Carry-Free Base-2^36 Circular Fold',
  'plain_summary': 'Folding one biased base-2^36 big-integer product at beta^(N-1) packs all N exact circular '
                   'correlations carry-free into order-preserving 9-hex-digit limbs.',
  'formal_statement_latex': 'Let $\\beta = 2^{36}$, $P = \\sum_{i=0}^{N-1} x_{N-1-i} \\beta^i$, $Q = \\sum_{j=0}^{N-1} '
                            "y_j \\beta^j$, and $R' = PQ + 2^{34} \\sum_{r=0}^{2N-2} \\beta^r$. With $\\mathrm{hi} = "
                            "\\lfloor R' / \\beta^{N-1} \\rfloor$ and $\\mathrm{lo} = R'\\ \\mathrm{mod}\\ "
                            '\\beta^{N-1}$, the folded integer $F = \\mathrm{hi} + \\beta\\,\\mathrm{lo} + 2^{34} = '
                            '\\sum_{d=0}^{N-1} (C[d] + 2^{35}) \\beta^d$ encodes $C[d] + 2^{35} \\in (2^{34}, 3 \\cdot '
                            '2^{34}) \\subset [0, \\beta)$ carry-free at limb $d$.',
  'deep_explanation': 'Folding one biased base-2^36 big-integer product at beta^(N-1) packs all N exact circular '
                      'correlations carry-free into order-preserving 9-hex-digit limbs.',
  'proof_method': 'Linear-to-circular limb folding and carry-free bias verification',
  'proof_steps': ['Write $PQ = \\sum_{r=0}^{2N-2} \\rho_r \\beta^r$; setting $m = N - 1 - i$ shows $\\rho_{N-1} = '
                  'C[0]$ and $\\rho_{N-1+d} + \\rho_{d-1} = C[d]$ for $1 \\leq d < N$.',
                  "Since $|\\rho_r| \\leq NV^2 \\leq 1.6384 \\times 10^{10} < 2^{34}$, every limb of $R'$ lies in $(0, "
                  '2^{35}) \\subset [0, \\beta)$, making the split at $\\beta^{N-1}$ carry-free.',
                  'Shifting $\\mathrm{lo}$ left by one limb aligns $\\rho_{d-1} + 2^{34}$ with $\\rho_{N-1+d} + '
                  '2^{34}$ at $\\beta^d$ ($d \\geq 1$), while adding $2^{34}$ balances limb $d = 0$.',
                  'Thus limb $d$ of $F$ equals $C[d] + 2^{35} \\in (2^{34}, 3 \\cdot 2^{34}) \\subset [0, \\beta)$ '
                  'carry-free, so fixed-width $9$-hex-digit limb strings preserve numerical order identically for '
                  'argmax extraction.'],
  'key_example': "With $|\\rho_r| \\leq 1.6384 \\times 10^{10} < 2^{34}$, folding $R'$ at $\\beta^{N-1}$ yields $N$ "
                 'fixed-width $9$-hex-digit limbs $C[d] + 2^{35} \\in (2^{34}, 3\\cdot 2^{34})$ whose lexicographic '
                 'maximum directly identifies $d^*$.'},
 {'id': 'FM08-T1',
  'code': 'FM08 · T1',
  'paper': 'FM08',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 2,
  'title': 'Character Orthogonality and Involution',
  'label_short': 'Sylvester–Hadamard Involution',
  'plain_summary': 'The Sylvester–Hadamard matrix encodes Boolean parity characters, is symmetric, and squares to 2^k '
                   'times the identity matrix.',
  'formal_statement_latex': 'For every $k \\geq 1$, the Sylvester–Hadamard matrix satisfies $(H_k)_{u,x} = \\chi_u(x) '
                            '= (-1)^{\\langle u, x \\rangle}$, is symmetric ($H_k^{\\top} = H_k$), and obeys the '
                            'involution identity $H_k^2 = 2^k I_{2^k}$.',
  'deep_explanation': 'The Sylvester–Hadamard matrix encodes Boolean parity characters, is symmetric, and squares to '
                      '2^k times the identity matrix.',
  'proof_method': 'Induction on k & Bit-Flip Sign Pairing',
  'proof_steps': ['Verify $(H_k)_{u,x} = (-1)^{\\langle u, x \\rangle}$ by induction on $k$; for $k=1$, $(H_1)_{u_0, '
                  'x_0} = (-1)^{u_0 x_0}$ holds by inspection.',
                  "Assuming the claim for $k-1$, write $u = 2^{k-1} u_{k-1} + u'$ and $x = 2^{k-1} x_{k-1} + x'$ ($u', "
                  "x' \\in \\mathbb{Z}_2^{k-1}$) in $H_k = H_1 \\otimes H_{k-1}$ to get $(H_k)_{u,x} = (-1)^{u_{k-1} "
                  "x_{k-1} + \\langle u', x' \\rangle} = \\chi_u(x)$; symmetry follows from $\\langle u, x \\rangle = "
                  '\\langle x, u \\rangle$.',
                  'Expand the $(u, v)$ entry of $H_k^2$: $(H_k^2)_{u,v} = \\sum_{x \\in \\mathbb{Z}_2^k} \\chi_u(x) '
                  '\\chi_v(x) = \\sum_{x \\in \\mathbb{Z}_2^k} (-1)^{\\langle u \\oplus v, x \\rangle}$.',
                  'If $u = v$, all $2^k$ terms equal $1$ (sum $2^k$). If $u \\neq v$, choose a bit $r$ where $(u '
                  '\\oplus v)_r = 1$; toggling bit $r$ pairs each $x$ with $x \\oplus e_r$ of opposite sign '
                  '$(-1)^{\\langle u \\oplus v, x \\oplus e_r \\rangle} = -(-1)^{\\langle u \\oplus v, x \\rangle}$, '
                  'cancelling the sum to $0$ and proving $H_k^2 = 2^k I_{2^k}$.'],
  'key_example': 'For $k=2$, $H_2 = H_1 \\otimes H_1$ has rows $(1,1,1,1)$, $(1,-1,1,-1)$, $(1,1,-1,-1)$, and '
                 '$(1,-1,-1,1)$, satisfying $H_2^2 = 4 I_4$ (e.g., rows $1$ and $2$ cancel as $1 - 1 + 1 - 1 = 0$).'},
 {'id': 'FM08-T2',
  'code': 'FM08 · T2',
  'paper': 'FM08',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'XOR Convolution Diagonalization',
  'label_short': 'XOR Convolution Diagonalization',
  'plain_summary': 'The Walsh–Hadamard transform converts bitwise XOR convolution into pointwise multiplication in the '
                   'Boolean spectral domain.',
  'formal_statement_latex': 'For any $a, b \\in \\mathbb{Z}^N$ with $c = a *_{\\oplus} b$, the Walsh–Hadamard '
                            'transform diagonalizes XOR convolution: $H_k c = (H_k a) \\odot (H_k b)$ and $c = 2^{-k} '
                            'H_k((H_k a) \\odot (H_k b))$.',
  'deep_explanation': 'The Walsh–Hadamard transform converts bitwise XOR convolution into pointwise multiplication in '
                      'the Boolean spectral domain.',
  'proof_method': 'Character Homomorphism & Involution',
  'proof_steps': ['Because $\\langle u, i \\oplus j \\rangle \\equiv \\langle u, i \\rangle + \\langle u, j \\rangle\\ '
                  '(\\mathrm{mod}\\ 2)$, every Boolean character is a group homomorphism: $\\chi_u(i \\oplus j) = '
                  '\\chi_u(i) \\chi_u(j)$.',
                  'Apply $H_k$ to $c_m = \\sum_{i \\oplus j = m} a_i b_j$ at frequency $u \\in \\mathbb{Z}_2^k$: $(H_k '
                  'c)_u = \\sum_{m \\in \\mathbb{Z}_2^k} \\chi_u(m) \\sum_{i \\oplus j = m} a_i b_j = \\sum_{i,j} a_i '
                  'b_j \\chi_u(i \\oplus j)$.',
                  'Factor the double sum via the homomorphism property into $(\\sum_i a_i \\chi_u(i))(\\sum_j b_j '
                  '\\chi_u(j)) = (H_k a)_u (H_k b)_u$.',
                  'Multiply on the left by $2^{-k} H_k$ and invoke Theorem 1 ($H_k^2 = 2^k I_{2^k}$) to recover $c = '
                  '2^{-k} H_k((H_k a) \\odot (H_k b))$.'],
  'key_example': 'For $k=1$ ($N=2$), $a=(2,3)$ and $b=(4,5)$ transform to $H_1 a = (5,-1)$ and $H_1 b = (9,-1)$; '
                 'pointwise product $(45,1)$ transforms back via $2^{-1} H_1 (45,1) = (23, 22)$, matching $c_0 = 2 '
                 '\\cdot 4 + 3 \\cdot 5 = 23$ and $c_1 = 2 \\cdot 5 + 3 \\cdot 4 = 22$.'},
 {'id': 'FM08-T3',
  'code': 'FM08 · T3',
  'paper': 'FM08',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Radix-4 Factorization, Stage-Wise Exact Divisibility, and i64 Safety',
  'label_short': 'Radix-4 Exact Scaling & i64 Safety',
  'plain_summary': 'Kronecker radix-4 factorization runs in O(N log N) additions while per-stage right-shifts stay '
                   'exact with zero remainder and strictly prevent 64-bit signed integer overflow.',
  'formal_statement_latex': 'The matrix $H_k$ factors into $k$ sparse stages $H_k = \\prod_{s=0}^{k-1} (I_{2^{k-1-s}} '
                            '\\otimes H_1 \\otimes I_{2^s})$ (or $\\lceil k/2 \\rceil$ radix-4 stages via $H_2 = H_1 '
                            '\\otimes H_1$), running in $O(N \\log N)$ add/subs. For $d = (H_k a) \\odot (H_k b) = H_k '
                            'c$ ($c \\in \\mathbb{Z}^N$), inverse stage-wise scaling by $1/2$ (radix-2) and $1/4$ '
                            '(radix-4) is exact at every stage and bounds all intermediates by $4 N^2 V^2 \\approx '
                            '4.29 \\times 10^{15} < 2^{63} - 1$.',
  'deep_explanation': 'Kronecker radix-4 factorization runs in O(N log N) additions while per-stage right-shifts stay '
                      'exact with zero remainder and strictly prevent 64-bit signed integer overflow.',
  'proof_method': 'Kronecker Mixed-Product & Stage Invariant',
  'proof_steps': ['Apply the Kronecker mixed-product property $(A \\otimes B)(C \\otimes D) = (AC) \\otimes (BD)$ to '
                  'factor $H_k = H_1^{\\otimes k} = \\prod_{s=0}^{k-1} (I_{2^{k-1-s}} \\otimes H_1 \\otimes I_{2^s})$.',
                  'Group pairs of stages via $H_2 = H_1 \\otimes H_1$ into the 4-point radix-4 butterfly $(a_0, a_1, '
                  'a_2, a_3) \\mapsto (p_0+p_1, m_0+m_1, p_0-p_1, m_0-m_1)$ where $p_0=a_0+a_1, m_0=a_0-a_1, '
                  'p_1=a_2+a_3, m_1=a_2-a_3$, using $N \\log_2 N$ add/subs across $\\lceil k/2 \\rceil$ passes.',
                  'After inverting the lowest $t$ bit dimensions ($t$ increases by $1$ on radix-2 and $2$ on radix-4), '
                  'the state satisfies $v^{(t)} = (I_{2^{k-t}} \\otimes 2^{-t} H_t)(H_{k-t} \\otimes H_t) c = (H_{k-t} '
                  '\\otimes I_{2^t}) c \\in \\mathbb{Z}^N$, proving every radix-2 output is even and every radix-4 '
                  'output is divisible by $4$ (zero remainder under bit-shifts).',
                  'Since $|(H_k a)_u| \\leq NV$ yields $|d_u| \\leq N^2 V^2 \\leq 1.074 \\times 10^{15}$, the '
                  'invariant $|v_u^{(t)}| \\leq 2^{k-t} \\|c\\|_{\\infty} \\leq N^2 V^2$ bounds pre-shift radix-4 sums '
                  'by $4 N^2 V^2 \\approx 4.29 \\times 10^{15} \\ll 2^{63} - 1$, preventing the $N^3 V^2 \\approx 3.52 '
                  '\\times 10^{19}$ unscaled i64 overflow.'],
  'key_example': 'At $N = 32{,}768$ and $V = 1000$, unscaled inverse FWHT can reach $N^3 V^2 \\approx 3.52 \\times '
                 '10^{19} > 2^{63}-1 \\approx 9.22 \\times 10^{18}$ (overflowing i64), whereas stage-wise radix-4 '
                 'scaling keeps all intermediates within $4 N^2 V^2 \\approx 4.29 \\times 10^{15}$.'},
 {'id': 'FM14-T1',
  'code': 'FM14 · T1',
  'paper': 'FM14',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Non-Negative Wildcard Mismatch Characterization',
  'label_short': 'Weighted Quadratic Mismatch Zero',
  'plain_summary': 'Non-negativity of every weighted squared mismatch term ensures the sum equals zero if and only if '
                   'the pattern matches the text at alignment i.',
  'formal_statement_latex': 'At any alignment $i \\in \\{0, \\ldots, n-m\\}$, $S_{\\mathrm{sym}}(i) = 0$ if and only '
                            'if $P$ matches $T[i..i+m-1]$ under two-sided wildcards. Moreover, when wildcards occur '
                            'exclusively in $P$ ($t_{i+j} \\geq 1$ as in FM14), $S(i) = 0$ if and only if $P$ matches '
                            '$T[i..i+m-1]$.',
  'deep_explanation': 'Non-negativity of every weighted squared mismatch term ensures the sum equals zero if and only '
                      'if the pattern matches the text at alignment i.',
  'proof_method': 'Sum of Non-Negative Terms',
  'proof_steps': ['Observe that $p_j \\geq 0$, $t_{i+j} \\geq 0$, and $(t_{i+j} - p_j)^2 \\geq 0$ for all $0 \\leq j < '
                  'm$, so every summand in $S_{\\mathrm{sym}}(i)$ is non-negative.',
                  'Consequently, $S_{\\mathrm{sym}}(i) = 0$ iff every individual summand $p_j t_{i+j} (t_{i+j} - '
                  'p_j)^2 = 0$.',
                  'Each summand vanishes iff $p_j = 0$ ($P_j = ?$), or $t_{i+j} = 0$ ($T_{i+j} = ?$), or $t_{i+j} = '
                  'p_j$ ($T_{i+j} = P_j$).',
                  'When $T \\in \\Sigma^n$, $t_{i+j} \\in \\{1, \\ldots, 26\\}$ is strictly positive, so $p_j (t_{i+j} '
                  '- p_j)^2 \\geq 0$ vanishes for all $j$ iff $p_j = 0$ or $t_{i+j} = p_j$, proving $S(i) = 0$ is '
                  'necessary and sufficient.'],
  'key_example': 'With $\\phi(\\mathrm{a})=1, \\phi(\\mathrm{b})=2, \\phi(\\mathrm{c})=3, \\phi(?)=0$, $P = '
                 '\\mathrm{a?b}$ ($p=(1,0,2)$) against $T = \\mathrm{acb}$ ($t=(1,3,2)$) gives $S(0) = 1(0)^2 + 0(3)^2 '
                 '+ 2(0)^2 = 0$, whereas against $T = \\mathrm{aca}$ ($t=(1,3,1)$) it gives $S(0) = 2(1-2)^2 = 2 > '
                 '0$.'},
 {'id': 'FM14-T2',
  'code': 'FM14 · T2',
  'paper': 'FM14',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Convolution Decomposition and Single-Modulus Exactness',
  'label_short': 'Two-NTT Decomposition & Prime Bound',
  'plain_summary': 'Expanding the one-sided quadratic score reduces wildcard matching to two O(n log n) convolutions '
                   'bounded strictly below 998,244,353 for exact single-prime NTT.',
  'formal_statement_latex': 'Reversing the pattern via $u_r^{(a)} = p_{m-1-r}^a$ ($0 \\leq r < m$) reduces '
                            '$S_{\\mathrm{sym}}(i)$ to three linear convolutions in $O(n \\log n)$ time: '
                            '$S_{\\mathrm{sym}}(i) = (t^3 * u^{(1)})_{i+m-1} - 2(t^2 * u^{(2)})_{i+m-1} + (t * '
                            'u^{(3)})_{i+m-1}$, while $S(i) = K - 2(t * u^{(2)})_{i+m-1} + (t^2 * u^{(1)})_{i+m-1}$ '
                            'with $K = \\sum_{j=0}^{m-1} p_j^3$ requires only two convolutions. Under FM14 bounds ($m '
                            '\\leq 32{,}768$, $|\\Sigma| = 26$), $0 \\leq S(i) \\leq 532{,}480{,}000 < p = '
                            '998{,}244{,}353$, guaranteeing single-modulus exact NTT evaluation.',
  'deep_explanation': 'Expanding the one-sided quadratic score reduces wildcard matching to two O(n log n) '
                      'convolutions bounded strictly below 998,244,353 for exact single-prime NTT.',
  'proof_method': 'Algebraic Expansion & Extremal Bounding',
  'proof_steps': ['Expand $(t_{i+j} - p_j)^2 = t_{i+j}^2 - 2 t_{i+j} p_j + p_j^2$ inside $S_{\\mathrm{sym}}(i)$ and '
                  '$S(i)$.',
                  'Substitute $r = m - 1 - j$ to convert each cross-correlation $\\sum_{j=0}^{m-1} t_{i+j}^b p_j^a$ '
                  'into the linear convolution $(t^b * u^{(a)})_{i+m-1}$, computed in $O(n \\log n)$ via length $L = '
                  '2^{\\lceil \\log_2(n+m-1) \\rceil} = \\Theta(n)$ FFTs/NTTs (3 for $S_{\\mathrm{sym}}$, 2 plus '
                  '$O(m)$ scalar $K$ for $S$).',
                  'Maximize $f(p, t) = p(t - p)^2$ over $p \\in \\{0, \\ldots, 26\\}$ and $t \\in \\{1, \\ldots, '
                  '26\\}$: for fixed $p$, $(t-p)^2$ peaks at $t \\in \\{1, 26\\}$, yielding $\\max_p \\max(p(p-1)^2, '
                  'p(26-p)^2) = 26 \\cdot 25^2 = 16{,}250$ at $p = 26, t = 1$.',
                  'Sum over $m \\leq 32{,}768$ terms to obtain $0 \\leq S(i) \\leq 32{,}768 \\cdot 16{,}250 = '
                  '532{,}480{,}000 < p = 998{,}244{,}353$, so modulo-$p$ reduction can never alias a nonzero mismatch '
                  'to $0$.'],
  'key_example': "The extremal mismatch per position is $p=26$ ('z') against $t=1$ ('a'), contributing $26 \\cdot 25^2 "
                 '= 16{,}250$; summed over $m = 32{,}768$ gives $532{,}480{,}000 < 998{,}244{,}353$, whereas '
                 '$S_{\\mathrm{sym}}(i)$ reaches $2.22 \\times 10^9 > p$.'},
 {'id': 'FM14-T3',
  'code': 'FM14 · T3',
  'paper': 'FM14',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Equivalence of Dual-Mode Bit-Parallel Mask Elimination',
  'label_short': 'Dual-Mode Bit-Parallel Filtering',
  'plain_summary': 'Dual-mode bit-parallel intersection and complement clearing produce the exact wildcard match set '
                   'while dynamically choosing the sparser shift direction.',
  'formal_statement_latex': 'For each $c \\in \\Sigma_P = \\{P_j : P_j \\neq ?\\}$, let $M_T(c) = \\{k : T_k = c\\}$, '
                            '$M_P(c) = \\{j : P_j = c\\}$, and $\\widetilde{M}_P(c) = \\{m - 1 - j : P_j = c\\}$. '
                            'Initializing $B = \\{0, \\ldots, n-m\\}$ and updating $B$ for each $c \\in \\Sigma_P$ by '
                            'either (a) $B \\leftarrow B \\cap \\bigcap_{j \\in M_P(c)} (M_T(c) - j)$ or (b) $B '
                            '\\leftarrow B \\setminus \\bigcup_{k \\notin M_T(c)} (\\widetilde{M}_P(c) + k - (m-1))$ '
                            'produces the exact match set $\\{i : S(i) = 0\\}$.',
  'deep_explanation': 'Dual-mode bit-parallel intersection and complement clearing produce the exact wildcard match '
                      'set while dynamically choosing the sparser shift direction.',
  'proof_method': 'Complement Shift-Mask Equivalence',
  'proof_steps': ['An alignment $i \\in \\{0, \\ldots, n-m\\}$ fails at symbol $c$ iff there exists $j \\in M_P(c)$ '
                  'with $T_{i+j} \\neq c$, i.e., $i \\notin M_T(c) - j$.',
                  'Intersecting over all $j \\in M_P(c)$ retains precisely the alignments satisfying $T_{i+j} = c$ for '
                  'every $j \\in M_P(c)$, proving update (a).',
                  'Equivalently, setting $k = i + j \\notin M_T(c)$ gives $i = k - j = (m - 1 - j) + k - (m - 1) \\in '
                  '\\widetilde{M}_P(c) + k - (m - 1)$; subtracting the union over $k \\notin M_T(c)$ eliminates the '
                  'exact same failing indices, proving update (b).',
                  'Choosing (b) when $n - |M_T(c)| < |M_P(c)|$ and (a) otherwise minimizes bit-vector shifts per '
                  'character, while ordering $\\Sigma_P$ by increasing $|M_T(c)|$ collapses $|B|$ immediately.'],
  'key_example': 'When a character $c$ appears in nearly all text positions ($n - |M_T(c)| < |M_P(c)|$), '
                 'sparse-mismatch clearing (b) executes far fewer bitset shifts than shift-AND intersection (a) while '
                 'yielding the identical exact match bitset $B$.'},
 {'id': 'XM18-T1',
  'code': 'XM18 · T1',
  'paper': 'XM18',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Quotient Ring Isomorphism via Chinese Remainder Theorem',
  'label_short': 'CRT Quotient-Ring Isomorphism',
  'plain_summary': 'Complete linear splitting of x^N - 1 over F_p makes the length-N NTT a ring isomorphism that '
                   'performs circular convolution with zero padding.',
  'formal_statement_latex': 'Because $N = 2^k \\mid (p - 1) = 119 \\cdot 2^{23}$, the evaluation map $\\Phi: '
                            '\\mathbb{F}_p[x]/(x^N - 1) \\to \\mathbb{F}_p^N$ is a ring isomorphism. Consequently, for '
                            'all $a, b \\in \\mathbb{F}_p^N$, $a \\circledast_N b = \\Phi^{-1}(\\Phi(a) \\odot '
                            '\\Phi(b))$ computes exact circular convolution directly at length $N$ without '
                            'zero-padding.',
  'deep_explanation': 'Complete linear splitting of x^N - 1 over F_p makes the length-N NTT a ring isomorphism that '
                      'performs circular convolution with zero padding.',
  'proof_method': 'Linear Splitting & Chinese Remainder Theorem',
  'proof_steps': ['Since $g = 3$ generates $\\mathbb{F}_p^{\\times}$ of order $p - 1 = 2^{23} \\cdot 7 \\cdot 17$, '
                  '$\\omega_N = g^{(p-1)/N}$ has exact order $N$, yielding $N$ pairwise distinct roots $1, \\omega_N, '
                  '\\ldots, \\omega_N^{N-1}$ of $x^N - 1$.',
                  'Factor $x^N - 1 = \\prod_{r=0}^{N-1} (x - \\omega_N^r)$ into pairwise coprime linear polynomials in '
                  'the PID $\\mathbb{F}_p[x]$.',
                  'Invoke the Chinese Remainder Theorem to obtain the canonical ring isomorphism '
                  '$\\mathbb{F}_p[x]/(x^N - 1) \\cong \\prod_{r=0}^{N-1} \\mathbb{F}_p[x]/(x - \\omega_N^r) \\cong '
                  '\\mathbb{F}_p^N$, where evaluating at $x = \\omega_N^r$ recovers $\\Phi(f)_r = \\sum_{j=0}^{N-1} '
                  'f_j \\omega_N^{jr} = \\mathrm{NTT}_N(f)_r$.',
                  'Since $\\Phi$ preserves multiplication, $\\Phi(A \\cdot B\\ \\mathrm{mod}\\ (x^N - 1)) = \\Phi(A) '
                  '\\odot \\Phi(B)$; applying $\\Phi^{-1} = \\mathrm{INTT}_N$ yields $a \\circledast_N b$ at length '
                  '$N$, halving memory and butterfly work relative to $2N$-padded linear convolution.'],
  'key_example': 'For $N = 4$ modulo $p = 998{,}244{,}353$, $x^4 - 1$ splits into $(x - 1)(x - \\iota)(x + 1)(x + '
                 '\\iota)$ with $\\iota = 911{,}660{,}635$, allowing length-$4$ NTT cyclic multiplication without '
                 'zero-padding to length $8$.'},
 {'id': 'XM18-T2',
  'code': 'XM18 · T2',
  'paper': 'XM18',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Permutation Invariance and Bit-Reversal-Free DIF/DIT Pairing',
  'label_short': 'Bit-Reversal-Free DIF/DIT Pairing',
  'plain_summary': 'Hadamard multiplication commutes with permutations, so pairing forward DIF with reversed-stage '
                   'inverse DIT cancels digit-reversal automatically.',
  'formal_statement_latex': 'Let $P \\in \\{0, 1\\}^{N \\times N}$ be the digit-reversal permutation matrix induced by '
                            'Gentleman–Sande radix-4 DIF stages ($F_{\\mathrm{DIF}}(a) = P \\Phi(a)$), and let '
                            '$F_{\\mathrm{DIT}}(v) = \\Phi^{-1}(P^{\\top} v)$ denote the exact reversed-stage '
                            'Cooley–Tukey radix-4 DIT scaled by $N^{-1}$. Then $F_{\\mathrm{DIT}}(F_{\\mathrm{DIF}}(a) '
                            '\\odot F_{\\mathrm{DIF}}(b)) = a \\circledast_N b$ for all $a, b \\in \\mathbb{F}_p^N$, '
                            'requiring zero explicit bit-reversal permutations.',
  'deep_explanation': 'Hadamard multiplication commutes with permutations, so pairing forward DIF with reversed-stage '
                      'inverse DIT cancels digit-reversal automatically.',
  'proof_method': 'Permutation Equivariance & Orthogonality',
  'proof_steps': ['For any permutation matrix $P$ (bijection $\\pi$ on $\\{0, \\ldots, N-1\\}$) and vectors $u, v \\in '
                  '\\mathbb{F}_p^N$, $((Pu) \\odot (Pv))_r = u_{\\pi(r)} v_{\\pi(r)} = (u \\odot v)_{\\pi(r)} = (P(u '
                  '\\odot v))_r$, so $(Pu) \\odot (Pv) = P(u \\odot v)$.',
                  'Substitute $u = \\Phi(a)$ and $v = \\Phi(b)$ to get $F_{\\mathrm{DIF}}(a) \\odot '
                  'F_{\\mathrm{DIF}}(b) = P(\\Phi(a) \\odot \\Phi(b))$.',
                  'Apply $F_{\\mathrm{DIT}}$ and use orthogonality $P^{\\top} P = I_N$: '
                  '$F_{\\mathrm{DIT}}(F_{\\mathrm{DIF}}(a) \\odot F_{\\mathrm{DIF}}(b)) = \\Phi^{-1}(P^{\\top} P '
                  '(\\Phi(a) \\odot \\Phi(b))) = \\Phi^{-1}(\\Phi(a) \\odot \\Phi(b)) = a \\circledast_N b$ by Theorem '
                  '1.',
                  'Because each DIF stage $S_{\\ell}$ is inverted in reverse order by the matching DIT stage '
                  '$S_{\\ell}^{-1}$ (scaled by $4^{-1}$ or $2^{-1}$, multiplying to $N^{-1}$), $F_{\\mathrm{DIT}} '
                  '\\circ F_{\\mathrm{DIF}} = I_N$ with zero index swaps.'],
  'key_example': 'Running radix-4 DIF stages from block size $N$ down to $2$ (producing $P \\Phi(a)$) followed by '
                 'pointwise multiplication and reversed DIT stages from $2$ up to $N$ cancels $P^{\\top} P = I_N$ '
                 'without any bit-reversal pass.'},
 {'id': 'XM18-C1',
  'code': 'XM18 · C1',
  'paper': 'XM18',
  'series': 'FFT',
  'kind': 'corollary',
  'difficulty': 'Medium',
  'layer': 3,
  'title': 'Exact Radix-4 DIF/DIT Butterfly Inversion and General-N Reduction',
  'label_short': 'Radix-4 Butterfly Inversion & Folding',
  'plain_summary': 'The 4x4 radix-4 DIF and DIT butterflies invert each other up to a factor of 4, while arbitrary '
                   'lengths N reduce to linear NTT plus wrap-around folding.',
  'formal_statement_latex': 'Let $B_{\\mathrm{DIF}}$ have rows $(1,1,1,1), (1,-1,1,-1), (1,\\iota,-1,-\\iota), '
                            '(1,-\\iota,-1,\\iota)$ and $B_{\\mathrm{DIT}}$ have rows $(1,1,1,1), '
                            '(1,-1,\\iota^{-1},-\\iota^{-1}), (1,1,-1,-1), (1,-1,-\\iota^{-1},\\iota^{-1})$. Then '
                            '$B_{\\mathrm{DIT}} B_{\\mathrm{DIF}} \\equiv 4 I_4\\ (\\mathrm{mod}\\ p)$, and pairing '
                            'DIF twiddles $\\mathrm{diag}(1, w_2^j, w_1^j, w_3^j)$ with DIT twiddles '
                            '$\\mathrm{diag}(1, w_2^{-j}, w_1^{-j}, w_3^{-j})$ gives exact per-stage inversion. For '
                            'general $N \\nmid (p - 1)$, computing a zero-padded linear NTT $\\tilde{c}$ of length $M '
                            '= 2^{\\lceil \\log_2(2N-1) \\rceil}$ and folding $c_k \\equiv \\tilde{c}_k + '
                            '\\tilde{c}_{k+N}\\ (\\mathrm{mod}\\ p)$ recovers exact circular convolution in $O(N \\log '
                            'N)$ time.',
  'deep_explanation': 'The 4x4 radix-4 DIF and DIT butterflies invert each other up to a factor of 4, while arbitrary '
                      'lengths N reduce to linear NTT plus wrap-around folding.',
  'proof_method': 'Direct 4x4 Matrix Verification & Modular Folding',
  'proof_steps': ['Using $\\iota \\iota^{-1} \\equiv 1$ and $\\iota^2 \\equiv -1\\ (\\mathrm{mod}\\ p)$, direct '
                  'multiplication shows every diagonal entry of $B_{\\mathrm{DIT}} B_{\\mathrm{DIF}}$ equals $4$.',
                  'Check off-diagonal dot products vanish identically (e.g., row $1$ times col $2$ gives $1 - 1 + '
                  '\\iota - \\iota = 0$; row $2$ times col $4$ gives $1 + 1 - 1 - 1 = 0$), establishing '
                  '$B_{\\mathrm{DIT}} B_{\\mathrm{DIF}} \\equiv 4 I_4\\ (\\mathrm{mod}\\ p)$.',
                  'Adjacent inverse and forward twiddle diagonals cancel to $I_4$, and scaling once by $N^{-1} \\equiv '
                  'N^{p-2}\\ (\\mathrm{mod}\\ p)$ removes all radix-4 factors of $4$ (and any trailing radix-2 factor '
                  '$2$).',
                  'For general $N \\nmid (p - 1)$, the congruence $x^{k+N} \\equiv x^k\\ (\\mathrm{mod}\\ x^N - 1)$ '
                  'immediately gives $c_k \\equiv \\tilde{c}_k + \\tilde{c}_{k+N}\\ (\\mathrm{mod}\\ p)$ from the '
                  'length-$M$ linear NTT product $\\tilde{c}$ in $O(N \\log N)$ time.'],
  'key_example': 'With $\\iota = 911{,}660{,}635$ and $\\iota^{-1} = 86{,}583{,}718$, multiplying row $2$ of '
                 '$B_{\\mathrm{DIT}}$ by col $2$ of $B_{\\mathrm{DIF}}$ yields $1 + 1 + \\iota^{-1}\\iota + '
                 '(-\\iota^{-1})(-\\iota) \\equiv 4\\ (\\mathrm{mod}\\ p)$, while row $2$ times col $4$ gives $1 + 1 - '
                 '1 - 1 = 0$.'},
 {'id': 'FH04-T1',
  'code': 'FH04 · T1',
  'paper': 'FH04',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 3,
  'title': 'Existence and Uniqueness of Units',
  'label_short': 'Power Series Unit Criterion',
  'plain_summary': 'A polynomial is invertible modulo x^N over F_p if and only if its constant term is nonzero, and '
                   'its degree-<N reciprocal is unique.',
  'formal_statement_latex': 'A polynomial $A(x) = \\sum_{i=0}^{N-1} a_i x^i \\in \\mathbb{F}_p[x]$ has a '
                            'multiplicative inverse modulo $x^N$ if and only if $a_0 \\neq 0\\ (\\mathrm{mod}\\ p)$, '
                            'and the inverse $B(x)$ of degree $< N$ is unique.',
  'deep_explanation': 'A polynomial is invertible modulo x^N over F_p if and only if its constant term is nonzero, and '
                      'its degree-<N reciprocal is unique.',
  'proof_method': 'Strong Induction & Quotient-Ring Uniqueness',
  'proof_steps': ['Extracting $[x^0](AB) \\equiv 1$ gives $a_0 b_0 \\equiv 1\\ (\\mathrm{mod}\\ p)$, which holds iff '
                  '$a_0 \\in \\mathbb{F}_p^{\\times}$ and uniquely fixes $b_0 = a_0^{-1}\\ \\mathrm{mod}\\ p$.',
                  'For $1 \\leq i < N$, extracting $[x^i](AB) \\equiv 0$ yields the triangular relation $a_0 b_i + '
                  '\\sum_{j=1}^i a_j b_{i-j} \\equiv 0\\ (\\mathrm{mod}\\ p)$.',
                  'By strong induction on $i$, every coefficient is uniquely determined as $b_i \\equiv -a_0^{-1} '
                  '\\sum_{j=1}^i a_j b_{i-j}\\ (\\mathrm{mod}\\ p)$.',
                  "Equivalently, in the commutative ring $\\mathbb{F}_p[x]/(x^N)$, any two inverses $B, B'$ satisfy $B "
                  "\\equiv B(AB') = (BA)B' \\equiv B'\\ (\\mathrm{mod}\\ x^N)$, forcing $B = B'$ since $\\deg B, \\deg "
                  "B' < N$."],
  'key_example': 'For $A(x) = 1 - x$ modulo $x^4$, $a_0 = 1 \\neq 0$ uniquely yields $B(x) = 1 + x + x^2 + x^3$; by '
                 'contrast, $A(x) = x$ has $a_0 = 0$ and admits no inverse modulo $x^N$.'},
 {'id': 'FH04-T2',
  'code': 'FH04 · T2',
  'paper': 'FH04',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Hensel Lifting and Alias-Free Length-2k NTT',
  'label_short': 'Alias-Free Middle-Product Doubling',
  'plain_summary': 'Sieveking–Kung middle-product Newton lifting doubles precision from x^k to x^(2k) using length-2k '
                   'cyclic NTTs whose upper half is provably alias-free.',
  'formal_statement_latex': 'Let $A(x) B_k(x) \\equiv 1\\ (\\mathrm{mod}\\ x^k)$ with $\\deg B_k < k$. Then: (1) '
                            "$B'_{2k} \\equiv B_k(2 - A B_k)\\ (\\mathrm{mod}\\ x^{2k})$ satisfies $A B'_{2k} \\equiv "
                            '1\\ (\\mathrm{mod}\\ x^{2k})$; (2) $B_{2k} = B_k - x^k (B_k E_k\\ \\mathrm{mod}\\ x^k)$ '
                            "equals $B'_{2k}$; and (3) computing $A_{2k} B_k$ by length-$2k$ cyclic NTT leaves indices "
                            '$k, \\ldots, 2k-1$ free of wrap-around aliasing.',
  'deep_explanation': 'Sieveking–Kung middle-product Newton lifting doubles precision from x^k to x^(2k) using '
                      'length-2k cyclic NTTs whose upper half is provably alias-free.',
  'proof_method': 'x-adic Squaring & Wrap-Around Analysis',
  'proof_steps': ['Write $1 - A B_k = x^k U(x)$ in $\\mathbb{F}_p[[x]]$ and square: $1 - A B_k(2 - A B_k) = (1 - A '
                  "B_k)^2 = x^{2k} U(x)^2 \\equiv 0\\ (\\mathrm{mod}\\ x^{2k})$, establishing $A B'_{2k} \\equiv 1\\ "
                  '(\\mathrm{mod}\\ x^{2k})$.',
                  'Substitute $A_{2k} B_k \\equiv 1 + x^k E_k\\ (\\mathrm{mod}\\ x^{2k})$ into $B_k(2 - A_{2k} B_k) '
                  '\\equiv B_k(1 - x^k E_k) \\equiv B_k - x^k (B_k E_k\\ \\mathrm{mod}\\ x^k)\\ (\\mathrm{mod}\\ '
                  'x^{2k})$, matching $B_{2k}$ since $\\deg B_k < k$.',
                  'Since $\\deg A_{2k} \\leq 2k - 1$ and $\\deg B_k \\leq k - 1$, $C = A_{2k} B_k$ has $\\deg C \\leq '
                  '3k - 2$; modulo $x^{2k} - 1$, terms $c_d x^d$ with $2k \\leq d \\leq 3k - 2$ alias solely to '
                  'indices $d - 2k \\in [0, k - 2]$.',
                  'Hence every index $r \\in [k, 2k - 1]$ is uncorrupted, recovering $[x^{r-k}] E_k = [x^r](A_{2k} '
                  'B_k\\ \\mathrm{mod}\\ (x^{2k} - 1))$ exactly, while $\\deg(B_k E_k) \\leq 2k - 2 < 2k$ incurs zero '
                  'wrap-around in the second length-$2k$ NTT.'],
  'key_example': 'For $A(x) = 1 - 2x$, lifting $B_1 = 1$ gives $A_2 B_1 = 1 - 2x \\Rightarrow E_1 = -2 \\Rightarrow '
                 'B_2 = 1 + 2x$; next ($k=2$), $A_4 B_2 = 1 - 4x^2$ gives $E_2 = -4$ and $B_4 = 1 + 2x + 4x^2 + 8x^3$ '
                 'with length-$4$ cyclic NTT aliasing only index $0$.'},
 {'id': 'FH04-T3',
  'code': 'FH04 · T3',
  'paper': 'FH04',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Geometric-Series Complexity',
  'label_short': 'O(N log N) Geometric Complexity',
  'plain_summary': 'Doubling precision geometrically means total work across all Newton iterations stays bounded by a '
                   'constant multiple of the final length-2N NTT.',
  'formal_statement_latex': 'Computing $A(x)^{-1}\\ \\mathrm{mod}\\ x^N$ via Theorem 2 takes $O(N \\log N)$ operations '
                            'in $\\mathbb{F}_p$ and $O(N)$ memory.',
  'deep_explanation': 'Doubling precision geometrically means total work across all Newton iterations stays bounded by '
                      'a constant multiple of the final length-2N NTT.',
  'proof_method': 'Geometric Series Summation',
  'proof_steps': ['Let $M = 2^{\\lceil \\log_2 N \\rceil} < 2N$ and iterate doubling steps $k = 2^j$ for $j = 0, '
                  '\\ldots, \\log_2 M - 1$.',
                  'Each step invokes five radix-2 NTTs of length $2^{j+1}$ (reusing $\\widehat{B}_k$), costing $c(j + '
                  '1) 2^{j+1}$ field operations for a constant $c > 0$.',
                  'Bound the sum via a geometric progression: $T(N) \\leq c \\sum_{j=0}^{\\log_2 M - 1} (j + 1) '
                  '2^{j+1} \\leq c \\log_2(2M) \\sum_{j=0}^{\\log_2 M - 1} 2^{j+1} < 4 c M \\log_2(2M)$.',
                  'Because $M < 2N$, $T(N) = O(N \\log N)$, and reusing three length-$M$ buffers maintains $O(N)$ '
                  'auxiliary space.'],
  'key_example': 'At $N = 16{,}384$, direct triangular substitution exceeds $1.3 \\times 10^8$ multiplications, '
                 'whereas geometric-series doubling with DIF/DIT-NTT finishes in $19.53\\ \\mathrm{ms}$ in Rust '
                 '($8.84\\times$ faster than Python 3).'},
 {'id': 'FH09-T1',
  'code': 'FH09 · T1',
  'paper': 'FH09',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 3,
  'title': 'Indicator Decomposition and Convolution Reduction',
  'label_short': 'Indicator Cross-Correlation Sum',
  'plain_summary': 'Scoring all N circular DNA rotations reduces to summing four binary base-indicator convolutions, '
                   'with zero array doubling when N is a power of two.',
  'formal_statement_latex': 'For every rotation $d \\in \\{0, \\ldots, N-1\\}$, $\\mathrm{Matches}(d) = \\sum_{\\sigma '
                            '\\in \\Sigma} (I_{\\sigma}(S) \\star I_{\\sigma}(T))[d] = \\sum_{\\sigma \\in \\Sigma} '
                            '(a^{(\\sigma)} * b^{(\\sigma)})[N - 1 + d]$, where $(a^{(\\sigma)} * b^{(\\sigma)})[k] = '
                            '\\sum_{r+j=k} a_r^{(\\sigma)} b_j^{(\\sigma)}$. If $N$ is a power of two, the length-$N$ '
                            'cyclic convolution $(a^{(\\sigma)} \\circledast_N I_{\\sigma}(T))[(N - 1 + d)\\ '
                            '\\mathrm{mod}\\ N]$ equals $(I_{\\sigma}(S) \\star I_{\\sigma}(T))[d]$ directly without '
                            'extending $T$.',
  'deep_explanation': 'Scoring all N circular DNA rotations reduces to summing four binary base-indicator '
                      'convolutions, with zero array doubling when N is a power of two.',
  'proof_method': 'Additive Indicator Partition & Reversal Substitution',
  'proof_steps': ['Because each position holds a unique base in $\\Sigma$, partition equality additively: '
                  '$\\mathbf{1}[S_i = T_{(i+d)\\ \\mathrm{mod}\\ N}] = \\sum_{\\sigma \\in \\Sigma} I_{\\sigma}(S)_i '
                  'I_{\\sigma}(T)_{(i+d)\\ \\mathrm{mod}\\ N}$.',
                  'Sum over $i \\in [0, N)$ and interchange the finite sums over $i$ and $\\sigma$ to get '
                  '$\\mathrm{Matches}(d) = \\sum_{\\sigma \\in \\Sigma} (I_{\\sigma}(S) \\star I_{\\sigma}(T))[d]$.',
                  'Substitute $r = N - 1 - i$ into the linear convolution: $(a^{(\\sigma)} * b^{(\\sigma)})[N - 1 + d] '
                  '= \\sum_{r=0}^{N-1} a_r^{(\\sigma)} b_{N-1+d-r}^{(\\sigma)} = \\sum_{i=0}^{N-1} \\mathbf{1}[S_i = '
                  '\\sigma] b_{i+d}^{(\\sigma)}$.',
                  'Since $0 \\leq i + d \\leq 2N - 2$ implies $b_{i+d}^{(\\sigma)} = I_{\\sigma}(T)_{(i+d)\\ '
                  '\\mathrm{mod}\\ N}$, each summand matches; when $N = 2^m$, length-$N$ cyclic convolution pairs '
                  '$a_r^{(\\sigma)}$ with $I_{\\sigma}(T)_{(N-1+d-r)\\ \\mathrm{mod}\\ N} = I_{\\sigma}(T)_{(i+d)\\ '
                  '\\mathrm{mod}\\ N}$, eliminating periodic extension.'],
  'key_example': 'For $S = \\mathrm{ACGT}$ and $T = \\mathrm{GTAC}$ ($N = 4$), reversing $S$ gives $a^{(\\mathrm{A})} '
                 '= (0,0,0,1)$ and $I_{\\mathrm{A}}(T) = (0,0,1,0)$; at $d = 2$ (cyclic index $(3 + 2)\\ '
                 '\\mathrm{mod}\\ 4 = 1$), all four base indicators contribute $1$, yielding $\\mathrm{Matches}(2) = '
                 '4$.'},
 {'id': 'FH09-L1',
  'code': 'FH09 · L1',
  'paper': 'FH09',
  'series': 'FFT',
  'kind': 'lemma',
  'difficulty': 'Hard',
  'layer': 3,
  'title': 'Complex-Pair Packing and Rounding Exactness',
  'label_short': 'Complex-Pair 5-FFT Packing',
  'plain_summary': 'Packing pairs of nucleotide indicators into complex vectors halves FFT work to five transforms '
                   'while maintaining exact nearest-integer recovery in double precision.',
  'formal_statement_latex': 'Set $P_1 = a^{(\\mathrm{A})} + i a^{(\\mathrm{C})}$, $Q_1 = b^{(\\mathrm{A})} - i '
                            'b^{(\\mathrm{C})}$, $P_2 = a^{(\\mathrm{G})} + i a^{(\\mathrm{T})}$, and $Q_2 = '
                            'b^{(\\mathrm{G})} - i b^{(\\mathrm{T})}$. Then for every index $k$, $\\mathrm{Re}((P_1 * '
                            'Q_1)[k] + (P_2 * Q_2)[k]) = \\sum_{\\sigma \\in \\Sigma} (a^{(\\sigma)} * '
                            'b^{(\\sigma)})[k]$. Under IEEE-754 double precision (53-bit significand), rounding the '
                            'FFT evaluation yields exact integers for all $N \\leq 32{,}768$.',
  'deep_explanation': 'Packing pairs of nucleotide indicators into complex vectors halves FFT work to five transforms '
                      'while maintaining exact nearest-integer recovery in double precision.',
  'proof_method': 'Complex Conjugation Cancellation & IEEE-754 Error Bound',
  'proof_steps': ['Expand the complex product $P_1 * Q_1 = (a^{(\\mathrm{A})} * b^{(\\mathrm{A})} + a^{(\\mathrm{C})} '
                  '* b^{(\\mathrm{C})}) + i (a^{(\\mathrm{C})} * b^{(\\mathrm{A})} - a^{(\\mathrm{A})} * '
                  'b^{(\\mathrm{C})})$.',
                  'Taking $\\mathrm{Re}(\\cdot)$ cancels all cross-symbol imaginary terms, and summing with pair 2 '
                  'recovers $\\sum_{\\sigma \\in \\Sigma} (a^{(\\sigma)} * b^{(\\sigma)})[k]$.',
                  'By DFT linearity, one shared inverse FFT of $\\widehat{P}_1 \\odot \\widehat{Q}_1 + \\widehat{P}_2 '
                  '\\odot \\widehat{Q}_2$ evaluates all four convolutions using only 4 forward FFTs and 1 IFFT.',
                  'Because $\\|P_m\\|_2 \\leq \\sqrt{N}$ and $\\|Q_m\\|_2 \\leq \\sqrt{2N}$ with $M \\leq 65{,}536$, '
                  'standard radix-2 error bounds give $|\\hat{c}_k - c_k| = O(\\epsilon_{\\mathrm{mach}} N \\log M) '
                  '\\approx 10^{-10} \\ll 0.5$ ($\\epsilon_{\\mathrm{mach}} = 2^{-52}$), guaranteeing exact integer '
                  'rounding.'],
  'key_example': 'Packing (A, C) and (G, T) into conjugate complex pairs cuts transform count to 5 FFTs total, with '
                 'floating-point rounding error $\\approx 10^{-10} \\ll 0.5$ at $N = 32{,}768$.'},
 {'id': 'FH09-T2',
  'code': 'FH09 · T2',
  'paper': 'FH09',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Asymptotic Complexity',
  'label_short': 'O(|Sigma| N log N) Alignment Time',
  'plain_summary': 'Indicator construction, complex-packed FFT convolution, and a linear scan solve optimal circular '
                   'DNA alignment in O(|Sigma| N log N) time and O(N) space.',
  'formal_statement_latex': 'Finding $(M^*, d^*)$ over alphabet $\\Sigma$ takes $O(|\\Sigma| N \\log N)$ time and '
                            '$O(N)$ auxiliary space.',
  'deep_explanation': 'Indicator construction, complex-packed FFT convolution, and a linear scan solve optimal '
                      'circular DNA alignment in O(|Sigma| N log N) time and O(N) space.',
  'proof_method': 'Transform-Length & Channel-Count Accounting',
  'proof_steps': ['Set $M = N$ if $N$ is a power of two and $M = 2^{\\lceil \\log_2(2N-1) \\rceil} < 4N$ otherwise.',
                  'Constructing the $|\\Sigma|$ indicator vectors costs $O(|\\Sigma| N)$ time.',
                  'Evaluating $|\\Sigma|$ channel convolutions (or $\\lceil |\\Sigma|/2 \\rceil = 2$ complex pairs via '
                  '4 forward FFTs and 1 shared IFFT) executes radix-2 Cooley–Tukey transforms of length $M$ in '
                  '$O(|\\Sigma| M \\log M) = O(|\\Sigma| N \\log N)$ operations.',
                  'Scanning $d = 0, \\ldots, N - 1$ in ascending order to select the smallest maximizing shift takes '
                  '$O(N)$ time, with $O(M) = O(N)$ workspace.'],
  'key_example': 'At $N = 32{,}768$ ($|\\Sigma| = 4$), direct shift scoring takes $N^2 \\approx 1.07 \\times 10^9$ '
                 "comparisons, whereas Rust's 5-FFT solver aligns both genomes in $20.77\\ \\mathrm{ms}$ "
                 '($5.97\\times$ faster than Python 3).'},
 {'id': 'FH14-L1',
  'code': 'FH14 · L1',
  'paper': 'FH14',
  'series': 'FFT',
  'kind': 'lemma',
  'difficulty': 'Hard',
  'layer': 3,
  'title': 'Disjoint Union Cardinality Characterization',
  'label_short': 'Cardinality Disjointness Criterion',
  'plain_summary': 'Two subsets covering S are disjoint if and only if the sum of their cardinalities equals |S|.',
  'formal_statement_latex': 'For any subsets $A, B, S \\subseteq U$, $(A \\cup B = S \\wedge A \\cap B = \\emptyset) '
                            '\\Leftrightarrow (A \\cup B = S \\wedge |A| + |B| = |S|)$.',
  'deep_explanation': 'Two subsets covering S are disjoint if and only if the sum of their cardinalities equals |S|.',
  'proof_method': 'Inclusion–Exclusion Principle',
  'proof_steps': ['By inclusion–exclusion on finite sets, $|A \\cup B| = |A| + |B| - |A \\cap B|$.',
                  'Given $A \\cup B = S$, rearrange to express the intersection cardinality as $|A \\cap B| = |A| + '
                  '|B| - |S| \\geq 0$.',
                  'Since a finite set is empty iff its cardinality is zero, $A \\cap B = \\emptyset \\Leftrightarrow '
                  '|A \\cap B| = 0 \\Leftrightarrow |A| + |B| = |S|$.'],
  'key_example': 'For $S = \\{0, 1, 2\\}$ ($|S| = 3$), overlapping pair $A = \\{0, 1\\}, B = \\{1, 2\\}$ has $|A| + '
                 '|B| = 4 > 3$, whereas disjoint pair $A = \\{0, 1\\}, B = \\{2\\}$ satisfies $|A| + |B| = 3 = |S|$.'},
 {'id': 'FH14-T1',
  'code': 'FH14 · T1',
  'paper': 'FH14',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Möbius Inversion and Ranked Exactness',
  'label_short': 'Ranked Zeta–Möbius Exactness',
  'plain_summary': 'Stratifying functions by subset rank enforces disjointness algebraically via Zeta transform, '
                   'pointwise rank convolution, and Möbius inversion at k = |S|.',
  'formal_statement_latex': 'The operators $\\mathcal{Z}$ and $\\mathcal{M}$ satisfy $\\mathcal{M}(\\mathcal{Z}\\phi) '
                            '= \\phi$. Defining for each $k \\in \\{0, \\ldots, n\\}$ and $S \\subseteq U$ the '
                            'pointwise rank product $\\widehat{h}_k(S) = \\sum_{i=0}^{k} (\\mathcal{Z}\\tilde{f}_i)(S) '
                            '(\\mathcal{Z}\\tilde{g}_{k-i})(S)\\ (\\mathrm{mod}\\ p)$, evaluating the Möbius inverse '
                            'at rank $k = |S|$ yields $(\\mathcal{M}\\widehat{h}_{|S|})(S) \\equiv (f '
                            '*_{\\mathrm{sub}} g)(S)\\ (\\mathrm{mod}\\ p)$ for all $S \\subseteq U$.',
  'deep_explanation': 'Stratifying functions by subset rank enforces disjointness algebraically via Zeta transform, '
                      'pointwise rank convolution, and Möbius inversion at k = |S|.',
  'proof_method': 'Binomial Inversion & Rank-Stratified Expansion',
  'proof_steps': ['Expand $\\mathcal{M}(\\mathcal{Z}\\phi)(S) = \\sum_{R \\subseteq S} (-1)^{|S \\setminus R|} '
                  '\\sum_{T \\subseteq R} \\phi(T) = \\sum_{T \\subseteq S} \\phi(T) \\sum_{T \\subseteq R \\subseteq '
                  'S} (-1)^{|S \\setminus R|}$.',
                  'Let $d = |S \\setminus T|$ and parameterize $R = T \\cup W$ ($W \\subseteq S \\setminus T$); the '
                  'inner sum equals $\\sum_{j=0}^d \\frac{d!}{j!(d-j)!} (-1)^{d-j} = (1 - 1)^d = \\mathbf{1}[T = S]$, '
                  'proving $\\mathcal{M} = \\mathcal{Z}^{-1}$ with Möbius function $\\mu(T, S) = (-1)^{|S \\setminus '
                  'T|}$.',
                  'Expand $\\widehat{h}_k(S) = \\sum_{i=0}^k (\\sum_{A \\subseteq S} \\tilde{f}_i(A))(\\sum_{B '
                  '\\subseteq S} \\tilde{g}_{k-i}(B)) = \\sum_{R \\subseteq S} \\sum_{A \\cup B = R,\\, |A|+|B|=k} '
                  'f(A) g(B)$, using $A, B \\subseteq S \\Leftrightarrow A \\cup B \\subseteq S$ and rank indicators '
                  'forcing $|A| = i, |B| = k - i$.',
                  'Thus $\\widehat{h}_k = \\mathcal{Z} c_k$ for $c_k(R) = \\sum_{A \\cup B = R,\\, |A|+|B|=k} f(A) '
                  'g(B)$; applying $\\mathcal{M} = \\mathcal{Z}^{-1}$ yields $(\\mathcal{M}\\widehat{h}_k)(S) = '
                  'c_k(S)$, and setting $k = |S|$ via Lemma 1 recovers $c_{|S|}(S) = (f *_{\\mathrm{sub}} g)(S)$.'],
  'key_example': 'With boundary-rank pruning (handling $|S| \\in \\{0, 1, n\\}$ directly), the interior rank loop sums '
                 'at most $n - 2 \\leq 13$ products satisfying $13(p - 1)^2 < 1.3 \\times 10^{19} < 2^{64}$, '
                 'permitting one deferred modulo in unsigned 64-bit arithmetic.'},
 {'id': 'FH14-T2',
  'code': 'FH14 · T2',
  'paper': 'FH14',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Yates Butterfly and O(n^2 2^n) Complexity',
  'label_short': 'Yates SOS Butterfly Complexity',
  'plain_summary': 'The n-pass Yates butterfly evaluates ranked Zeta and Möbius transforms in O(n 2^n) each, lowering '
                   'disjoint subset convolution from O(3^n) to O(n^2 2^n).',
  'formal_statement_latex': 'The $n$-pass Yates butterfly evaluates $\\mathcal{Z}\\phi$ and $\\mathcal{M}\\phi$ in '
                            '$O(n 2^n)$ steps, and ranked subset convolution runs in $O(n^2 2^n)$ time and $O(n 2^n)$ '
                            'space.',
  'deep_explanation': 'The n-pass Yates butterfly evaluates ranked Zeta and Möbius transforms in O(n 2^n) each, '
                      'lowering disjoint subset convolution from O(3^n) to O(n^2 2^n).',
  'proof_method': 'Bit-by-Bit Induction & Operation Count',
  'proof_steps': ['Set $a^{(0)} = \\phi$ and for $b = 0, \\ldots, n - 1$ update $a^{(b+1)}(S) = a^{(b)}(S) + a^{(b)}(S '
                  '\\setminus \\{b\\})$ if $b \\in S$, else $a^{(b)}(S)$.',
                  'By induction on $b$, $a^{(b)}(S)$ sums $\\phi(T)$ over all $T \\subseteq S$ agreeing with $S$ on '
                  '$\\{b, \\ldots, n - 1\\}$, yielding $\\mathcal{Z}\\phi$ at $b = n$; replacing $+$ with $-$ '
                  'multiplies each omitted bit by $-1$, giving $\\mathcal{M}\\phi$.',
                  'Each transform performs $n 2^{n-1}$ additions; across $O(n)$ ranks, $3(n + 1)$ transforms cost '
                  '$O(n^2 2^n)$ additions.',
                  'Pointwise rank products cost $\\sum_{k=0}^n (k + 1) 2^n = \\frac{(n+1)(n+2)}{2} 2^n = O(n^2 2^n)$ '
                  'multiplications (reduced to $\\frac{(n-2)(n-1)}{2} 2^n$ via boundary pruning), with $O(n 2^n)$ '
                  'auxiliary space.'],
  'key_example': 'At $n = 15$ ($2^{15} = 32{,}768$), naive submask enumeration requires $3^{15} \\approx 1.43 \\times '
                 '10^7$ steps, whereas pruned ranked SOS executes $\\frac{13 \\cdot 14}{2} \\cdot 2^{15} \\approx 2.98 '
                 '\\times 10^6$ rank products and completes in $32.26\\ \\mathrm{ms}$ in Rust.'},
 {'id': 'FH17-T1',
  'code': 'FH17 · T1',
  'paper': 'FH17',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 3,
  'title': 'Wrap-Free Exactness of Single-Prime Base-100 NTT',
  'label_short': 'Base-100 Single-Prime Exactness',
  'plain_summary': 'Packing two decimal digits per limb bounds all convolution coefficients below 1.97e8, guaranteeing '
                   'exact single-prime NTT modulo 998,244,353.',
  'formal_statement_latex': 'For all inputs with $D_A, D_B \\leq 40{,}000$ and radix $B = 100$: (1) the transform size '
                            '$M = 2^{\\lceil \\log_2(L_A + L_B - 1) \\rceil}$ satisfies $M \\leq 65{,}536$ and $M '
                            '\\mid (p - 1)$; and (2) every true integer convolution coefficient satisfies $0 \\leq c_k '
                            '< p$, so $\\tilde{c}_k = c_k$ identically over $\\mathbb{Z}$.',
  'deep_explanation': 'Packing two decimal digits per limb bounds all convolution coefficients below 1.97e8, '
                      'guaranteeing exact single-prime NTT modulo 998,244,353.',
  'proof_method': 'Extremal Coefficient & Transform-Size Bounds',
  'proof_steps': ['With $w = 2$, $L_A, L_B \\leq \\lceil 40{,}000 / 2 \\rceil = 20{,}000$, so $L = L_A + L_B - 1 \\leq '
                  '39{,}999$ and $M = 2^{\\lceil \\log_2 L \\rceil} \\leq 2^{16} = 65{,}536$.',
                  'Because $p - 1 = 119 \\cdot 2^{23}$, $M \\mid (p - 1)$, guaranteeing a primitive $M$-th root of '
                  'unity $\\omega_M = 3^{(p-1)/M} \\in \\mathbb{F}_p^{\\times}$ and wrap-free invertibility ($L \\leq '
                  'M$).',
                  'Each coefficient $c_k = \\sum_{i+j=k} a_i b_j$ sums at most $\\min(L_A, L_B) \\leq 20{,}000$ '
                  'non-negative terms each bounded by $(B - 1)^2 = 99^2 = 9{,}801$.',
                  'Thus $0 \\leq c_k \\leq 20{,}000 \\cdot 99^2 = 196{,}020{,}000 < p = 998{,}244{,}353$ (a '
                  '$5.09\\times$ margin), so $\\tilde{c}_k = c_k\\ \\mathrm{mod}\\ p = c_k$ identically over '
                  '$\\mathbb{Z}$.'],
  'key_example': 'For $40{,}000$-digit inputs of all $9$s, base $B = 100$ bounds $c_k \\leq 196{,}020{,}000 < p$ '
                 '($5.09\\times$ margin), whereas base $B = 1000$ allows $c_k \\approx 1.33 \\times 10^{10} > p$, '
                 'overflowing a single 30-bit prime.'},
 {'id': 'FH17-T2',
  'code': 'FH17 · T2',
  'paper': 'FH17',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Carry-Propagation Invariant and Canonical Product',
  'label_short': 'Carry-Propagation Loop Invariant',
  'plain_summary': 'Carry propagation preserves the exact base-B value at every step and terminates in at most four '
                   'extra limbs with the unique canonical product.',
  'formal_statement_latex': 'Assume $\\tilde{c}_k = c_k$ for $0 \\leq k < L$ and $AB > 0$. The carry recurrence '
                            'terminates at a finite index $K$ with $\\kappa_K = 0$ and yields the unique canonical '
                            'base-$B$ expansion $\\sum_{k=0}^{K-1} d_k B^k = A \\cdot B$ with $0 \\leq d_k < B$ and '
                            '$d_{K-1} > 0$ after stripping trailing zero limbs.',
  'deep_explanation': 'Carry propagation preserves the exact base-B value at every step and terminates in at most four '
                      'extra limbs with the unique canonical product.',
  'proof_method': 'Mathematical Induction on Loop Invariant',
  'proof_steps': ['Prove the loop invariant $\\sum_{k=0}^{t-1} d_k B^k + \\kappa_t B^t = \\sum_{k=0}^{t-1} c_k B^k$ '
                  'for all $t \\geq 0$ (with $c_k = 0$ for $k \\geq L$).',
                  'Base case $t = 0$: both sides equal $0$ since $\\kappa_0 = 0$.',
                  'Inductive step: Euclidean division gives $c_t + \\kappa_t = d_t + B \\kappa_{t+1}$; multiplying by '
                  '$B^t$ and adding $\\sum_{k=0}^{t-1} d_k B^k$ yields $\\sum_{k=0}^t d_k B^k + \\kappa_{t+1} B^{t+1} '
                  '= \\sum_{k=0}^t c_k B^k$.',
                  'For $k \\geq L$, $c_k = 0$ gives $\\kappa_{k+1} = \\lfloor \\kappa_k / B \\rfloor$, terminating in '
                  '$\\leq 4$ extra limbs ($\\kappa_k < 2 \\times 10^6 \\ll 2^{64}$); at $t = K \\geq L$ ($\\kappa_K = '
                  '0$), $\\sum_{k=0}^{K-1} d_k B^k = P_A(B) P_B(B) = A \\cdot B$, uniquely fixing exact decimal '
                  'digits.'],
  'key_example': 'For $A = B = 9999$ (base-100 limbs $[99, 99]$), NTT convolution yields $c = [9801, 19602, 9801]$, '
                 'and carry normalization outputs limbs $[01, 00, 98, 99]$ representing $99{,}980{,}001$.'},
 {'id': 'FH17-C1',
  'code': 'FH17 · C1',
  'paper': 'FH17',
  'series': 'FFT',
  'kind': 'corollary',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Asymptotic Word Complexity',
  'label_short': 'O(D log D) Word Complexity',
  'plain_summary': 'Packing into base-100 limbs, running a length-O(D) NTT, and linearly propagating carries achieves '
                   'O(D log D) 64-bit word time and O(D) space.',
  'formal_statement_latex': 'Multiplying two $D$-digit integers via base-100 NTT and carry normalization runs in $O(D '
                            '\\log D)$ 64-bit word operations and $O(D)$ memory.',
  'deep_explanation': 'Packing into base-100 limbs, running a length-O(D) NTT, and linearly propagating carries '
                      'achieves O(D log D) 64-bit word time and O(D) space.',
  'proof_method': 'Phase-by-Phase Complexity Breakdown',
  'proof_steps': ['Base-100 packing and decimal output formatting inspect each digit once in $O(D)$ time.',
                  'With $M = 2^{\\lceil \\log_2 L \\rceil} < 2D$, two forward DIF-NTTs, $M$ modular products, and one '
                  'inverse DIT-INTT take $O(M \\log M) = O(D \\log D)$ 64-bit word operations.',
                  'Carry normalization sweeps $L + O(1) = O(D)$ limbs in linear time.',
                  'Limb arrays and transform buffers occupy $O(M) = O(D)$ memory.'],
  'key_example': 'At $D = 40{,}000$, grade-school multiplication performs $1.6 \\times 10^9$ digit products, whereas '
                 "Rust's base-100 length-$65{,}536$ NTT runs in $19.63\\ \\mathrm{ms}$ ($2.75\\times$ faster than "
                 'Python 3 libmpdec).'},
 {'id': 'FH19-L1',
  'code': 'FH19 · L1',
  'paper': 'FH19',
  'series': 'FFT',
  'kind': 'lemma',
  'difficulty': 'Hard',
  'layer': 3,
  'title': 'Unique Midpoint-Crossing Partition',
  'label_short': 'Unique Midpoint-Crossing Node',
  'plain_summary': 'Every causal index pair (k, i) with k < i crosses the midpoint of exactly one internal node in the '
                   'CDQ binary recursion tree.',
  'formal_statement_latex': 'Let $\\mathcal{T}$ be the binary recursion tree of $\\mathrm{Cdq}(0, N)$. For every '
                            'ordered pair $(k, i)$ with $0 \\leq k < i < N$, there exists a unique internal node '
                            '$[\\ell, r) \\in \\mathcal{T}$ with midpoint $m = \\lfloor (\\ell + r)/2 \\rfloor$ such '
                            'that $\\ell \\leq k < m \\leq i < r$.',
  'deep_explanation': 'Every causal index pair (k, i) with k < i crosses the midpoint of exactly one internal node in '
                      'the CDQ binary recursion tree.',
  'proof_method': 'Deepest Common Ancestor & Interval Nesting',
  'proof_steps': ['Since $0 \\leq k < i < N$, the root $[0, N)$ contains both $k$ and $i$; descend to the deepest node '
                  '$[\\ell, r) \\in \\mathcal{T}$ containing both indices (exists since leaves have length $1$).',
                  'Because $[\\ell, r)$ splits into disjoint children $[\\ell, m)$ and $[m, r)$, minimality implies '
                  '$k$ and $i$ cannot lie in the same child; since $k < i$, we must have $k \\in [\\ell, m)$ and $i '
                  '\\in [m, r)$, proving existence.',
                  "For uniqueness, suppose $[\\ell', r') \\in \\mathcal{T}$ also satisfies $\\ell' \\leq k < m' \\leq "
                  "i < r'$; any two tree intervals are disjoint or nested, and both contain $\\{k, i\\}$, so one "
                  'strictly contains the other unless equal.',
                  "If $[\\ell', r') \\subset [\\ell, r)$ strictly, then $[\\ell', r')$ lies wholly within $[\\ell, m)$ "
                  'or $[m, r)$, contradicting $k < m \\leq i$; hence $[\\ell, r)$ is unique.'],
  'key_example': 'For $N = 8$ and pair $(k, i) = (2, 5)$, the unique midpoint-crossing node is $[0, 8)$ with $m = 4$ '
                 '($0 \\leq 2 < 4 \\leq 5 < 8$); neither child $[0, 4)$ nor $[4, 8)$ contains both indices.'},
 {'id': 'FH19-T1',
  'code': 'FH19 · T1',
  'paper': 'FH19',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Correctness of In-Order CDQ + NTT Accumulation',
  'label_short': 'In-Order CDQ Inductive Exactness',
  'plain_summary': 'In-order left-mid-right traversal finalizes each left subinterval before transferring its exact '
                   'NTT contribution to the right half, evaluating every causal dependency once.',
  'formal_statement_latex': 'Executing $\\mathrm{Cdq}(0, N)$ computes the exact sequence $f_0, \\ldots, f_{N-1}$ '
                            'defined by $f_0 = 1$ and $f_i \\equiv \\sum_{k=0}^{i-1} f_k g_{i-k}\\ (\\mathrm{mod}\\ '
                            'p)$.',
  'deep_explanation': 'In-order left-mid-right traversal finalizes each left subinterval before transferring its exact '
                      'NTT contribution to the right half, evaluating every causal dependency once.',
  'proof_method': 'Structural Induction on Interval Length',
  'proof_steps': ['Induct on $r - \\ell$ with invariant: if upon entering $\\mathrm{Cdq}(\\ell, r)$ each $i \\in '
                  '[\\ell, r)$ stores $f_i^{\\mathrm{ext}} = \\mathbf{1}[i=0] + \\sum_{k=0}^{\\ell-1} f_k g_{i-k}\\ '
                  '(\\mathrm{mod}\\ p)$, then upon exit each holds its exact value $f_i$.',
                  'For $r - \\ell = 1$, $f_{\\ell}^{\\mathrm{ext}} = f_{\\ell}$ holds immediately; for $r - \\ell > '
                  '1$, $[\\ell, m)$ inherits the entry invariant, so Phase 1 finalizes $f[\\ell..m)$ by induction.',
                  'In Phase 2, for every $i \\in [m, r)$, $[x^{i-\\ell}](A(x) B(x)) = \\sum_{u=0}^{m-\\ell-1} '
                  'f_{\\ell+u} g_{i-\\ell-u} = \\sum_{k=\\ell}^{m-1} f_k g_{i-k}$ since $0 < i - k \\leq r - \\ell - '
                  '1$.',
                  'Adding this contribution updates every $i \\in [m, r)$ to $\\sum_{k=0}^{m-1} f_k g_{i-k}$, '
                  'satisfying the entry invariant for Phase 3 to finalize $f[m..r)$; by Lemma 1, every causal pair '
                  '$(k, i)$ is accumulated once after $f_k$ is finalized and before $f_i$ is needed.'],
  'key_example': 'For $N = 4$ and $g = (0, 1, 2, 3)$: $\\mathrm{Cdq}(0, 2)$ finalizes $f_0 = 1, f_1 = 1$; Phase 2 of '
                 '$\\mathrm{Cdq}(0, 4)$ convolves $(1 + x)(x + 2x^2 + 3x^3)$ to add $3$ to $f_2$ and $5$ to $f_3$; '
                 'then $\\mathrm{Cdq}(2, 4)$ finalizes $f_2 = 3$ and adds $f_2 g_1 = 3$ to yield $f_3 = 8$.'},
 {'id': 'FH19-T2',
  'code': 'FH19 · T2',
  'paper': 'FH19',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Master-Theorem O(N log^2 N) Bound',
  'label_short': 'O(N log^2 N) CDQ Master Bound',
  'plain_summary': 'Solving T(N) = 2T(N/2) + Theta(N log N) via extended Case 2 of the Master Theorem yields Theta(N '
                   'log^2 N) time and O(N) space for general causal CDQ+NTT.',
  'formal_statement_latex': '$\\mathrm{Cdq}(0, N)$ runs in $\\Theta(N \\log^2 N)$ field operations and $O(N)$ memory.',
  'deep_explanation': 'Solving T(N) = 2T(N/2) + Theta(N log N) via extended Case 2 of the Master Theorem yields '
                      'Theta(N log^2 N) time and O(N) space for general causal CDQ+NTT.',
  'proof_method': 'Extended Master Theorem (Case 2)',
  'proof_steps': ['Phase 2 on an interval of length $L = r - \\ell$ multiplies polynomials of lengths $\\lfloor L/2 '
                  '\\rfloor$ and $L$.',
                  'This uses a single NTT of length $2^{\\lceil \\log_2(3L/2) \\rceil}$, costing $\\Theta(L \\log L)$ '
                  'field operations.',
                  'The total cost obeys the divide-and-conquer recurrence $T(N) = 2 T(N/2) + \\Theta(N \\log N)$.',
                  'Applying extended Case 2 of the Master Theorem ($a = b = 2$, $f(N) = \\Theta(N^{\\log_2 2} \\log^1 '
                  'N)$) yields $T(N) = \\Theta(N \\log^2 N)$, and reusing scratch NTT buffers per depth keeps memory '
                  '$O(N)$.'],
  'key_example': 'At $N = 16{,}384$, direct causal DP takes $\\approx 1.34 \\times 10^8$ products, whereas general '
                 'nonlinear CDQ+NTT performs $\\Theta(N \\log^2 N)$ work across $14$ recursion levels using $O(N)$ '
                 'memory.'},
 {'id': 'FH19-C1',
  'code': 'FH19 · C1',
  'paper': 'FH19',
  'series': 'FFT',
  'kind': 'corollary',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Linear Generating-Function Collapse to O(N log N)',
  'label_short': 'O(N log N) Series-Inverse Collapse',
  'plain_summary': "Linearity collapses FH19's causal self-convolution into the formal power series inverse (1 - "
                   'G(x))^-1 mod x^N, accelerating runtime from O(N log^2 N) to O(N log N).',
  'formal_statement_latex': 'Let $F(x) = \\sum_{i=0}^{N-1} f_i x^i$ and $G(x) = \\sum_{j=1}^{N-1} g_j x^j$. Then $f_0 '
                            '= 1$, $f_i \\equiv \\sum_{j=1}^i f_{i-j} g_j\\ (\\mathrm{mod}\\ p)$ is equivalent to '
                            '$F(x)(1 - G(x)) \\equiv 1\\ (\\mathrm{mod}\\ x^N)$, computable in $O(N \\log N)$ time via '
                            'Newton–Raphson inversion.',
  'deep_explanation': "Linearity collapses FH19's causal self-convolution into the formal power series inverse (1 - "
                      'G(x))^-1 mod x^N, accelerating runtime from O(N log^2 N) to O(N log N).',
  'proof_method': 'Generating-Function Coefficient Extraction',
  'proof_steps': ['Extract the constant term: $[x^0](F(x)(1 - G(x))) = f_0 \\cdot 1 = 1$ since $g_0 = 0$.',
                  'For $1 \\leq i < N$, $[x^i](F(x)(1 - G(x))) = f_i - \\sum_{j=1}^i f_{i-j} g_j$, which is congruent '
                  'to $0\\ (\\mathrm{mod}\\ p)$ iff the causal recurrence holds.',
                  'Because $1 - G(0) = 1 \\neq 0$, $(1 - G(x))^{-1}\\ \\mathrm{mod}\\ x^N$ exists uniquely in '
                  '$\\mathbb{F}_p[[x]]/(x^N)$.',
                  'Computing $F(x) \\equiv (1 - G(x))^{-1}\\ (\\mathrm{mod}\\ x^N)$ via Newton–Raphson + NTT shaves a '
                  'logarithmic factor to run in $O(N \\log N)$ time.'],
  'key_example': 'For $G(x) = x + 2x^2 + 3x^3$, $(1 - G(x))^{-1}\\ \\mathrm{mod}\\ x^4 = 1 + x + 3x^2 + 8x^3$; '
                 "exploiting this collapse lets Rust's Newton NTT solver peak at $17.53\\ \\mathrm{ms}$ "
                 '($11.50\\times$ faster than Python 3) at $N = 16{,}384$.'},
 {'id': 'XH18-T1',
  'code': 'XH18 · T1',
  'paper': 'XH18',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Reciprocal-Polynomial Quotient Identity',
  'label_short': 'Reciprocal Reversal Quotient Identity',
  'plain_summary': 'Coefficient reversal shifts the unknown remainder into multiples of x^(n-m+1), isolating the '
                   'reversed quotient as a formal power series product modulo x^L.',
  'formal_statement_latex': 'Let $A, B, Q, R \\in \\mathbb{F}_p[x]$ satisfy $A = QB + R$ with $\\deg A \\leq n$, '
                            '$\\deg B = m$ ($b_m \\neq 0$), $\\deg Q \\leq n - m$, and $\\deg R \\leq m - 1$. Then '
                            '$B_m^R(x)$ is invertible in $\\mathbb{F}_p[[x]]/(x^L)$ ($L = n - m + 1$) and '
                            '$Q_{n-m}^R(x) \\equiv A_n^R(x) (B_m^R(x))^{-1}\\ (\\mathrm{mod}\\ x^L)$.',
  'deep_explanation': 'Coefficient reversal shifts the unknown remainder into multiples of x^(n-m+1), isolating the '
                      'reversed quotient as a formal power series product modulo x^L.',
  'proof_method': 'Laurent Reciprocal Substitution & Modular Annihilation',
  'proof_steps': ['Substitute $x \\mapsto x^{-1}$ in $A(x) = Q(x)B(x) + R(x)$ within $\\mathbb{F}_p[x, x^{-1}]$ and '
                  'multiply by $x^n$ to obtain $x^n A(x^{-1}) = (x^{n-m} Q(x^{-1}))(x^m B(x^{-1})) + x^{n-m+1}(x^{m-1} '
                  'R(x^{-1}))$.',
                  'Rewrite via Definition 2 (exact even if leading coefficients of $A, Q, R$ vanish): $A_n^R(x) = '
                  'Q_{n-m}^R(x) B_m^R(x) + x^{n-m+1} R_{m-1}^R(x)$.',
                  'Reduce modulo $x^L = x^{n-m+1}$ to annihilate the unknown remainder identically: $A_n^R(x) \\equiv '
                  'Q_{n-m}^R(x) B_m^R(x)\\ (\\mathrm{mod}\\ x^L)$.',
                  'Since $B_m^R(0) = b_m \\neq 0$, $B_m^R$ has a unique inverse $(B_m^R)^{-1}\\ \\mathrm{mod}\\ x^L$; '
                  'multiplying yields $Q_{n-m}^R(x) \\equiv A_n^R(x)(B_m^R(x))^{-1}\\ (\\mathrm{mod}\\ x^L)$, and '
                  'since $\\deg Q_{n-m}^R \\leq L - 1$, reversing its $L$ coefficients recovers $Q(x)$ exactly.'],
  'key_example': 'Dividing $A(x) = 1 + 2x + 3x^2 + 4x^3$ ($n=3$) by $B(x) = 1 + x^2$ ($m=2, L=2$): $A_3^R = 4 + 3x + '
                 '2x^2 + x^3$, $B_2^R = 1 + x^2$, $(B_2^R)^{-1} \\equiv 1\\ (\\mathrm{mod}\\ x^2)$, yielding $Q_1^R = '
                 '4 + 3x$ and $Q(x) = 3 + 4x$.'},
 {'id': 'XH18-T2',
  'code': 'XH18 · T2',
  'paper': 'XH18',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Truncated Remainder Recovery and Uniqueness',
  'label_short': 'Truncated Modulo-x^m Remainder',
  'plain_summary': 'High-degree terms of A - QB vanish automatically, so exact remainder recovery only requires '
                   'computing Q(x)B(x) truncated modulo x^m.',
  'formal_statement_latex': 'Let $Q(x)$ be obtained from Theorem 1, and define $R(x) = A(x) - Q(x)B(x)$. Then $\\deg R '
                            '< m$ automatically, and all $m$ coefficients of $R(x)$ are recovered exactly by computing '
                            '$Q(x)B(x)\\ \\mathrm{mod}\\ x^m$: $R(x) = (A(x) - (Q(x)B(x)\\ \\mathrm{mod}\\ x^m))\\ '
                            '\\mathrm{mod}\\ x^m$.',
  'deep_explanation': 'High-degree terms of A - QB vanish automatically, so exact remainder recovery only requires '
                      'computing Q(x)B(x) truncated modulo x^m.',
  'proof_method': 'Reciprocal Degree Bound & Euclidean Uniqueness',
  'proof_steps': ['By construction, $Q_{n-m}^R B_m^R \\equiv A_n^R\\ (\\mathrm{mod}\\ x^{n-m+1})$, so $D(x) = A_n^R(x) '
                  '- Q_{n-m}^R(x) B_m^R(x)$ is divisible by $x^{n-m+1}$ with $\\deg D \\leq n$.',
                  'Write $D(x) = x^{n-m+1} S(x)$ with $\\deg S \\leq m - 1$.',
                  'Apply $x^n (\\cdot)(x^{-1})$ to recover $R(x) = A(x) - Q(x)B(x) = x^{m-1} S(x^{-1})$, which '
                  'automatically has degree at most $m - 1 < m$.',
                  'Thus $[x^k] R(x) = 0$ for all $k \\geq m$, proving $R(x) = R(x)\\ \\mathrm{mod}\\ x^m$; uniqueness '
                  "in $\\mathbb{F}_p[x]$ follows since $QB + R = Q'B + R'$ implies $(Q - Q')B = R' - R$, forcing $Q = "
                  "Q'$ by degree and hence $R = R'$."],
  'key_example': 'Continuing $A = 1+2x+3x^2+4x^3$, $B = 1+x^2$, and $Q = 3+4x$ ($m = 2$): only $Q(x)B(x)\\ '
                 '\\mathrm{mod}\\ x^2 = 3 + 4x$ is needed, immediately recovering $R(x) = (1 + 2x) - (3 + 4x) = -2 - '
                 '2x$ without multiplying full degree-$3$ polynomials.'},
 {'id': 'XH18-T3',
  'code': 'XH18 · T3',
  'paper': 'XH18',
  'series': 'FFT',
  'kind': 'theorem',
  'difficulty': 'Hard',
  'layer': 4,
  'title': 'Asymptotic O(N log N) Complexity',
  'label_short': 'O(L log L + M log M) Division Time',
  'plain_summary': 'Combining O(L log L) reciprocal inversion with an O(M log M) truncated remainder product solves '
                   'polynomial Euclidean division in O(N log N) time and O(N) memory.',
  'formal_statement_latex': 'Computing $(Q, R)$ via Theorems 1–2 requires $O(L \\log L + M \\log M) \\subseteq O(N '
                            '\\log N)$ operations in $\\mathbb{F}_p$ and $O(N)$ memory.',
  'deep_explanation': 'Combining O(L log L) reciprocal inversion with an O(M log M) truncated remainder product solves '
                      'polynomial Euclidean division in O(N log N) time and O(N) memory.',
  'proof_method': 'Split Quotient & Remainder Cost Accounting',
  'proof_steps': ['Reversing input coefficient arrays $A$ and $B$ costs $O(N)$ time.',
                  'Newton–Raphson inversion of $B_m^R\\ \\mathrm{mod}\\ x^L$ via NTT takes $O(L \\log L)$ operations, '
                  'and multiplying $A_n^R\\ \\mathrm{mod}\\ x^L$ by $(B_m^R)^{-1}\\ \\mathrm{mod}\\ x^L$ takes $O(L '
                  '\\log L)$ operations.',
                  'Computing $Q(x)B(x)\\ \\mathrm{mod}\\ x^m$ truncates both factors to length $m = M - 1$, executing '
                  'a single length-$2^{\\lceil \\log_2(2m) \\rceil}$ NTT product in $O(M \\log M)$ time.',
                  'Because $L + M = N + 1$, total time is $O(L \\log L + M \\log M) \\subseteq O(N \\log N)$ and '
                  'memory is $O(N)$.'],
  'key_example': 'At $N = 16{,}384$ and $M = 8{,}192$, textbook division needs $\\approx 6.7 \\times 10^7$ products, '
                 'whereas low-degree remainder truncation plus radix-4 NTT cuts verified Rust peak runtime to $10.75\\ '
                 '\\mathrm{ms}$ ($13.65\\times$ faster than Python 3).'}]
