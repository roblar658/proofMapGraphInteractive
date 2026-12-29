"""All 21 formal mathematical results from the 7 Entropy IEEE papers — 100% English with
fictional Signal Archive cast dialogues for BOTH Deep Explanations and Proof Steps."""

from __future__ import annotations

ENTROPY_NODES: list[dict] = [
    # ==================== E19 ====================
    {
        "id": "E19-T1",
        "code": "E19 · T1",
        "paper": "E19",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Easy",
        "layer": 1,
        "label_short": "128-Bit Exactness vs. Binary64 Failure",
        "title": "128-Bit Dynamic-Range Exactness vs. Binary64 Failure",
        "formal_statement_latex": (
            r"Under $1 \le N \le 10^5$ and $1 \le O_i, C_i \le 10^{12}$: "
            r"(1) $T_{\text{orig}}, T_{\text{comp}} \le 10^{17} < 2^{64}-1$, whereas $10^4 T_{\text{comp}} \le 10^{21} \in (2^{69}, 2^{70})$ overflows `u64` by $>54.2\times$ while fitting cleanly in `u128`/`i128`; "
            r"(2) IEEE 754 `binary64` ($p=53$ significand bits) produces off-by-one errors in $R = \lfloor 10^4 T_{\text{comp}} / T_{\text{orig}} \rfloor$ on valid inputs."
        ),
        "plain_summary": "Scaled basis-point numerators reach 10²¹ and overflow u64, while 64-bit floats lose single-byte precision past 2⁵³ and misround ratios.",
        "deep_explanation": (
            "Auditing petabyte-scale archive batches in basis points (0.01% units) looks deceptively simple until you plug in real scale bounds. "
            "Raw totals $T_{\\text{orig}}$ and $T_{\\text{comp}}$ stay under $10^{17} < 2^{57}$, fitting comfortably inside `u64`. "
            "Yet the moment you multiply the numerator by $10\\,000$ to compute exact floor basis points, the product shoots up to $10^{21}$ — overflowing `u64` by more than 54× and silently wrapping modulo $2^{64}$. "
            "Worse, switching to standard 64-bit floating point (`binary64`) is a stealth trap: with only 53 significand bits ($2^{53} \\approx 9.01 \\times 10^{15}$), adjacent floats on $[2^{53}, 2^{54})$ jump in steps of 2! "
            "A genuine 1-byte saving on a $10^{16}$-byte archive vanishes under round-to-nearest-even, wrongly reporting 10,000 bp instead of 9,999 bp."
        ),
        "proof_method": "Bit-width range analysis & constructive IEEE 754 ulp=2 counterexample",
        "proof_steps": [
            "Bound the raw sums: $N \\le 10^5$ and $O_i, C_i \\le 10^{12}$ imply $1 \\le T_{\\text{orig}}, T_{\\text{comp}} \\le 10^{17} < 2^{57} < 2^{64}-1$, so raw totals and $|S|$ fit in 64 bits.",
            "Expose `u64` overflow: scaling by $10^4$ reaches $10^4 T_{\\text{comp}} \\le 10^{21} \\in (2^{69}, 2^{70})$, exceeding $2^{64}-1$ by over $54.2\\times$ while staying $>57$ bits below $2^{127}-1$ in `u128`/`i128` and Python `int`.",
            "Construct the `binary64` trap: set $N = 10^4$, every $O_i = 10^{12}$, $C_1 = 10^{12} - 1$, and $C_i = 10^{12}$ ($i \\ge 2$), giving $T_{\\text{orig}} = 10^{16}$ and $T_{\\text{comp}} = 10^{16} - 1$.",
            "Evaluate exact floor division: $R = \\lfloor 10^4(10^{16}-1)/10^{16} \\rfloor = \\lfloor 10\\,000 - 10^{-12} \\rfloor = 9\\,999$.",
            "Trigger the float failure: $10^{16} \\in (2^{53}, 2^{54})$ has ulp $= 2$ and an even significand, so round-to-nearest-even maps $\\mathrm{fl}(10^{16}-1) = 10^{16}$, making `binary64` output $10\\,000 \\neq 9\\,999$. ∎",
        ],
        "key_example": "Counterexample: $N=10^4$, $T_{\\text{orig}}=10^{16}$, $T_{\\text{comp}}=10^{16}-1$. Exact arithmetic gives $R = 9\\,999$ bp, while IEEE 754 `f64` collapses $10^{16}-1$ into $10^{16}$ and emits $10\\,000$ bp.",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "skeptical", "text": "Master Gideon, be honest with me—did you really forge one-hundred-twenty-eight-bit brass gears just to compute a compression percentage? A plain double-precision float handles petabytes without breaking a sweat!"},
            {"speaker": "Master Gideon Crowe", "emotion": "playful", "text": "Spoken like a lad who has never watched a clock skip every odd tick! Above two to the fifty-three, binary sixty-four has no odd integers left at all—its ruler steps by two!"},
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Wait—so if our archive vault holds ten quadrillion bytes and we shave off one single byte, the float ruler literally cannot see the difference?"},
            {"speaker": "Master Gideon Crowe", "emotion": "dramatic", "text": "Vanishes without a whisper! Round-to-nearest-even swallows that saved byte whole and stamps ten thousand basis points on the ledger instead of nine thousand nine hundred ninety-nine. And sixty-four-bit integers wrap fifty-four times over! Only one-twenty-eight-bit arithmetic tells the truth."},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: check the raw vault totals first. A hundred thousand files of a trillion bytes each cap out at ten to the seventeen—comfortably under two to the fifty-seven, so sixty-four-bit registers hold the raw sums easily."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "urgent", "text": "Step two is where the axle snaps! Multiply by ten thousand for basis points and the numerator hits ten to the twenty-one—over fifty-four times past sixty-four-bit capacity, whereas u128 still has fifty-seven bits to spare!"},
            {"step_index": 2, "speaker": "Master Gideon Crowe", "emotion": "playful", "text": "Step three: now we set our trap for floating point. Take ten thousand trillion-byte files and shrink just the first file by one solitary byte—ten to the sixteen versus ten to the sixteen minus one."},
            {"step_index": 3, "speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Step four: exact integer division leaves ten thousand minus ten to the minus twelve, whose floor drops cleanly to nine thousand nine hundred ninety-nine."},
            {"step_index": 4, "speaker": "Master Gideon Crowe", "emotion": "triumphant", "text": "Step five—the fatal flaw! Because ten to the sixteen sits between two to the fifty-three and two to the fifty-four with an even significand, binary sixty-four rounds ten to the sixteen minus one straight back to ten to the sixteen, printing ten thousand! Q.E.D."},
        ],
    },
    {
        "id": "E19-T2",
        "code": "E19 · T2",
        "paper": "E19",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Easy",
        "layer": 2,
        "label_short": "Weighted Ratio & Sign-Threshold Law",
        "title": "Weighted Ratio Invariant and Sign-Threshold Equivalence",
        "formal_statement_latex": (
            r"With weights $w_i = O_i / T_{\text{orig}} > 0$ ($\sum w_i = 1$) and per-file ratios $r_i = 10^4 C_i / O_i$: "
            r"(1) $R = \lfloor \sum_{i=1}^N w_i r_i \rfloor$, so $\min_i \lfloor r_i \rfloor \le R \le \max_i \lfloor r_i \rfloor$; "
            r"(2) $S > 0 \iff R \le 9\,999$ and $S \le 0 \iff R \ge 10\,000$; "
            r"(3) $K_{\text{sh}} = N \implies S > 0$ and $K_{\text{sh}} = 0 \implies S \le 0$, whereas $1 \le K_{\text{sh}} \le N-1$ permits any sign of $S$."
        ),
        "plain_summary": "Aggregate ratio is a volume-weighted mean of per-file ratios; net savings occur iff R ≤ 9,999, yet file-win count alone never dictates the sign of savings.",
        "deep_explanation": (
            "This theorem unmasks a classic Simpson's-paradox pitfall in archival auditing: if 999 tiny log files compress by 80% while one giant pre-compressed video bloats by 1%, "
            "the shrunk-file count $K_{\\text{sh}} = 999/1000$ looks victorious even as total byte savings $S$ plunge deeply negative! "
            "Theorem 2 proves that the aggregate basis-point ratio $R$ is the floor of a *volume-weighted* convex combination of per-file ratios, "
            "and that floor truncation makes $9\\,999$ a razor-sharp threshold: saving even one byte across an entire petabyte forces $R \\le 9\\,999$, whereas $R = 10\\,000$ covers both zero net change and tiny expansion under $T_{\\text{orig}}/10^4$."
        ),
        "proof_method": "Convex combination bounds, floor monotonicity & sign equivalence",
        "proof_steps": [
            "Cancel $O_i$ inside the weighted sum: $\\sum_{i=1}^N w_i r_i = \\sum \\frac{O_i}{T_{\\text{orig}}} \\cdot \\frac{10^4 C_i}{O_i} = 10^4 T_{\\text{comp}} / T_{\\text{orig}}$.",
            "Bound by extrema: since $w_i > 0$ and $\\sum w_i = 1$, $\\min_i r_i \\le \\sum w_i r_i \\le \\max_i r_i$; monotonicity of $\\lfloor \\cdot \\rfloor$ yields $\\min_i \\lfloor r_i \\rfloor \\le R \\le \\max_i \\lfloor r_i \\rfloor$.",
            "Prove sign-threshold equivalence: $S > 0 \\iff T_{\\text{comp}} < T_{\\text{orig}} \\iff 10^4 T_{\\text{comp}} / T_{\\text{orig}} < 10^4 \\iff R \\le 9\\,999$; negating gives $S \\le 0 \\iff R \\ge 10\\,000$.",
            "Analyze file-count extremes: $K_{\\text{sh}}=N \\implies C_i \\le O_i - 1 \\implies S \\ge N > 0$; $K_{\\text{sh}}=0 \\implies C_i \\ge O_i \\implies S \\le 0$; for $1 \\le K_{\\text{sh}} \\le N-1$, concentrating dominant volume on either side yields $S>0$, $S=0$, or $S<0$ freely. ∎",
        ],
        "key_example": "Nine hundred ninety-nine 1 KB logs shrinking 50% save ~500 KB, while one 100 MB encrypted blob expanding 1% loses 1 MB — giving $K_{\\text{sh}} = 999/1000$ yet net loss $S < 0$!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Beatrix, the archive ledger says nine hundred ninety-nine out of a thousand scrolls shrank overnight—yet the warehouse shelves are MORE crowded than yesterday! Did someone tamper with the scales?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "amused", "text": "No sabotage, Theo—just the tyranny of volume! The aggregate ratio isn't a one-scroll-one-vote election; it's a volume-weighted average."},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "Aha! That one colossal encrypted tapestry swelled by one percent and wiped out every byte those nine hundred ninety-nine tiny poems saved!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "And admire the razor-sharp floor threshold: net savings are strictly positive if and only if R sits at nine thousand nine hundred ninety-nine or below. One single byte saved across the whole kingdom drops you beneath ten thousand."},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Step one: multiply each scroll's volume share w_i by its individual ratio r_i. Every O_i cancels right out, leaving the exact scaled aggregate ratio!"},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: since those positive weights sum to one, the average is trapped between the smallest and largest per-file ratio—and taking the floor preserves both walls!"},
            {"step_index": 2, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step three: positive savings mean T_comp is strictly less than T_orig, so the scaled ratio sits strictly below ten thousand—which floor division translates cleanly into R less than or equal to nine thousand nine hundred ninety-nine."},
            {"step_index": 3, "speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Step four: if every scroll shrinks, S is guaranteed positive; if none shrink, S is non-positive. Anywhere in between, one giant heavyweight scroll can swing the net sign any way it pleases!"},
        ],
    },
    {
        "id": "E19-T3",
        "code": "E19 · T3",
        "paper": "E19",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Easy",
        "layer": 1,
        "label_short": "Pigeonhole Incompressibility Theorem",
        "title": "Pigeonhole Incompressibility Theorem",
        "formal_statement_latex": (
            r"For any injective (lossless) encoder $\mathcal{E} : \{0,1\}^* \to \{0,1\}^*$, input length $L \ge 1$, and savings margin $k \in \{1,\dots,L\}$, "
            r"at most $2^{L-k+1} - 1$ inputs $x \in \{0,1\}^L$ satisfy $|\mathcal{E}(x)| \le L - k$. "
            r"Hence strictly fewer than a $2^{-(k-1)}$ fraction of $L$-bit files can shrink by $k$ or more bits."
        ),
        "plain_summary": "No lossless algorithm can compress every file: fewer than 0.79% of uniform L-bit files can ever shrink by even one single byte (k=8).",
        "deep_explanation": (
            "This is the most merciless counting law in data compression — it uses zero probability theory and zero logarithms! "
            "Because a lossless encoder $\\mathcal{E}$ must be injective (two distinct inputs can never share the same compressed output), every shrunken file needs its own unique shorter bitstring. "
            "Yet short binary strings are exponentially scarce compared to $L$-bit strings! "
            "To save even one single byte ($k = 8$ bits), all shorter binary strings combined account for strictly less than $2^{-7} \\approx 0.781\\%$ of all $2^L$ possible files. "
            "Therefore any real compressor that writes a header *must* expand high-entropy or pre-compressed streams, directly explaining why negative savings $S < 0$ inevitably arise in E19."
        ),
        "proof_method": "Geometric string count + injectivity + pigeonhole principle",
        "proof_steps": [
            "Count all binary strings of length at most $L - k$: summing $2^j$ for $j = 0, \\dots, L-k$ gives $\\sum_{j=0}^{L-k} 2^j = 2^{L-k+1} - 1$ available codewords.",
            "Apply injectivity: because $\\mathcal{E}$ is lossless, distinct $L$-bit inputs must map to distinct outputs — no two inputs can share a short codeword.",
            "Invoke the pigeonhole principle: at most $2^{L-k+1} - 1$ of the $2^L$ inputs can map into those short slots.",
            "Divide by $2^L$: the compressible fraction is $(2^{L-k+1}-1)/2^L = 2^{-(k-1)} - 2^{-L} < 2^{-(k-1)}$. At $k=8$ (one byte), strictly fewer than $2^{-7} < 0.79\\%$ can shrink. ∎",
        ],
        "key_example": "Saving just 1 byte ($k=8$): fewer than $2^{-7} = 1/128 < 0.79\\%$ of uniform $L$-bit files can shrink under *any* lossless compressor in the universe.",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "playful", "text": "Beatrix! A travelling alchemist down by the harbor swore he invented a recursive bellows that compresses EVERY manuscript in the city down to a single coin!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "amused", "text": "Oh, bless his gullible patrons! Hand me a piece of chalk and the Pigeonhole Principle—we'll unmask that fraud in ten seconds flat."},
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Because lossless means no two manuscripts can fold into the same output—every shrunken scroll needs its own private short bitstring!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "awe", "text": "And short bitstrings are dreadfully scarce! To trim off even one measly byte, fewer than zero point seven nine percent of random files can ever shrink. No alchemy on Earth can out-count the pigeonholes!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: count every pigeonhole short enough to save k bits. From length zero up to L minus k, the geometric series gives two to the L minus k plus one, minus one short strings."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "warm", "text": "Step two: since the compressor is lossless, it's strictly injective—two different L-bit files can never squeeze into the same pigeonhole."},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "dramatic", "text": "Step three: by the pigeonhole principle, at most two to the L minus k plus one minus one of all two to the L inputs can ever land in those short slots!"},
            {"step_index": 3, "speaker": "Theo Holloway", "emotion": "triumphant", "text": "Step four: divide by two to the L and the compressible share drops strictly below two to the minus k minus one—under zero point seven nine percent for a single byte! Farewell, harbor alchemist!"},
        ],
    },
    # ==================== XE08 ====================
    {
        "id": "XE08-T1",
        "code": "XE08 · T1",
        "paper": "XE08",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Easy",
        "layer": 1,
        "label_short": "Float-Free Ceiling Bit-Length Identity",
        "title": "Floating-Point-Free Bit-Length Identity",
        "formal_statement_latex": (
            r"For all integers $1 \le f \le N$, define $\mathrm{bl}(0) = 0$ and $\mathrm{bl}(q) = \lfloor \log_2 q \rfloor + 1 = 64 - \mathrm{clz}_{64}(q)$ for $q \ge 1$. Then "
            r"$\min\{b \in \mathbb{Z}_{\ge 0} : f \cdot 2^b \ge N\} = \lceil \log_2(N / f) \rceil = \mathrm{bl}(\lfloor (N - 1) / f \rfloor)$."
        ),
        "plain_summary": "The ceiling of log₂(N/f) evaluates 100% exactly without floats via one integer division and a single hardware bit_length / leading_zeros instruction.",
        "deep_explanation": (
            "Computing Shannon codeword lengths $b_c = \\lceil \\log_2(N/f_c) \\rceil$ via `ceil(log2(N / f))` hides a notorious cross-platform minefield: "
            "whenever $N/f_c$ is an exact power of two $2^k$, a single unit-in-the-last-place upward rounding nudge in `libm`'s `log2` sends `ceil` jumping from $k$ to $k+1$! "
            "Theorem 1 replaces floating-point logarithms altogether with the pure integer identity `((N - 1) // f).bit_length()` (or `64 - ((n - 1) / f).leading_zeros()` in Rust), "
            "executing in a single hardware `lzcnt`/`bsr` cycle with mathematically guaranteed exactness for every $1 \\le f \\le N$."
        ),
        "proof_method": "Integer floor-division sandwich $f \\cdot 2^{k-1} \\le fq < N \\le f(q+1) \\le f \\cdot 2^k$",
        "proof_steps": [
            "Match the minimization form: $f \\cdot 2^b \\ge N \\iff 2^b \\ge N/f \\iff b \\ge \\log_2(N/f)$, whose smallest non-negative integer $b$ is $\\lceil \\log_2(N/f) \\rceil$.",
            "Verify the boundary case $f = N$: here $q = \\lfloor (N-1)/N \\rfloor = 0$, $\\mathrm{bl}(0) = 0$, and $f \\cdot 2^0 = N$ gives $b_c = 0$.",
            "For $1 \\le f < N$, let $q = \\lfloor (N-1)/f \\rfloor \\ge 1$ and $k = \\mathrm{bl}(q) \\ge 1$. Floor division implies $q \\le (N-1)/f < q+1 \\iff fq < N \\le f(q+1)$.",
            "By definition of bit length $k = \\mathrm{bl}(q)$, $2^{k-1} \\le q \\le 2^k - 1$, meaning $2^{k-1} \\le q$ and $q+1 \\le 2^k$.",
            "Multiply by $f \\ge 1$ and chain: $f \\cdot 2^{k-1} \\le fq < N \\le f(q+1) \\le f \\cdot 2^k$. The strict left inequality forces $b_c \\ge k$ while the right proves $b_c \\le k$, so $b_c = k = \\mathrm{bl}(q)$. ∎",
        ],
        "key_example": "At $N=16, f=4$: $N/f = 4 = 2^2$, and $q = \\lfloor 15/4 \\rfloor = 3 = (11)_2$ has $\\mathrm{bl}(3) = 2$ — immune to `log2(4.0)` ever drifting to `2.0000000000000004`.",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Nadia, why banish logarithms from the loom? Isn't ceiling of log base two of N over f a single lazy line of code?"},
            {"speaker": "Nadia Calder", "emotion": "urgent", "text": "Never wire a floating-point ceiling right on top of a power of two, Theo! When N over f is exactly eight, one microscopic ULP sneeze upward turns three point zero into three point zero-zero-zero-one—and ceiling leaps to four!"},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "Whoa! So instead you compute N minus one floor-divided by f and count its bits in pure integer silicon?"},
            {"speaker": "Nadia Calder", "emotion": "triumphant", "text": "One hardware leading-zero-count instruction, zero floats, single clock cycle, and bit-identical across every workshop loom from x86 to ARM!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step one: rewrite f times two to the b at least N as b at least log two of N over f—so the smallest integer b is literally the ceiling logarithm."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "warm", "text": "Step two: dispose of the constant-string case f equals N. Then N minus one over f floors to zero, whose bit length is zero—matching two to the zero equals one."},
            {"step_index": 2, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step three: for f strictly less than N, floor division traps N tightly between f times q strictly on the left and f times q plus one on the right."},
            {"step_index": 3, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step four: and because q has bit length k, q itself is trapped between two to the k minus one and two to the k minus one—so q plus one never exceeds two to the k!"},
            {"step_index": 4, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step five: chain both inequalities together! f times two to the k minus one is strictly below N, while f times two to the k sits at or above N. That nails b_c equal to k identically!"},
        ],
    },
    {
        "id": "XE08-T2",
        "code": "XE08 · T2",
        "paper": "XE08",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Easy",
        "layer": 2,
        "label_short": "Kraft Feasibility for Ceiling Lengths",
        "title": "Kraft–McMillan Prefix-Code Feasibility",
        "formal_statement_latex": (
            r"For any non-empty string $S$, the ceiling lengths $b_c = \lceil -\log_2 p_c \rceil$ satisfy "
            r"$\sum_{c \in \Sigma_S} 2^{-b_c} \le 1$, with equality iff every empirical probability $p_c = f_c/N$ is a dyadic rational $2^{-b_c}$. "
            r"Hence an instantaneous binary prefix-free code with exact lengths $\{b_c\}$ always exists."
        ),
        "plain_summary": "Rounding ideal lengths −log₂(p_c) upward shrinks each term 2^(−b_c) ≤ p_c, guaranteeing a Kraft sum ≤ 1 and an explicit prefix-free code.",
        "deep_explanation": (
            "The magic of rounding ideal codeword lengths *upward* to $b_c = \\lceil -\\log_2 p_c \\rceil$ (rather than to the nearest integer) is that each codeword claims slightly *less* tree space than its ideal share $p_c$: $2^{-b_c} \\le p_c$. "
            "Since all empirical probabilities sum to exactly 1, the Kraft budget $\\sum 2^{-b_c}$ can never exceed 1! "
            "Only when every probability happens to be an exact power of two ($1/2, 1/4, 1/8, \\dots$) does the budget saturate to 1 with zero wasted leaves."
        ),
        "proof_method": "Monotonicity of $t \\mapsto 2^{-t}$ + Kraft's constructive dyadic subintervals",
        "proof_steps": [
            "By definition of ceiling, $b_c = \\lceil -\\log_2 p_c \\rceil \\ge -\\log_2 p_c$ for every $c \\in \\Sigma_S$, with equality iff $p_c = 2^{-b_c}$ is dyadic.",
            "Because $t \\mapsto 2^{-t}$ is strictly decreasing, $2^{-b_c} \\le 2^{\\log_2 p_c} = p_c$.",
            "Sum across all active symbols: $\\sum_{c \\in \\Sigma_S} 2^{-b_c} \\le \\sum_{c \\in \\Sigma_S} p_c = \\frac{1}{N}\\sum f_c = 1$.",
            "By Kraft's constructive theorem, sorting lengths $b_{(1)} \\le \\dots \\le b_{(K)}$ and assigning the $b_{(j)}$-bit expansion of $\\sum_{i<j} 2^{-b_{(i)}}$ carves disjoint dyadic tiles in $[0,1)$, yielding an explicit prefix-free code. ∎",
        ],
        "key_example": "For dyadic $p = (1/2, 1/4, 1/4)$, $b = (1, 2, 2)$ saturates Kraft at $1.0$. For $p = (1/3, 1/3, 1/3)$, $b = (2, 2, 2)$ leaves $1/4$ of the tree unused ($3/4 < 1$).",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Beatrix, why do Shannon codes always round ideal bit lengths UP with ceiling instead of rounding to the nearest whole number?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Think of Kraft's inequality as a strict floor-plan budget of one square yard. Rounding a codeword's length UP shrinks its tile width two to the minus b safely below p!"},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "Oh! If you rounded DOWN instead, the tile would swell wider than p and crash right into its neighbor!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "awe", "text": "Precisely! Rounding up guarantees your tiles always fit inside the unit room—hitting the far wall cleanly if and only if every probability is an exact power of two."},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: by the very meaning of ceiling, b_c is at least minus log two of p_c, with equality solely when p_c is a clean dyadic power of two."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: raise two to the negative of both sides—since two to the minus t slopes strictly downward, the inequality flips and two to the minus b_c sits at or below p_c!"},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Step three: add those terms over every symbol in the alphabet! The right side is just the sum of all probabilities, which equals one on the nose!"},
            {"step_index": 3, "speaker": "Theo Holloway", "emotion": "triumphant", "text": "Step four: sort the ceiling lengths and lay their dyadic prefix sums left-to-right across zero to one—Kraft's construction hands us a guaranteed collision-free code!"},
        ],
    },
    {
        "id": "XE08-T3",
        "code": "XE08 · T3",
        "paper": "XE08",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Easy",
        "layer": 3,
        "label_short": "Entropy Sandwich & Huffman Dominance",
        "title": "Entropy Redundancy Sandwich and Huffman Dominance",
        "formal_statement_latex": (
            r"With empirical entropy $H(S) = -\sum p_c \log_2 p_c$ and average ceiling length $\bar{L} = C_{\text{total}}/N$: "
            r"$H(S) \le \bar{L} < H(S) + 1$, and equivalently $N H(S) \le C_{\text{Huff}} \le C_{\text{total}} < N(H(S) + 1)$, "
            r"with $C_{\text{total}} = N H(S)$ iff every $p_c$ is dyadic."
        ),
        "plain_summary": "Optimal Huffman coding is trapped between Shannon entropy NH(S) below and the integer ceiling code C_total < N(H(S)+1) above.",
        "deep_explanation": (
            "This theorem delivers the famous one-bit guarantee for symbol-by-symbol prefix codes and bridges the Entropy series straight into the Huffman series. "
            "Each ceiling $\\lceil -\\log_2 p_c \\rceil$ adds strictly less than 1 bit of quantization overhead above ideal self-information $-\\log_2 p_c$. "
            "Because those ceiling lengths form a *valid* prefix code (`XE08-T2`), and Huffman's algorithm finds the *minimum* prefix code (`M01-T1`), Huffman must beat or tie $C_{\\text{total}}$ while still obeying Shannon's lower bound $NH(S)$ (`M18-T3`). "
            "That is why production encoders like DEFLATE and Zstandard run cheap $O(|\\Sigma|)$ ceiling scans to upper-bound Huffman cost before ever allocating a tree."
        ),
        "proof_method": "Ceiling sandwich inequality + Kraft feasibility + Huffman optimality",
        "proof_steps": [
            "Bound each symbol's ceiling: $-\\log_2 p_c \\le b_c < -\\log_2 p_c + 1$ for every $c \\in \\Sigma_S$.",
            "Multiply by $p_c > 0$ and sum over $c \\in \\Sigma_S$ (using $\\sum p_c = 1$): $H(S) \\le \\sum p_c b_c < H(S) + 1$.",
            "Multiply through by $N$ to obtain $NH(S) \\le C_{\\text{total}} < N(H(S) + 1)$, with left equality iff every $p_c$ is dyadic.",
            "Combine with Kraft & Huffman: `XE08-T2` guarantees a prefix code of lengths $\\{b_c\\}$, so Huffman optimality gives $C_{\\text{Huff}} \\le C_{\\text{total}}$, while Kraft–McMillan (`M18-T3`) enforces $C_{\\text{Huff}} \\ge NH(S)$. ∎",
        ],
        "key_example": "On a skewed binary source $p=(0.99, 0.01)$, $H(S) \\approx 0.081$ bits/symbol, yet every symbol-wise prefix code needs $\\ge 1$ bit/symbol — pushing Huffman right up against the $+1$ ceiling!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Beatrix, just how close can Huffman's loom actually get to Shannon's mythical entropy floor?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Picture a royal sandwich, Theo! On the bottom slice sits N times Shannon entropy; on the top slice sits N times entropy plus one—and Shannon's ceiling code fits strictly underneath the top crust!"},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "Wait—and because those ceiling lengths are already Kraft-legal, Huffman's optimal tree HAS to score at least as low as the ceiling code while never piercing Shannon's floor!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Squeezed right inside a one-bit-per-symbol window! That lets Nadia's encoders preview Huffman's cost in microseconds without building a single branch."},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: for every symbol, taking the ceiling adds at least zero and strictly less than one bit above minus log two of p_c."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "warm", "text": "Step two: weight each inequality by its probability p_c and sum across the alphabet. The probabilities sum to one, trapping average ceiling length between H and H plus one!"},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step three: scale everything up by message length N—giving N H of S at most C_total strictly below N times H plus one, with exact equality only on dyadic probabilities."},
            {"step_index": 3, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step four: since Theorem Two proved a valid prefix code exists with lengths b_c, optimal Huffman must beat or tie C_total while staying above N H of S by Shannon's bound! Sandwich sealed!"},
        ],
    },
    # ==================== M18 ====================
    {
        "id": "M18-T1",
        "code": "M18 · T1",
        "paper": "M18",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 1,
        "label_short": "Non-Negativity, Concavity & Uniform Max",
        "title": "Non-Negativity, Strict Concavity, and Uniform Maximum",
        "formal_statement_latex": (
            r"For any probability distribution $p = (p_a)_{a \in \Sigma_S}$ on $m = |\Sigma_S| \ge 1$ symbols: "
            r"$0 \le H(p) \le \log_2 m \le \log_2 94 \approx 6.5546$ bits/symbol. "
            r"$H(p) = 0 \iff m = 1$; $H(p)$ is strictly concave on $\Delta^{m-1}$; and $H(p) = \log_2 m \iff p_a = 1/m$ for all $a$."
        ),
        "plain_summary": "Shannon entropy spans from 0 (constant stream) to log₂(m) (uniform chaos) because φ(t) = −t log₂ t is strictly concave.",
        "deep_explanation": (
            "Strict concavity gives Shannon entropy a sweeping geometric shape: blending two predictable streams with different symbol habits always yields a *more* unpredictable mixture than their average! "
            "Because $\\phi''(t) = -\\frac{1}{t \\ln 2} < 0$ across all of $(0, 1]$, Jensen's inequality drives the unique global peak straight to the center of the probability simplex where every symbol is equally likely ($p_a = 1/m$). "
            "In security auditing, this upper ceiling immediately separates structured printable ASCII (well below $\\log_2 94 \\approx 6.55$ bits/char) from encrypted or packed binaries hugging $\\log_2 256 = 8$ bits/byte."
        ),
        "proof_method": "Second-derivative curvature test ($\\phi''(t) < 0$) + Jensen's inequality",
        "proof_steps": [
            "Prove non-negativity: for every $a \\in \\Sigma_S$, $0 < p_a \\le 1 \\implies -\\log_2 p_a \\ge 0$, so every term $-p_a \\log_2 p_a \\ge 0$. The sum vanishes iff every $p_a = 1$, i.e. $m = 1$.",
            "Establish strict concavity: let $\\phi(t) = -t \\log_2 t$ on $(0, 1]$. Differentiating twice yields $\\phi'(t) = -\\log_2 t - \\frac{1}{\\ln 2}$ and $\\phi''(t) = -\\frac{1}{t \\ln 2} < 0$.",
            "Apply Jensen's inequality to the uniform average of $\\{p_a\\}$ (where $\\frac{1}{m}\\sum p_a = \\frac{1}{m}$): $\\frac{1}{m} H(p) = \\frac{1}{m}\\sum \\phi(p_a) \\le \\phi(1/m) = \\frac{\\log_2 m}{m}$.",
            "Multiply by $m$: $H(p) \\le \\log_2 m \\le \\log_2 94$. By strict concavity of $\\phi$, equality holds iff every $p_a = 1/m$. ∎",
        ],
        "key_example": "A constant scroll `'AAAAA'` has $m=1 \\implies H=0$. Perfectly uniform 94-character printable ASCII hits the ceiling $H = \\log_2 94 \\approx 6.5546$ bits/symbol.",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Beatrix, why does shuffling two tidy, predictable telegrams into one bag always make the combined stream HARDER to compress?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Because the entropy dome arches gracefully upward, Theo! Take two derivatives of minus t log two t—it bends strictly downward everywhere."},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "So mixing two distributions is like drawing a chord beneath a cathedral dome—the dome ALWAYS rises above the chord!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "awe", "text": "What a fine image! Zero at the sharp corners where one symbol rules alone, and rising to its highest crown—log two of m—dead center where every symbol is equally likely."},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: every active probability sits between zero and one, so minus log two of p_a is never negative. The whole sum can only hit zero when a single symbol owns probability one!"},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: differentiate phi of t equals minus t log two t twice. The second derivative is minus one over t natural log two—strictly negative across the entire interval!"},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Step three: now unleash Jensen's inequality! The average of phi across all m probabilities cannot exceed phi evaluated at their mean, which is one over m."},
            {"step_index": 3, "speaker": "Theo Holloway", "emotion": "triumphant", "text": "Step four: multiply both sides by m and entropy is capped at log two of m—with equality exclusively when every symbol wears the exact same probability one over m!"},
        ],
    },
    {
        "id": "M18-T2",
        "code": "M18 · T2",
        "paper": "M18",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 2,
        "label_short": "Factored Entropy & Signed-Zero Shield",
        "title": "Factored Identity and IEEE 754 Signed-Zero Immunity",
        "formal_statement_latex": (
            r"For every non-empty string $S$ of length $N$: $B(S) = N \log_2 N - \sum_{a \in \Sigma_S} c_a \log_2 c_a$ and $H(S) = B(S)/N$. "
            r"Moreover, for $m \ge 2$ and $N \le 200\,000$, $H(S) > 8.8 \times 10^{-5} \gg 10^{-12}$, so clamping $|x| < 10^{-12} \mapsto +0.0$ strictly separates $m=1$ from $m \ge 2$ and prevents `-0.0000`."
        ),
        "plain_summary": "Factoring B(S) = N log₂ N − ∑ c_a log₂ c_a removes per-symbol divisions, and a 10⁻¹² clamp banishes IEEE 754 '-0.0000' with seven orders of safety margin.",
        "deep_explanation": (
            "Two crisp numerical engineering insights meet here. First, pulling $\\log_2 N$ outside the histogram sum removes every inner-loop division and produces the exact factored identity $B(S) = N\\log_2 N - \\sum c_a \\log_2 c_a$ (the very trick lifted to Markov order-1 in `XM06-T2`). "
            "Second, on a constant string ($m=1$, $p=1.0$), evaluating `-1.0 * log2(1.0)` in IEEE 754 produces *negative zero* (`-0.0`), which prints as `-0.0000` and trips strict output checks! "
            "The proof calculates the smallest possible positive entropy across $N \\le 200\\,000$ (one rogue character among $N-1$ identical ones) and proves it exceeds $8.8 \\times 10^{-5}$ — seven orders of magnitude above the $10^{-12}$ clamp."
        ),
        "proof_method": "Logarithm quotient expansion + minimum positive entropy separation bound",
        "proof_steps": [
            "Expand the quotient logarithm: $\\log_2(c_a/N) = \\log_2 c_a - \\log_2 N$ inside $B(S) = -\\sum_{a \\in \\Sigma_S} c_a \\log_2(c_a/N)$.",
            "Pull $\\log_2 N$ out using $\\sum_{a \\in \\Sigma_S} c_a = N$: $B(S) = N \\log_2 N - \\sum_{a \\in \\Sigma_S} c_a \\log_2 c_a$, and recover $H(S) = B(S)/N$.",
            "Find the minimum positive entropy for $m \\ge 2$: the most skewed split $c_1 = N-1, c_2 = 1$ yields $H(S) > \\frac{1}{N}\\log_2 N$.",
            "Evaluate at worst-case $N = 200\\,000$: $\\frac{\\log_2(2 \\times 10^5)}{2 \\times 10^5} > 8.8 \\times 10^{-5} \\gg 10^{-12}$, proving clamping $|x| < 10^{-12} \\mapsto +0.0$ eliminates `-0.0000` with zero false positives. ∎",
        ],
        "key_example": "On `'ZZZZ'`, `-1.0 * log2(1.0)` yields `-0.0`, formatting as `-0.0000`. On 199,999 `'A'`s plus one `'B'`, $H > 8.8 \\times 10^{-5} \\gg 10^{-12}$.",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "playful", "text": "Master Gideon, my loom just printed MINUS zero point zero zero zero zero on a scroll of pure A's! Since when does zero have a grudge?!"},
            {"speaker": "Master Gideon Crowe", "emotion": "amused", "text": "Meet the phantom of IEEE 754 signed zero! When p is one, log two of one is zero, and slapping a minus sign in front conjures negative zero straight onto your print ribbon!"},
            {"speaker": "Theo Holloway", "emotion": "skeptical", "text": "Easy enough to snap tiny numbers to positive zero—except how do I know a ten-to-the-minus-twelve clamp won't accidentally erase a real, barely-varying scroll?"},
            {"speaker": "Master Gideon Crowe", "emotion": "triumphant", "text": "Because Theorem Two measures the narrowest real heartbeat possible! Even one stray letter in two hundred thousand produces entropy above eight point eight times ten to the minus five—seven full orders of magnitude above the clamp!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: split log two of c_a over N into log two of c_a minus log two of N—no inner-loop division required."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "excited", "text": "Step two: since all counts sum to N, log two of N factors cleanly out front—leaving N log two N minus the sum of c_a log two c_a!"},
            {"step_index": 2, "speaker": "Master Gideon Crowe", "emotion": "thoughtful", "text": "Step three: now ask what the quietest non-constant scroll looks like. It has N minus one identical letters and just one rebel—whose contribution alone exceeds one over N times log two N."},
            {"step_index": 3, "speaker": "Theo Holloway", "emotion": "triumphant", "text": "Step four: plug in N equals two hundred thousand and that floor sits past eight point eight times ten to the minus five—miles above ten to the minus twelve, so clamping kills negative zero with zero risk!"},
        ],
    },
    {
        "id": "M18-T3",
        "code": "M18 · T3",
        "paper": "M18",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 2,
        "label_short": "Shannon's Source Coding Lower Bound",
        "title": "Shannon's Lossless Source Coding Lower Bound",
        "formal_statement_latex": (
            r"For any uniquely decodable binary code $C : \Sigma_S \to \{0,1\}^*$ with codeword lengths $\ell_a = |C(a)|$: "
            r"$L_{\text{tot}}(S) = \sum_{a \in \Sigma_S} c_a \ell_a \ge B(S) = N H(S)$ and $\bar{L} = L_{\text{tot}}(S)/N \ge H(S)$, "
            r"with equality if and only if $\ell_a = -\log_2 p_a$ for every $a \in \Sigma_S$."
        ),
        "plain_summary": "No uniquely decodable binary code can average fewer bits per symbol than Shannon entropy H(S) — an inviolable law of lossless compression.",
        "deep_explanation": (
            "The crown jewel of Claude Shannon's 1948 revolution fits into three breathtaking lines of algebra linking two foundational pillars: "
            "First, McMillan's theorem (`M17-T1`) enforces Kraft's budget $\\sum 2^{-\\ell_a} \\le 1$ on *every* uniquely decodable code — even non-prefix ones! "
            "Second, applying the tangent-line bound $\\ln u \\le u - 1$ (`PRF-LOG-INEQ`) to $u_a = 2^{-\\ell_a} / p_a$ collapses $H(S) - \\bar{L}$ directly into $\\frac{1}{\\ln 2}(\\sum 2^{-\\ell_a} - 1) \\le 0$. "
            "Equality is attained if and only if the tree is completely full and every length hits $-\\log_2 p_a$ exactly — i.e., a dyadic source."
        ),
        "proof_method": "McMillan's inequality ($\\sum 2^{-\\ell_a} \\le 1$) + fundamental log bound $\\ln u \\le u - 1$",
        "proof_steps": [
            "Invoke McMillan's theorem (`M17-T1`): unique decodability of $C$ guarantees $\\sum_{a \\in \\Sigma_S} 2^{-\\ell_a} \\le 1$.",
            "Write the gap as a single natural-log sum: $H(S) - \\bar{L} = \\frac{1}{\\ln 2} \\sum_{a \\in \\Sigma_S} p_a \\ln\\!\\left(\\frac{2^{-\\ell_a}}{p_a}\\right)$.",
            "Apply $\\ln u \\le u - 1$ termwise to $u_a = 2^{-\\ell_a}/p_a > 0$: $H(S) - \\bar{L} \\le \\frac{1}{\\ln 2}\\sum p_a\\!\\left(\\frac{2^{-\\ell_a}}{p_a} - 1\\right)$.",
            "Cancel $p_a$ and apply $\\sum p_a = 1$: $H(S) - \\bar{L} \\le \\frac{1}{\\ln 2}\\left(\\sum 2^{-\\ell_a} - 1\\right) \\le 0$, so $\\bar{L} \\ge H(S)$ and $L_{\\text{tot}}(S) \\ge N H(S)$.",
            "Equality holds iff $2^{-\\ell_a}/p_a = 1$ for every $a \\in \\Sigma_S$, meaning $\\ell_a = -\\log_2 p_a$ identically. ∎",
        ],
        "key_example": "Printed English has order-0 entropy $H(S) \\approx 4.1$ bits/letter: no memoryless Huffman or arithmetic code can beat $4.1 N$ bits — to go lower you must exploit context (`XM06`, `V16`, `XH07`).",
        "explanation_dialogue": [
            {"speaker": "Prof. Beatrix Halstead", "emotion": "awe", "text": "Hush a moment, Theo, and look at the center of our Archive map. This single theorem is the speed of light for lossless compression—Shannon's Source Coding Lower Bound."},
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "I still can't get over how tiny the proof is! Just McMillan's Kraft sum paired with natural log of u at most u minus one!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Three lines of ink—and out steps an unbreakable law! No uniquely decodable binary codebook, no matter how fiendishly engineered, can ever average fewer bits per symbol than H of S."},
            {"speaker": "Theo Holloway", "emotion": "thoughtful", "text": "So when Nadia compresses English text down past four bits per letter, she isn't breaking Shannon's wall—she's moving from memoryless unigrams into Markov context models and Context Tree Weighting!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: summon McMillan's theorem. Because the code is uniquely decodable, the sum of two to the minus L_a cannot exceed one."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: subtract average code length from entropy and combine both logs into a single natural log of two to the minus L_a divided by p_a."},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Step three: now drop our favorite tangent bound—natural log of u is at most u minus one—onto every single ratio!"},
            {"step_index": 3, "speaker": "Theo Holloway", "emotion": "awe", "text": "Step four: every p_a cancels right out! You're left with the Kraft sum minus one, which is guaranteed less than or equal to zero—so average length is at least H of S!"},
            {"step_index": 4, "speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Step five: and equality requires every single ratio to equal one—meaning every codeword length hits minus log two of p_a right on the bullseye!"},
        ],
    },
    # ==================== XM06 ====================
    {
        "id": "XM06-T1",
        "code": "XM06 · T1",
        "paper": "XM06",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 3,
        "label_short": "Chain Rule & Conditioning Reduces Entropy",
        "title": "Chain Rule and Conditioning Reduces Entropy",
        "formal_statement_latex": (
            r"For jointly distributed $(X, Y)$ over $\Sigma^2$: "
            r"$H(X, Y) = H(X) + H(Y \mid X)$ and $H(Y \mid X) \le H(Y)$, "
            r"so mutual information $I(X; Y) = H(Y) - H(Y \mid X) \ge 0$, with equality iff $X$ and $Y$ are independent."
        ),
        "plain_summary": "Knowing the previous symbol can never increase expected uncertainty about the next: H(Y|X) ≤ H(Y), saving exactly mutual information I(X; Y) ≥ 0.",
        "deep_explanation": (
            "Information never hurts — on average! The moment you spy the letter `'Q'` in an English scroll, uncertainty about the next character collapses almost to zero because `'U'` follows nearly every time. "
            "The chain rule splits joint entropy $H(X, Y)$ cleanly into the first symbol's entropy plus the conditional entropy of the second. "
            "Because mutual information $I(X; Y) = D_{\\text{KL}}(P_{X,Y} \\parallel P_X P_Y)$ obeys Gibbs' inequality (`XM07-T1`) via $\\ln u \\le u - 1$, $I(X; Y) \\ge 0$ is ironclad — dropping printed English from ~4.1 bits/letter at order 0 down to ~3.3 bits/letter at order 1."
        ),
        "proof_method": "Product rule for joint probability + log inequality $\\ln u \\le u - 1$",
        "proof_steps": [
            "Substitute $P_{X,Y}(a,b) = P_X(a) P_{Y|X}(b \\mid a)$ into $H(X,Y) = -\\sum_{a,b} P_{X,Y}(a,b) \\log_2 P_{X,Y}(a,b)$ and split the log of the product.",
            "Marginalize out $b$ in the first sum to obtain $-\\sum_a P_X(a)\\log_2 P_X(a) = H(X)$; the second sum is by definition $H(Y \\mid X)$, proving the chain rule.",
            "Over support $\\mathcal{S} = \\{(a,b) : P_{X,Y}(a,b) > 0\\}$, apply $\\ln u \\le u - 1$ to $u = P_X(a)P_Y(b)/P_{X,Y}(a,b)$: $-I(X;Y) \\le \\frac{1}{\\ln 2}(\\sum_{\\mathcal{S}} P_X(a)P_Y(b) - 1) \\le 0$.",
            "Conclude $I(X;Y) \\ge 0$ and $H(Y \\mid X) \\le H(Y)$, with equality iff $P_{X,Y}(a,b) = P_X(a)P_Y(b)$ everywhere (independence). ∎",
        ],
        "key_example": "In English prose, after observing `'Q'`, conditional uncertainty $H(X_t \\mid X_{t-1} = \\text{'Q'})$ plummets near 0 bits versus $H_0 \\approx 4.1$ bits unconditioned.",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Beatrix, if I peek at the letter right before the one I'm coding, could knowing that clue EVER make expected uncertainty worse?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "For a true joint law, never! Conditioning reduces entropy—H of Y given X never exceeds H of Y."},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "And the exact discount you earn is mutual information I of X and Y—dropping English from four point one bits down to three point three with just a single letter of memory!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "One glimpse backward, almost a full bit saved per letter! That simple chain rule is the doorway to PPM, PAQ, and every context compressor in the Archive."},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: factor the joint probability P(a, b) into P(a) times P(b given a), and split the logarithm of the product into two separate sums."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "warm", "text": "Step two: summing out b in the first piece leaves pure H of X, while the second piece IS the definition of conditional entropy H of Y given X! Chain rule proved!"},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Step three: now write minus mutual information using the ratio P(a)P(b) over P(a,b), and drop our tangent bound natural log of u at most u minus one onto every pair!"},
            {"step_index": 3, "speaker": "Theo Holloway", "emotion": "triumphant", "text": "Step four: the product sum over the support is at most one, forcing minus I to be non-positive—so I(X; Y) is at least zero, hitting zero only when X and Y are completely independent!"},
        ],
    },
    {
        "id": "XM06-T2",
        "code": "XM06 · T2",
        "paper": "XM06",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 3,
        "label_short": "Factored Bigram Identity & Boundary Offset",
        "title": "Factored Count Identity and Finite-Boundary Offset",
        "formal_statement_latex": (
            r"For $S = s_0 \dots s_{N-1}$ ($N \ge 2$, $M = N-1$): "
            r"(1) $r_a = n_a - \mathbf{1}[a = s_{N-1}]$ and $H_1 = \frac{1}{N-1}\left(\sum_{r_a > 0} r_a \log_2 r_a - \sum_{n_{a,b} > 0} n_{a,b} \log_2 n_{a,b}\right)$; "
            r"(2) $\Delta H = I(X_t; X_{t+1}) + (H_0 - H(X_{t+1}))$ where $|H_0 - H(X_{t+1})| = O((\log N)/N)$, though finite open strings can exhibit $\Delta H < 0$ (e.g., $S = \text{AAB}$)."
        ),
        "plain_summary": "Order-1 entropy factors division-free from counts — yet on short open strings, omitting s₀ from successors can make empirical gain ΔH strictly negative!",
        "deep_explanation": (
            "Here is a marvelous trap that ambushes almost everyone who implements empirical Markov entropy! "
            "Having just read `XM06-T1` ($H(Y \\mid X) \\le H(Y)$), programmers instinctively store $\\Delta H = H_0 - H_1$ in an unsigned integer — and crash on tiny inputs! "
            "Why? Because $H_0$ counts all $N$ characters $s_0, \\dots, s_{N-1}$, whereas $H_1$ only scores the $N-1$ *successors* $s_1, \\dots, s_{N-1}$ (since $s_0$ has no predecessor). "
            "On the tiny three-letter string `S = \"AAB\"`, $H_0 \\approx 0.9183$ bits (two A's and one B), while the two bigrams `AA` and `AB` yield a perfectly balanced successor coin flip $H_1 = 1.0000$ bit — so $\\Delta H \\approx -0.0817$ bits! "
            "Theorem 2 proves that this boundary shift vanishes at rate $O((\\log N)/N)$ while establishing the division-free factored formula for fast evaluation."
        ),
        "proof_method": "Algebraic count factoring + total variation distance & entropy continuity",
        "proof_steps": [
            "Outgoing row sums: every index $i \\le N-2$ contributes 1 to $r_{s_i}$, whereas only the terminal symbol $s_{N-1}$ lacks a successor, yielding $r_a = n_a - \\mathbf{1}[a = s_{N-1}]$.",
            "Factor $M H_1$: expand $\\log_2(n_{a,b}/r_a) = \\log_2 n_{a,b} - \\log_2 r_a$ and substitute $\\sum_b n_{a,b} = r_a$ to obtain $M H_1 = \\sum r_a \\log_2 r_a - \\sum n_{a,b} \\log_2 n_{a,b}$.",
            "Decompose $\\Delta H$: for a uniform bigram $(X_t, X_{t+1})$, `XM06-T1` gives $\\Delta H = H_0 - H_1 = I(X_t; X_{t+1}) + (H_0 - H(X_{t+1}))$.",
            "Bound the boundary offset: omitting $s_0$ shifts the unigram law by total variation distance $\\delta \\le 1/N$, so entropy continuity bounds $|H_0 - H(X_{t+1})| \\le \\delta \\log_2(|\\Sigma|/\\delta) = O((\\log N)/N)$.",
            "Exhibit negative gain: for $S = \\text{AAB}$ ($N=3$), $H_0 \\approx 0.9183$ while bigrams `AA`, `AB` give $H_1 = 1.0000$, so $\\Delta H \\approx -0.0817 < 0$ (requiring signed `i64` output). ∎",
        ],
        "key_example": "For `S = \"AAB\"`: $H_0 \\approx 0.9183$ bits, yet after `'A'` we see `'A'` once and `'B'` once, giving $H_1 = 1.0000$ bit and $\\Delta H \\approx -0.0817$ bits!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "skeptical", "text": "Hold everything, Beatrix! Two minutes ago you promised conditioning ALWAYS reduces entropy—so why did my loom spit out NEGATIVE information gain on the three-letter word A-A-B?!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "playful", "text": "Haha! You just tripped straight into the finite-boundary paradox, Theo! Count carefully WHICH letters H zero and H one actually inspect."},
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Let's see... H zero counts all three letters—two A's and a B, point nine two bits. But the bigrams are A-A and A-B, so the second letters are one A and one B—a full one point zero bits!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Dropping the very first character shifts the marginal distribution! For long manuscripts that boundary ripple shrinks like log N over N, but on short open strings you MUST keep delta H signed!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: every character except the very last one has a successor, so each outgoing row sum r_a equals n_a minus one if a happens to be the final symbol."},
            {"step_index": 1, "speaker": "Nadia Calder", "emotion": "excited", "text": "Step two: split log two of n_{a,b} over r_a and collect the row sums—every inner-loop division vanishes into sum of r_a log r_a minus sum of n_{a,b} log n_{a,b}!"},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Step three: apply Theorem One to a random bigram. Delta H breaks into non-negative mutual information PLUS the tiny mismatch between H zero and the successor entropy H of X_{t+1}."},
            {"step_index": 3, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step four: dropping s_0 shifts the empirical law by at most one over N in total variation distance—so entropy continuity squeezes that boundary shift to O of log N over N."},
            {"step_index": 4, "speaker": "Theo Holloway", "emotion": "playful", "text": "Step five: and on tiny S equals A-A-B, that boundary term wins outright—handing us minus zero point zero eight one seven bits and proving signed integers are non-negotiable!"},
        ],
    },
    {
        "id": "XM06-C1",
        "code": "XM06 · C1",
        "paper": "XM06",
        "series": "Entropy",
        "kind": "corollary",
        "difficulty": "Medium",
        "layer": 4,
        "label_short": "Stationary Markov Entropy Rate",
        "title": "Stationary Markov Entropy Rate and Coding Gain",
        "formal_statement_latex": (
            r"For a stationary ergodic first-order Markov chain $\{X_t\}$, the entropy rate is "
            r"$\mathcal{H}(\mathcal{X}) = \lim_{n \to \infty} \frac{1}{n} H(X_1^n) = H(X_2 \mid X_1)$, "
            r"and $\Delta H \to I(X_1; X_2) \ge 0$ a.s. as $N \to \infty$."
        ),
        "plain_summary": "For a stationary ergodic Markov chain, the long-run entropy rate converges to H(X₂ | X₁), and empirical gain ΔH converges almost surely to I(X₁; X₂).",
        "deep_explanation": (
            "As a stream generated by a stationary ergodic Markov source grows long, iterating the chain rule (`XM06-T1`) across $X_1, \\dots, X_n$ amortizes the one-time startup cost $H(X_1)/n$ away to zero. "
            "Every subsequent symbol pays exactly $H(X_2 \\mid X_1)$, and the finite-boundary offset from `XM06-T2` vanishes completely — turning empirical $\\Delta H$ into the exact asymptotic per-symbol savings of order-1 over order-0 coding."
        ),
        "proof_method": "Iterated chain rule + Markov property + ergodic convergence",
        "proof_steps": [
            "Iterate the chain rule (`XM06-T1`) across $X_1^n$: $H(X_1^n) = H(X_1) + \\sum_{t=2}^n H(X_t \\mid X_1^{t-1})$.",
            "Apply first-order Markov memorylessness and stationarity: $H(X_t \\mid X_1^{t-1}) = H(X_t \\mid X_{t-1}) = H(X_2 \\mid X_1)$ for all $t \\ge 2$.",
            "Divide by $n$ and let $n \\to \\infty$: $\\frac{1}{n} H(X_1^n) = \\frac{1}{n} H(X_1) + \\frac{n-1}{n} H(X_2 \\mid X_1) \\to H(X_2 \\mid X_1)$.",
            "Invoke ergodicity: empirical frequencies converge almost surely to true marginals and transitions, so $\\Delta H = H_0 - H_1 \\to H(X_1) - H(X_2 \\mid X_1) = I(X_1; X_2) \\ge 0$. ∎",
        ],
        "key_example": "Across long genomic DNA reads, $I(X_1; X_2)$ measures the exact long-run bit savings per base pair from dinucleotide Markov modeling.",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "So once a scroll runs for millions of characters, does that pesky A-A-B boundary quirk fade away completely?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Completely! In a stationary ergodic Markov stream, the lone first character's cost gets divided by N and melts into mist."},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "Leaving pure H of X two given X one as the true per-symbol entropy rate—and our empirical delta H locks right onto mutual information!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Which tells Nadia up front, down to the millibit, whether upgrading an order-zero codec to order-one context pays for its extra table memory."},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: unroll Theorem One's chain rule over all n characters from X_1 through X_n."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: because the chain is first-order Markov and stationary, every step from t equals two onward depends ONLY on its immediate predecessor—so every term equals H of X_2 given X_1!"},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Step three: divide by n and send n to infinity. One over n times H of X_1 vanishes, leaving H of X_2 given X_1."},
            {"step_index": 3, "speaker": "Theo Holloway", "emotion": "triumphant", "text": "Step four: by ergodicity, empirical H zero minus H one converges almost surely to H(X_1) minus H(X_2 given X_1)—exact mutual information!"},
        ],
    },
    # ==================== XM07 ====================
    {
        "id": "XM07-T1",
        "code": "XM07 · T1",
        "paper": "XM07",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 2,
        "label_short": "Gibbs' Inequality & Strict Identifiability",
        "title": "Gibbs' Inequality and Strict Identifiability",
        "formal_statement_latex": (
            r"For any strictly positive distributions $P, Q$ on $\{0,\dots,K-1\}$: "
            r"$D_{\text{KL}}(P \parallel Q) = \sum_{i=0}^{K-1} P_i \log_2 \frac{P_i}{Q_i} \ge 0$, "
            r"with equality $D_{\text{KL}}(P \parallel Q) = 0$ if and only if $P_i = Q_i$ for all $i$."
        ),
        "plain_summary": "Kullback–Leibler divergence is always non-negative and equals zero if and only if distributions P and Q match identically.",
        "deep_explanation": (
            "Gibbs' inequality is the workhorse powering nearly every non-negativity theorem in information theory and statistical learning. "
            "It guarantees that modeling reality $P$ with an outdated belief $Q$ can *never* yield a negative penalty — you can never get lucky and compress below true entropy by using the wrong codebook! "
            "Its proof rests on one elementary tangent line: $\\ln x \\le x - 1$ for $x > 0$ with unique contact at $x = 1$. "
            "In machine learning, this strict identifiability is why minimizing cross-entropy loss drives a model $Q_\\theta$ uniquely toward the true empirical distribution $P$."
        ),
        "proof_method": "Termwise tangent inequality $\\ln x \\le x - 1$ on $x_i = Q_i / P_i$",
        "proof_steps": [
            "Prove $\\ln x \\le x - 1$ for $x > 0$: $f(x) = x - 1 - \\ln x$ has $f'(x) = 1 - 1/x$, uniquely minimized at $x = 1$ where $f(1) = 0$.",
            "Negate KL divergence into natural logs: $-D_{\\text{KL}}(P \\parallel Q) = \\frac{1}{\\ln 2}\\sum_{i=0}^{K-1} P_i \\ln(Q_i / P_i)$.",
            "Apply $\\ln(Q_i/P_i) \\le Q_i/P_i - 1$ termwise: $-D_{\\text{KL}}(P \\parallel Q) \\le \\frac{1}{\\ln 2}\\sum P_i(Q_i/P_i - 1) = \\frac{1}{\\ln 2}(\\sum Q_i - \\sum P_i) = 0$.",
            "Multiply by $-1$ to get $D_{\\text{KL}}(P \\parallel Q) \\ge 0$. Because every $P_i > 0$, equality requires $Q_i/P_i = 1$ for all $i$, i.e. $P = Q$. ∎",
        ],
        "key_example": "Rescaled count vectors $p = (10, 30)$ and $q = (100, 300)$ induce identical distributions $P = Q = (0.25, 0.75)$, giving $D_{\\text{KL}} = 0$ identically.",
        "explanation_dialogue": [
            {"speaker": "Prof. Beatrix Halstead", "emotion": "awe", "text": "Isn't it astonishing, Theo? Half the edifice of information theory balances on one humble tangent line: x minus one resting gently on top of natural log of x!"},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "Plug Q sub i over P sub i right into that curve, watch the P's cancel out, and both probability sums equal one—one minus one is zero!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Zero! So KL divergence can never dip negative, and it hits zero if and only if your assumed model Q matches true reality P down to every last frequency."},
            {"speaker": "Theo Holloway", "emotion": "thoughtful", "text": "You literally cannot outsmart nature with a flawed map—either match reality or pay the toll."},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: inspect f of x equals x minus one minus natural log x. Its derivative vanishes solely at x equals one, proving natural log x never rises above x minus one."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: flip the sign of KL divergence so the fraction inside the log becomes Q sub i over P sub i."},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Step three: apply the tangent bound to every term—each P_i cancels its denominator, collapsing the sum to sum of Q minus sum of P, which is one minus one equals zero!"},
            {"step_index": 3, "speaker": "Master Gideon Crowe", "emotion": "triumphant", "text": "Step four: negate back and KL divergence is at least zero—and since every P_i is positive, equality demands Q_i over P_i equals one for every single symbol!"},
        ],
    },
    {
        "id": "XM07-T2",
        "code": "XM07 · T2",
        "paper": "XM07",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 3,
        "label_short": "Cross-Entropy & Mismatch Bit Penalty",
        "title": "Cross-Entropy Decomposition and Codebook Mismatch Penalty",
        "formal_statement_latex": (
            r"For positive distributions $P, Q$: $H(P, Q) = H(P) + D_{\text{KL}}(P \parallel Q) \ge H(P)$. "
            r"If a binary Shannon prefix code uses $\ell_i^Q = \lceil -\log_2 Q_i \rceil$ tuned to $Q$ on symbols from $P$, its expected length obeys "
            r"$H(P) + D_{\text{KL}}(P \parallel Q) \le \bar{L}(P, Q) < H(P) + D_{\text{KL}}(P \parallel Q) + 1$."
        ),
        "plain_summary": "Coding source P with a codebook trained for Q costs H(P) + D_KL(P ∥ Q) bits/symbol — KL divergence is your exact extra bit bill.",
        "deep_explanation": (
            "This theorem hands Kullback–Leibler divergence a vivid operational price tag! "
            "Suppose Nadia compresses today's telemetry stream ($P$) using a cached codebook trained on yesterday's statistics ($Q$). "
            "How many *extra* bits per symbol does that stale codebook waste? Not a vague estimate — *precisely* $D_{\\text{KL}}(P \\parallel Q)$ bits/symbol! "
            "Symbol-wise prefix codes add strictly under 1 bit of integer rounding (`XE08-T3`), while arithmetic and ANS coders over long blocks make $D_{\\text{KL}}(P \\parallel Q)$ the exact excess toll. "
            "That is why Zstandard and Brotli refresh a cached table whenever $N \\cdot D_{\\text{KL}}(P \\parallel Q)$ overtakes the header size."
        ),
        "proof_method": "Logarithm splitting + Gibbs' inequality (`XM07-T1`) + ceiling sandwich",
        "proof_steps": [
            "Split $\\log_2(P_i / Q_i) = \\log_2 P_i - \\log_2 Q_i$ inside the definition of $D_{\\text{KL}}(P \\parallel Q)$.",
            "Identify both sums: $D_{\\text{KL}}(P \\parallel Q) = \\sum P_i \\log_2 P_i - \\sum P_i \\log_2 Q_i = -H(P) + H(P, Q)$, proving $H(P, Q) = H(P) + D_{\\text{KL}}(P \\parallel Q)$.",
            "Invoke Gibbs' inequality (`XM07-T1`) to obtain $H(P, Q) \\ge H(P)$ with equality iff $P = Q$.",
            "For Shannon lengths $\\ell_i^Q = \\lceil -\\log_2 Q_i \\rceil$, Kraft holds ($\\sum 2^{-\\ell_i^Q} \\le \\sum Q_i = 1$) and $-\\log_2 Q_i \\le \\ell_i^Q < -\\log_2 Q_i + 1$.",
            "Multiply by $P_i > 0$ and sum over $i$ to sandwich $H(P, Q) \\le \\bar{L}(P, Q) < H(P, Q) + 1$. ∎",
        ],
        "key_example": "On a $10\\,000$-symbol block with a 400-bit header cost and $D_{\\text{KL}}(P \\parallel Q) = 0.15$ bits/symbol, transmitting a fresh table saves $1\\,500 - 400 = 1\\,100$ net bits!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Nadia, scholars throw KL divergence around like fairy dust, but when I'm actually weaving a bitstream, what does it COST me in cold hard bits?"},
            {"speaker": "Nadia Calder", "emotion": "excited", "text": "It IS your exact extra bit bill! Compress today's distribution P with yesterday's codebook Q, and your average length swells from H of P to H of P PLUS KL divergence!"},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "Whoa—so I just multiply block length N by KL divergence, compare it straight against the header cost of a fresh table, and know the EXACT second it pays off to re-transmit!"},
            {"speaker": "Nadia Calder", "emotion": "warm", "text": "Exactly! Pure information theory forged straight into a live engineering switch inside Zstandard and Brotli."},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: take the definition of KL divergence and cleave log two of P_i over Q_i into log two P_i minus log two Q_i."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "excited", "text": "Step two: the first sum is minus H of P, and the second sum is cross-entropy H of P comma Q—rearrange and cross-entropy equals entropy plus KL divergence!"},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Step three: Gibbs' inequality from Theorem One immediately ensures cross-entropy can never undercut true entropy H of P."},
            {"step_index": 3, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step four: build a Shannon prefix code tuned to Q using ceiling lengths—they satisfy Kraft and sit within one bit of minus log two Q_i."},
            {"step_index": 4, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step five: average against true frequencies P_i and expected length lands cleanly between H(P) + D_KL and H(P) + D_KL + 1!"},
        ],
    },
    {
        "id": "XM07-T3",
        "code": "XM07 · T3",
        "paper": "XM07",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 3,
        "label_short": "Scale Invariance, Asymmetry & Convexity",
        "title": "Scale Invariance, Asymmetry, and Joint Convexity",
        "formal_statement_latex": (
            r"Under $p_i, q_i \ge 1$: (1) $H(P, Q)$ and $D_{\text{KL}}(P \parallel Q)$ are finite and invariant under $(p, q) \mapsto (\alpha p, \beta q)$; "
            r"(2) $D_{\text{KL}}(P \parallel Q) \neq D_{\text{KL}}(Q \parallel P)$ in general (not a metric); "
            r"(3) $D_{\text{KL}}(\bar{P} \parallel \bar{Q}) \le \lambda D_{\text{KL}}(P^{(1)} \parallel Q^{(1)}) + (1-\lambda) D_{\text{KL}}(P^{(2)} \parallel Q^{(2)})$ (joint convexity)."
        ),
        "plain_summary": "KL divergence is NOT a symmetric metric distance, yet it is scale-invariant and jointly convex in (P, Q) by the log-sum inequality.",
        "deep_explanation": (
            "Calling KL divergence a 'distance' is a classic slip of the tongue — Theorem 3 disproves metric symmetry with a two-symbol counterexample: "
            "for $P = (1/2, 1/2)$ and $Q = (3/4, 1/4)$, $D_{\\text{KL}}(P \\parallel Q) \\approx 0.2075$ bits whereas $D_{\\text{KL}}(Q \\parallel P) \\approx 0.1887$ bits! "
            "Direction matters deeply because assigning tiny model probability $Q_i$ to a frequent event $P_i$ explodes its codeword length. "
            "Yet joint convexity in $(P, Q)$ via the log-sum inequality is a gift to optimization: mixing two model-data pairs can never worsen divergence beyond their weighted average."
        ),
        "proof_method": "Rescaling algebra + 2-symbol asymmetry witness + log-sum inequality",
        "proof_steps": [
            "Scale invariance: mapping $p_i \\mapsto \\alpha p_i$ scales $S_P \\mapsto \\alpha S_P$, leaving normalized $P_i$ (and $Q_i$) invariant; $q_i \\ge 1$ keeps $Q_i > 0$ so $\\log_2(P_i/Q_i)$ stays finite.",
            "Asymmetry counterexample ($K=2$): set $P=(1/2, 1/2)$ and $Q=(3/4, 1/4)$. Direct calculation gives $D_{\\text{KL}}(P \\parallel Q) = 1 - \\frac{1}{2}\\log_2 3 \\approx 0.2075$ vs $D_{\\text{KL}}(Q \\parallel P) = \\frac{3}{4}\\log_2 3 - 1 \\approx 0.1887$.",
            "Setup for joint convexity: for $\\lambda \\in [0, 1]$, define $\\bar{P} = \\lambda P^{(1)} + (1-\\lambda)P^{(2)}$ and $\\bar{Q} = \\lambda Q^{(1)} + (1-\\lambda)Q^{(2)}$.",
            "Apply the log-sum inequality $(a_1 + a_2)\\log_2\\frac{a_1+a_2}{b_1+b_2} \\le a_1\\log_2\\frac{a_1}{b_1} + a_2\\log_2\\frac{a_2}{b_2}$ to $a_1=\\lambda P_i^{(1)}, a_2=(1-\\lambda)P_i^{(2)}, b_1=\\lambda Q_i^{(1)}, b_2=(1-\\lambda)Q_i^{(2)}$.",
            "Sum over $i = 0, \\dots, K-1$ to yield $D_{\\text{KL}}(\\bar{P} \\parallel \\bar{Q}) \\le \\lambda D_1 + (1-\\lambda) D_2$. ∎",
        ],
        "key_example": "$P=(0.5, 0.5)$ vs $Q=(0.75, 0.25)$: $D_{\\text{KL}}(P \\parallel Q) \\approx 0.2075$ bits $\\neq$ $D_{\\text{KL}}(Q \\parallel P) \\approx 0.1887$ bits!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "skeptical", "text": "Beatrix, if I swap P and Q inside KL divergence, doesn't the distance between two bells stay the same?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "playful", "text": "Watch your tongue around the Archive elders—never call it a metric distance! Toss a fair coin P beside a three-quarter biased coin Q."},
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Let's tally it up... coding the fair coin with the biased codebook wastes point two zero seven five bits, while going the other way only wastes point one eight eight seven!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Strictly asymmetric! Underestimating a common event hurts far worse than the reverse. Yet the log-sum inequality still grants us joint convexity—so optimization bowls stay beautifully smooth!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: multiply histogram p by any positive constant alpha and both numerator and sum scale together, canceling cleanly—and positive counts prevent division by zero."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "playful", "text": "Step two: test P equals half-half against Q equals three-quarters and one-quarter. Two lines of arithmetic prove point two zero seven five does not equal point one eight eight seven!"},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step three: now blend two distribution pairs with weight lambda to form P-bar and Q-bar."},
            {"step_index": 3, "speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Step four: drop the log-sum inequality onto every individual symbol slot—separating the blended log ratio into lambda times the first plus one minus lambda times the second!"},
            {"step_index": 4, "speaker": "Master Gideon Crowe", "emotion": "triumphant", "text": "Step five: sum across all K symbols and joint convexity falls straight into our lap!"},
        ],
    },
    # ==================== V16 ====================
    {
        "id": "V16-T1",
        "code": "V16 · T1",
        "paper": "V16",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Hard",
        "layer": 4,
        "label_short": "PPM-C Probability Mass Conservation",
        "title": "Probability Mass Conservation Across the Fallback Chain",
        "formal_statement_latex": (
            r"At position $i$, let $P_{\text{PPM}}(x \mid S[0..i-1])$ be the product of escape probabilities times final match probability across orders $K \to \dots \to -1$. "
            r"Then (1) every active order $d \ge 0$ sums to $1$; (2) at order $-1$, $|E| \le 25$ so $26 - |E| \ge 1$; "
            r"(3) $\sum_{x \in \Sigma} P_{\text{PPM}}(x \mid S[0..i-1]) \le 1$, with exact equality $1$ whenever $|A_0(\varepsilon)| < 26$."
        ),
        "plain_summary": "Even across multi-order escapes and full exclusion, PPM-C's composite distribution sums to ≤ 1 (exact 1 until all 26 letters appear), ensuring Kraft-valid arithmetic coding.",
        "deep_explanation": (
            "Prediction by Partial Matching (PPM) resolves the classic Markov bias–variance dilemma: long order-4 contexts predict text sharply, yet frequently meet unseen continuations. "
            "Whenever a symbol hasn't appeared in the current context, PPM emits an *escape* event and cascades down to shorter orders $K-1, \\dots, 0$ and finally uniform order $-1$. "
            "For a lossless arithmetic coder to decode this chain, total probability across all 26 letters must never exceed 1. "
            "Theorem 1 proves exact conservation by backward induction — and reveals a subtle edge regime: once all 26 letters have been seen ($|A_0(\\varepsilon)| = 26$), order $-1$ becomes empty, leaving a tiny unused escape tail so the sum drops strictly below 1 while remaining 100% Kraft-valid!"
        ),
        "proof_method": "Backward induction over active orders with disjoint symbol sets $U_{d_j}$",
        "proof_steps": [
            "Local conservation at each active order $d \\ge 0$ ($u_d > 0$): $\\sum_{x \\in U_d} \\frac{c_d(x|w)}{t_d + u_d} + \\frac{u_d}{t_d + u_d} = \\frac{t_d + u_d}{t_d + u_d} = 1$.",
            "Order $-1$ safety: exclusion set $E$ only collects symbols from orders where $s_i \\notin U_d$, so $s_i \\notin E$ inductively; reaching order $-1$ guarantees $s_i \\in \\Sigma \\setminus E$ and $26 - |E| \\ge 1$.",
            "Order active levels $d_1 > \\dots > d_r \\ge 0$ with disjoint $U_{d_j}$ and residual $U_{-1} = \\Sigma \\setminus \\bigcup U_{d_j}$; let $Q_j(x)$ be conditional probability from step $j$ onward.",
            "When $|A_0(\\varepsilon)| < 26$, $U_{-1} \\neq \\emptyset$ sums to $1$ at order $-1$; backward induction for $j = r, \\dots, 1$ yields $\\sum_{x \\notin E_j} Q_j(x) = \\frac{t_d}{t_d+u_d} + \\frac{u_d}{t_d+u_d} \\cdot 1 = 1$.",
            "When $|A_0(\\varepsilon)| = 26$, $U_{-1} = \\emptyset$ gives base sum $0$, yielding $\\sum_{x \\in \\Sigma} P_{\\text{PPM}}(x) = 1 - \\prod_{j=1}^r \\frac{u_{d_j}}{t_{d_j}+u_{d_j}} < 1$. Both regimes satisfy Kraft validity. ∎",
        ],
        "key_example": "When `'q'` appears for the very first time, PPM-C cascades from $d=K$ down to $d=-1$ and emits $(1, 26 - |E|)$, closing total probability mass to exactly $1.0$.",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Nadia, PPM-C tumbles through five stacked context orders PLUS an order-minus-one trapdoor! How do we know all those chained fractions don't overflow probability one?"},
            {"speaker": "Nadia Calder", "emotion": "excited", "text": "Because every escape event acts like a sealed trapdoor handing its EXACT unused probability down to the floor below!"},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "Wait—at every level, matched symbols plus the escape fraction add up to exactly one! So climbing back UP from the cellar by induction keeps total mass nailed to one!"},
            {"speaker": "Nadia Calder", "emotion": "warm", "text": "Right up until all twenty-six letters have visited the vault—after that the cellar is empty, so the sum dips gently below one, still completely Kraft-safe for arithmetic coding!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step one: check any single active level d. Matched symbols sum to t_d over t_d plus u_d, and the escape event gets u_d over t_d plus u_d—summing identically to one."},
            {"step_index": 1, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step two: verify the basement never divides by zero. Because E only collects letters we already ruled out, the true next letter can never be inside E—so twenty-six minus size of E is at least one!"},
            {"step_index": 2, "speaker": "Nadia Calder", "emotion": "curious", "text": "Step three: line up the active orders from highest to lowest—thanks to exclusion, their candidate sets U_{d_j} are completely disjoint!"},
            {"step_index": 3, "speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Step four: when unseen letters still exist, the order-minus-one floor sums to one, and backward induction lifts that exact sum of one straight back up to the top!"},
            {"step_index": 4, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step five: once all twenty-six letters have appeared, the basement sum is zero, leaving one minus the product of escape fractions—strictly under one and still Kraft-valid!"},
        ],
    },
    {
        "id": "V16-T2",
        "code": "V16 · T2",
        "paper": "V16",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Hard",
        "layer": 4,
        "label_short": "Strict Dominance of Full Exclusion",
        "title": "Strict Coding Dominance of Full Exclusion",
        "formal_statement_latex": (
            r"Whenever a backed-off order $d \ge 0$ has $A_d(w) \cap E \neq \emptyset$, full exclusion strictly lowers bit cost for every matched $x \in U_d$, and lowers order $-1$ cost whenever $|E| \ge 1$: "
            r"$\frac{c_d(x \mid w)}{t_d + u_d} > \frac{c_d(x \mid w)}{t_d^{\text{raw}} + u_d^{\text{raw}}}$ and $\frac{1}{26 - |E|} > \frac{1}{26}$."
        ),
        "plain_summary": "Once a higher context emits an escape, both encoder and decoder know its symbols cannot follow — erasing them from lower denominators strictly slashes bit cost.",
        "deep_explanation": (
            "Full exclusion is the secret sauce behind 7-Zip PPMd and RAR's dominance on text and source code. "
            "Think from the decoder's chair: if the 3-letter suffix `'the'` previously preceded `' '` and `'n'`, and order 3 emits an *escape*, then the decoder *already knows with 100% certainty* that the upcoming character is neither `' '` nor `'n'`! "
            "Leaving probability mass allocated to impossible letters at orders 2, 1, 0, and $-1$ throws bits straight out the window. "
            "Theorem 2 proves that stripping any non-empty overlap $X_d = A_d(w) \\cap E$ shrinks the denominator by at least 2, strictly boosting every surviving symbol's probability!"
        ),
        "proof_method": "Partitioning $A_d(w) = U_d \\sqcup X_d$ & strict denominator reduction",
        "proof_steps": [
            "Partition active symbols at order $d$ into unexcluded $U_d = A_d(w) \\setminus E$ and excluded $X_d = A_d(w) \\cap E$, with $u_{\\text{ex}} = |X_d|$ and $t_{\\text{ex}} = \\sum_{y \\in X_d} c_d(y \\mid w)$.",
            "Since every symbol in $X_d$ occurred at least once, $X_d \\neq \\emptyset$ guarantees $t_{\\text{ex}} \\ge u_{\\text{ex}} \\ge 1$.",
            "Therefore the raw denominator satisfies $t_d^{\\text{raw}} + u_d^{\\text{raw}} = (t_d + u_d) + (t_{\\text{ex}} + u_{\\text{ex}}) \\ge t_d + u_d + 2 > t_d + u_d$.",
            "Dividing identical positive numerator $c_d(x \\mid w)$ by a strictly smaller denominator raises probability and strictly reduces bit cost $-\\log_2 P$.",
            "At order $-1$, $|E| \\ge 1$ directly saves $\\log_2(26 / (26 - |E|)) > 0$ bits per unseen letter. ∎",
        ],
        "key_example": "If 20 letters are already ruled out before order $-1$, a brand-new letter costs only $\\log_2 6 \\approx 2.58$ bits instead of $\\log_2 26 \\approx 4.70$ bits — saving over 2.1 bits on one character!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Nadia, tracking a whole exclusion mask across every fallback step sounds like extra clockwork. Does full exclusion really earn its keep?"},
            {"speaker": "Nadia Calder", "emotion": "excited", "text": "Every single bit! Put yourself in the decoder's boots: if order three says 'escape' after seeing 't-h-e', the decoder ALREADY knows the next character isn't space or 'n'!"},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "So keeping space and 'n' on the lower-order ledger is literally paying rent for ghosts that CANNOT show up!"},
            {"speaker": "Nadia Calder", "emotion": "triumphant", "text": "Throw those ghosts off the denominator! Every single excluded letter knocks at least two off the bottom—strictly shrinking bit cost all the way down to order minus one!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step one: slice the active symbols at order d into two disjoint piles—unexcluded candidates U_d and already-ruled-out ghosts X_d."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: since every ruled-out letter appeared at least once, a non-empty ghost pile carries at least one distinct symbol and at least one count!"},
            {"step_index": 2, "speaker": "Nadia Calder", "emotion": "excited", "text": "Step three: that means the raw unexcluded denominator exceeds our filtered denominator by at least TWO!"},
            {"step_index": 3, "speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Step four: same positive numerator over a strictly smaller denominator means strictly higher probability—and therefore strictly fewer bits emitted for every matched symbol."},
            {"step_index": 4, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step five: and at order minus one, dropping E impossible letters saves log two of twenty-six over twenty-six minus E bits immediately!"},
        ],
    },
    {
        "id": "V16-T3",
        "code": "V16 · T3",
        "paper": "V16",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Hard",
        "layer": 4,
        "label_short": "Collision-Free 5-Bit Packing & Bounds",
        "title": "Collision-Free Packing and Complexity Bounds",
        "formal_statement_latex": (
            r"With $x_i = s_i - \text{'a'} \in [0, 25]$, the 20-bit rolling integer $\mathrm{rh}_i = ((\mathrm{rh}_{i-1} \ll 5) \mid x_i) \mathbin{\&} \text{0xFFFFF}$ injectively encodes every order-4 context. "
            r"Over length $N$, order $-1$ runs at most $\min(N, 26)$ times, total escapes obey $E_{\text{tot}} \le KN + \min(N, 26)$, and dual-branch bitmask exclusion runs in $O(NK|\Sigma|)$ worst case ($O(NK)$ fast path)."
        ),
        "plain_summary": "A 20-bit rolling shift encodes order-4 contexts without string allocations or collisions, and dual-branch bitmask scanning visits at most 13 bits in the worst case.",
        "deep_explanation": (
            "Naive PPM engines that hash Python strings and loop over all 26 letters crawl on large text. "
            "Theorem 3 establishes three sharp structural guarantees powering `V16_solution.{py,rs}`: "
            "(1) Since 26 letters fit cleanly in 5 bits ($26 < 32$), every 4-character suffix packs injectively into one 20-bit integer with zero collisions. "
            "(2) After any letter's first arrival, full update pins it in $A_0(\\varepsilon)$ forever — capping order $-1$ calls at $\\min(N, 26)$ no matter how huge the file! "
            "(3) Caching `(mask, u_tot, t_tot)` lets each node scan whichever is smaller — active unexcluded bits or excluded bits — guaranteeing at most $\\lfloor 26/2 \\rfloor = 13$ bit steps!"
        ),
        "proof_method": "Base-32 injective packing + permanent order-0 residency + complement bitmask duality",
        "proof_steps": [
            "Injectivity: since $0 \\le x_i \\le 25 < 2^5$, the four 5-bit fields of $\\mathrm{rh}_i = \\sum_{j=0}^3 x_{i-j} 2^{5j}$ never overlap, eliminating collisions on both $\\Sigma^3$ and $\\Sigma^4$.",
            "Order $-1$ cap: after any letter's first appearance, full update keeps it in $A_0(\\varepsilon)$ permanently; every repeat matches at $d \\ge 0$, bounding order $-1$ calls by $\\min(N, 26)$.",
            "Escape ceiling: first-time letters escape at most $K+1$ orders and repeats at most $K$, giving $E_{\\text{tot}} \\le KN + \\min(N, 26)$.",
            "Dual-branch bitmask scan: when `excluded == 0`, read $(u_d, t_d)$ in $O(1)$; otherwise scan $\\min(|U_d|, |A_d \\cap E|) \\le 13$ set bits via lowest-set-bit operations. ∎",
        ],
        "key_example": "If 24 of 26 letters are active and just 2 are excluded, subtracting those 2 excluded counts from `t_tot` takes 2 steps instead of summing 24!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Nadia, how does your bitmask engine slice PPM exclusion scans in half without losing a single count?"},
            {"speaker": "Nadia Calder", "emotion": "excited", "text": "Two tricks bolted together! First, twenty-six letters fit inside five bits—so a four-letter context packs cleanly into one twenty-bit rolling integer. Zero string hashing, zero collisions!"},
            {"speaker": "Theo Holloway", "emotion": "playful", "text": "And second, every node caches its total count and twenty-six-bit mask—so if twenty-four letters are active and only two are excluded, you subtract the TWO excluded letters instead of adding twenty-four!"},
            {"speaker": "Nadia Calder", "emotion": "triumphant", "text": "Never more than thirteen bit steps in the worst case, O of one on the fast path, and order minus one can only fire twenty-six times in the entire manuscript!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step one: because each letter index lives between zero and twenty-five—strictly below thirty-two—four five-bit lanes never bleed into one another, making the twenty-bit integer strictly injective."},
            {"step_index": 1, "speaker": "Master Gideon Crowe", "emotion": "warm", "text": "Step two: once any letter shows its face, full update locks it into order zero forever. Every repeat is caught at order zero or higher, capping order minus one at twenty-six."},
            {"step_index": 2, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step three: count total escapes—up to K plus one for each first-timer and at most K for repeats, locking E_tot beneath K N plus min of N and twenty-six."},
            {"step_index": 3, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step four: comparing the popcounts of available bits versus excluded bits guarantees the smaller branch holds at most thirteen set bits—O of K fast path when excluded is zero!"},
        ],
    },
    # ==================== XH07 ====================
    {
        "id": "XH07-T1",
        "code": "XH07 · T1",
        "paper": "XH07",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Hard",
        "layer": 3,
        "label_short": "KT Order-Invariance & ½ log₂ n + 1 Bound",
        "title": "Order-Invariance and Krichevsky–Trofimov Redundancy",
        "formal_statement_latex": (
            r"$P_e(a, b) = \frac{\Gamma(a+1/2)\Gamma(b+1/2)}{\pi \Gamma(a+b+1)}$ depends solely on final counts $(a, b)$. "
            r"For all $a, b \ge 0$ with $n = a+b \ge 1$ and every $\theta \in [0, 1]$: "
            r"$P_e(a, b) \ge \frac{1}{2\sqrt{n}} (1-\theta)^a \theta^b$, yielding $-\log_2\!\left(\frac{P_e(a,b)}{(1-\theta)^a \theta^b}\right) \le \frac{1}{2} \log_2 n + 1$."
        ),
        "plain_summary": "The Krichevsky–Trofimov estimator depends only on final counts (a, b) regardless of bit order, paying at most ½ log₂ n + 1 extra bits against any unknown bias θ.",
        "deep_explanation": (
            "How do you compress a stream of zeros and ones when the true bias $\\theta$ is completely unknown beforehand? "
            "Krichevsky and Trofimov (1981) discovered the half-count rule — adding $1/2$ to both numerator and denominator (the Jeffreys $\\mathrm{Beta}(1/2, 1/2)$ prior). "
            "Two extraordinary properties emerge immediately: "
            "(1) **Order-invariance**: multiplying updates in any arrival order collapses to one closed-form Gamma ratio depending solely on $(a, b)$ — which powers $O(N)$ offline leaf counting in `XH07-C1`! "
            "(2) **Minimax-optimal universal redundancy**: learning $\\theta$ from scratch costs at most $\\frac{1}{2}\\log_2 n + 1$ total bits — matching Rissanen's unbeatable $\\frac{1}{2}\\log_2 n$ parameter limit!"
        ),
        "proof_method": "Gamma product commutativity + induction on $n$ via $(x + \\frac12)\\ln\\frac{x}{x+1} < -1$",
        "proof_steps": [
            "Closed form: multiplying (1) across any permutation of $a$ zeros and $b$ ones produces $(a+b)!$ in the denominator and $\\prod_{i=0}^{a-1}(i+\\frac12)\\prod_{j=0}^{b-1}(j+\\frac12) = \\Gamma(a+\\frac12)\\Gamma(b+\\frac12)/\\pi$ in the numerator.",
            "Base case ($n=1$): $P_e(1,0) = P_e(0,1) = \\frac{1}{2} = \\frac{1}{2\\sqrt{1}}(1)^1(0)^0$.",
            "Reduce the induction step $a \\to a+1$: multiplying by $(a+\\frac12)/(n+1)$ and canceling common factors reduces the claim to $g(a) = \\frac{a+1/2}{a+1}(\\frac{a}{a+1})^a \\ge (\\frac{n}{n+1})^{n+1/2} = h(n)$.",
            "Power-series barrier: setting $u = \\frac{1}{2x+1} \\in (0,1)$ yields $(x+\\frac12)\\ln\\frac{x}{x+1} = -\\sum_{m=0}^\\infty \\frac{u^{2m}}{2m+1} < -1$, forcing $h(n) < e^{-1}$ and $(\\ln g(a))' < 0$, so $g(a) > \\lim_{a\\to\\infty} g(a) = e^{-1} > h(n)$.",
            "Maximize $(1-\\theta)^a\\theta^b$ at $\\theta = b/n$ and take $-\\log_2$ to obtain universal redundancy $\\le \\frac{1}{2}\\log_2 n + 1$. ∎",
        ],
        "key_example": "Over $n = 1\\,024$ bits, KT pays at most $\\frac{1}{2}\\log_2(1024) + 1 = 6$ total extra bits to learn an arbitrary hidden bias $\\theta \\in [0, 1]$!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Beatrix, why did Krichevsky and Trofimov add ONE-HALF to their zero and one counts instead of adding a clean whole number like one?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Because one-half is the Jeffreys prior—the exact minimax balancing point! Adding one penalizes extreme coins near zero or one, whereas one-half keeps your regret uniformly tiny against EVERY possible bias theta!"},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "And because multiplication doesn't care what order bits arrive in, the entire probability collapses into a single closed-form Gamma formula of final counts a and b!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Over a thousand bits, learning an unknown bias from thin air costs at most six extra bits total—right on top of Rissanen's theoretical limit!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: multiply the sequential half-count fractions in ANY order of a zeros and b ones. The denominators multiply to a plus b factorial, and the numerators assemble Gamma of a plus half times Gamma of b plus half over pi!"},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "warm", "text": "Step two: anchor the induction at n equals one—both P_e(1,0) and P_e(0,1) equal one-half, matching one over two root one on the nose!"},
            {"step_index": 2, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step three: increment a by one and cancel shared terms—the entire induction step boils down to showing g(a) stays at or above h(n)."},
            {"step_index": 3, "speaker": "Prof. Beatrix Halstead", "emotion": "awe", "text": "Step four—pure analytical beauty! Substitute u equals one over two x plus one to expand the log into an all-negative power series strictly below minus one. That fences h(n) strictly BELOW one over e, while g(a) decreases strictly ABOVE one over e!"},
            {"step_index": 4, "speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Step five: since b over n maximizes the Bernoulli likelihood, take minus log base two and out drops the universal half log two n plus one bound!"},
        ],
    },
    {
        "id": "XH07-T2",
        "code": "XH07 · T2",
        "paper": "XH07",
        "series": "Entropy",
        "kind": "theorem",
        "difficulty": "Hard",
        "layer": 4,
        "label_short": "Willems–Shtarkov–Tjalkens CTW Bound",
        "title": "Willems–Shtarkov–Tjalkens Universal Redundancy Bound",
        "formal_statement_latex": (
            r"$P_w^\lambda = \sum_{\mathcal{S} \in \mathcal{C}_D} 2^{-\Gamma_D(\mathcal{S})} \prod_{s \in \mathcal{S}} P_e(a_s, b_s)$ with $\Gamma_D(\mathcal{S}) = 2|\mathcal{S}| - 1 - |\mathcal{S}_D|$ and $\sum 2^{-\Gamma_D(\mathcal{S})} = 1$. "
            r"Hence for every tree source $(\mathcal{S}^*, \Theta^*)$ with $k$ visited leaves: "
            r"$-\log_2 P_w^\lambda(S) \le -\log_2 P_{\mathcal{S}^*,\Theta^*}(S) + \Gamma_D(\mathcal{S}^*) + \frac{k}{2}\log_2\frac{N}{k} + k$."
        ),
        "plain_summary": "CTW's simple ½–½ recursive blend computes an exact Bayesian mixture over ~1.5028^(2^D) suffix trees in linear time, achieving Rissanen-optimal universal redundancy.",
        "deep_explanation": (
            "Perhaps the most breathtaking theorem in the entire Entropy collection! "
            "At depth $D = 10$, how many distinct proper binary suffix trees exist? Roughly $1.5028^{1024} \\approx 10^{181}$ — vastly more than the number of atoms in the observable universe! "
            "Yet Willems, Shtarkov, and Tjalkens proved that the humble two-term recursion $P_w^s = \\frac{1}{2} P_e(a_s, b_s) + \\frac{1}{2} P_w^{0s} P_w^{1s}$ computes the *exact* weighted Bayesian sum over every single one of those $10^{181}$ models simultaneously on just $2\\,047$ nodes! "
            "Consequently, CTW competes directly against the unknown true tree source $\\mathcal{S}^*$, paying only its tree description length $\\Gamma_D(\\mathcal{S}^*)$ plus $\\frac{k}{2}\\log_2(N/k) + k$ bits for its $k$ unknown leaf parameters."
        ),
        "proof_method": "Tree-height induction + positive-term drop + KT bound (`XH07-T1`) + Jensen's inequality",
        "proof_steps": [
            "Induct on node height $h = D - \\text{depth}(s)$: at $h=0$ only the single leaf $\\{s\\}$ exists with $\\Gamma_0 = 0$ and $P_w^s = P_e(a_s, b_s)$.",
            "For $h \\ge 1$, every proper tree at $s$ is either $\\{s\\}$ ($\\Gamma_h = 1$) or a split $(\\mathcal{S}_0, \\mathcal{S}_1)$ with $\\Gamma_h = 1 + \\Gamma_{h-1}(\\mathcal{S}_0) + \\Gamma_{h-1}(\\mathcal{S}_1)$; substituting into $P_w^s = \\frac12 P_e + \\frac12 P_w^{0s} P_w^{1s}$ expands to the exact weighted sum (and setting $P_e \\equiv 1$ gives $\\sum 2^{-\\Gamma_D} = 1$).",
            "Drop every positive term except the true tree $\\mathcal{S}^*$: $P_w^\\lambda \\ge 2^{-\\Gamma_D(\\mathcal{S}^*)} \\prod_{s \\in \\mathcal{S}^*} P_e(a_s, b_s)$.",
            "Unvisited leaves have $P_e(0,0) = 1$; applying `XH07-T1` to the $k$ visited leaves ($\\sum n_s = N$) bounds redundancy by $\\Gamma_D(\\mathcal{S}^*) + \\sum_{n_s \\ge 1}(\\frac12 \\log_2 n_s + 1)$.",
            "Apply Jensen's inequality to concave $\\log_2$ across the $k$ visited leaves: $\\sum \\frac12 \\log_2 n_s \\le \\frac{k}{2}\\log_2(N/k)$, completing the universal bound. ∎",
        ],
        "key_example": "At depth $D = 10$, CTW averages exactly over $\\approx 10^{181}$ variable-order Markov trees in under 20 ms in Rust!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "Stop the clocktower, Beatrix! At depth ten there are ten to the one hundred eighty-one possible context trees—more than atoms in the cosmos! How can a tiny two-thousand-node tree average over ALL of them exactly?!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "By the sheer magic of the distributive law! At every junction you blend half stop-here with half split-below—and algebraically expanding that product summons every single tree weighted by two to the minus its topology cost!"},
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "And then to prove how well it beats the true hidden tree source S star, you literally discard all ten-to-the-one-eighty-one OTHER trees in the sum?!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Throw every other positive term overboard, apply Krichevsky–Trofimov at each leaf, squeeze with Jensen's inequality—and you match Rissanen's minimax-optimal universal bound in linear time!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: induct upward on height h from the bottom leaves. At height zero there's only one tree—the leaf itself—with cost zero and probability P_e."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "excited", "text": "Step two: at height h, any proper tree either stops right here—costing one bit, factor one-half—or splits into two subtrees whose costs add up plus one! Distributing the half-and-half sum generates ALL proper trees identically!"},
            {"step_index": 2, "speaker": "Master Gideon Crowe", "emotion": "playful", "text": "Step three: now the boldest inequality in the book! Every term in that astronomical sum is positive—so drop all ten-to-the-one-eighty-one rivals and keep ONLY the true secret tree S star!"},
            {"step_index": 3, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step four: empty leaves contribute factor one, while Theorem One bounds each of the k visited leaves by half log two n_s plus one extra bit."},
            {"step_index": 4, "speaker": "Theo Holloway", "emotion": "triumphant", "text": "Step five: since log base two is concave, Jensen's inequality merges all k leaf logs into k over two times log two of N over k—proving universal optimality!"},
        ],
    },
    {
        "id": "XH07-C1",
        "code": "XH07 · C1",
        "paper": "XH07",
        "series": "Entropy",
        "kind": "corollary",
        "difficulty": "Hard",
        "layer": 4,
        "label_short": "Offline O(N+2ᴰ) & Log-Domain Stability",
        "title": "Offline O(N + 2^D) Equivalence and Log-Domain Stability",
        "formal_statement_latex": (
            r"Leaf counting in $O(N)$ via a rolling bit shift followed by a bottom-up `logaddexp` sweep computes $\ln P_w^\lambda$ identically to $O(ND)$ online updates in $O(N + 2^D)$ time, "
            r"while preventing `binary64` underflow ($P_w^\lambda$ reaches $2^{-8192} \ll 2^{-1074}$)."
        ),
        "plain_summary": "KT order-invariance replaces O(ND) tree walks with O(N) leaf counting + O(2ᴰ) bottom-up logaddexp, preventing binary64 underflow below 2⁻¹⁰⁷⁴.",
        "deep_explanation": (
            "Implementing CTW directly in linear floating-point probabilities fails catastrophically after roughly a thousand bits! "
            "The smallest positive subnormal IEEE 754 `binary64` number is $2^{-1074}$, whereas an 8,192-bit message has root probability near $2^{-8192}$ — flushing straight to `0.0` (`-inf` in log). "
            "Combining KT order-invariance (`XH07-T1`, allowing $O(N)$ leaf-only tallying followed by bottom-up parent count summation) with shifted `logaddexp` both slashes runtime from $O(ND)$ to $O(N + 2^D)$ and keeps every exponent safely finite!"
        ),
        "proof_method": "KT order-invariance (`XH07-T1`) + max-shifted `logaddexp` identity",
        "proof_steps": [
            "By `XH07-T1`, $P_e(a_u, b_u)$ depends strictly on final counts; because every bit visits a unique leaf path, internal counts satisfy $a_u = a_{2u} + a_{2u+1}$ and $b_u = b_{2u} + b_{2u+1}$.",
            "Hence an $O(N)$ rolling bit-shift leaf tally followed by an $O(2^D)$ bottom-up sweep yields identical counts and identical $\\ln P_w^\\lambda$ to $O(ND)$ online path updates.",
            "Set $M = \\max(x, y)$ and $m = \\min(x, y)$: then $\\ln(\\frac12 e^x + \\frac12 e^y) = \\ln\\frac12 + M + \\ln(1 + e^{m-M})$.",
            "Since $m - M \\le 0$, $e^{m-M} \\in (0, 1]$ never overflows or underflows away the dominant exponent $M$ even when $P_w^\\lambda \\sim 2^{-8192} \\ll 2^{-1074}$. ∎",
        ],
        "key_example": "On 8,192 random bits, $P_w^\\lambda \\approx 2^{-8192}$ is $2^{7118}$ times smaller than the tiniest positive `f64`, yet in log space it is simply the ordinary number $-5678.2$!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "urgent", "text": "Master Gideon, emergency in the workshop! I wired the CTW mixture directly in sixty-four-bit floats, and right past eleven hundred bits the root probability flatlined to zero!"},
            {"speaker": "Master Gideon Crowe", "emotion": "warm", "text": "Ah, binary sixty-four underflow claims another victim! Its tiniest subnormal speck is two to the minus one thousand seventy-four, while an eight-thousand-bit message lives down at two to the minus eight thousand!"},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "So working in natural logs with log-add-exp keeps the exponent hovering peacefully around minus five thousand—and thanks to KT order-invariance we don't even walk up the tree on every bit!"},
            {"speaker": "Master Gideon Crowe", "emotion": "triumphant", "text": "Count leaves in O of N with a rolling shift, sweep upward once in O of two to the D with log-add-exp, and you match online CTW bit-for-bit without a whisper of underflow!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: recall Theorem One—KT probabilities care only about final counts, and each parent's counts equal the sum of its two children's counts."},
            {"step_index": 1, "speaker": "Nadia Calder", "emotion": "excited", "text": "Step two: therefore shifting a rolling context mask to tally only the leaves in O of N, then aggregating upward in O of two to the D, produces the exact same tree statistics as O of N D online updates!"},
            {"step_index": 2, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step three: pull the larger log M out of natural log of half e to the x plus half e to the y, leaving log of half plus M plus log of one plus e to the m minus M."},
            {"step_index": 3, "speaker": "Theo Holloway", "emotion": "triumphant", "text": "Step four: because m minus M is never positive, e to the m minus M sits gently between zero and one—keeping exponents finite even at two to the minus eight thousand!"},
        ],
    },
]
