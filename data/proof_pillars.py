"""10 cross-paper Proof Pillar nodes, 91 English directed dependency edges, and 4 guided tours."""

from __future__ import annotations

PROOF_PILLARS: list[dict] = [
    {
        "id": "PRF-LOG-INEQ",
        "code": "PROOF · 01",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Medium",
        "layer": 0,
        "label_short": "Proof: ln(u) ≤ u − 1 (Gibbs Engine)",
        "title": "Proof Pillar: Fundamental Log Inequality (ln u ≤ u − 1)",
        "formal_statement_latex": (
            r"For all $u > 0$: $\ln u \le u - 1$, with strict equality if and only if $u = 1$. "
            r"Equivalently, $\log_2 u \le \frac{u - 1}{\ln 2}$."
        ),
        "plain_summary": "A single tangent line touching ln(u) at u = 1 powers the proofs of Shannon's lower bound, Gibbs' inequality, conditional entropy reduction, and KL mismatch!",
        "deep_explanation": (
            "Zoom out over the entire Entropy & Huffman map and one astonishing fact leaps off the canvas: "
            "four landmark theorems — Shannon's source coding bound (`M18-T3`), Gibbs' inequality (`XM07-T1`), conditioning reduces entropy (`XM06-T1`), and prefix-code mismatch excess (`XE09-T2`) — "
            "all run on *the exact same one-line calculus engine*: $\\ln u \\le u - 1$! "
            "The moment you plug a probability ratio $u_i = q_i / p_i$ inside $\\sum p_i \\ln u_i$, every $p_i$ cancels cleanly and the entire sum collapses to $\\sum q_i - \\sum p_i = 1 - 1 = 0$!"
        ),
        "proof_method": "First-derivative global minimum of $f(u) = u - 1 - \\ln u$",
        "proof_steps": [
            "Define $f(u) = u - 1 - \\ln u$ for $u \\in (0, \\infty)$.",
            "Differentiate: $f'(u) = 1 - 1/u$, which is strictly negative on $(0, 1)$, zero at $u = 1$, and strictly positive on $(1, \\infty)$.",
            "Hence $u = 1$ is the unique global minimum with $f(1) = 0$, proving $\\ln u \\le u - 1$ with equality iff $u = 1$.",
            "Information-theory payoff: weighting by $p_i > 0$ at $u_i = q_i/p_i$ gives $\\sum p_i \\ln(q_i/p_i) \\le \\sum q_i - \\sum p_i \\le 0$. ∎",
        ],
        "key_example": "At $u = 0.5$: $\\ln(0.5) \\approx -0.693 < -0.5$. At $u = 2$: $\\ln(2) \\approx 0.693 < 1$. Curve and tangent touch solely at $u = 1$!",
        "explanation_dialogue": [
            {"speaker": "Prof. Beatrix Halstead", "emotion": "awe", "text": "If the Signal Archive ever caught fire and you could grab only ONE inequality on your way out the door, Theo, grab this one: natural log of u is at most u minus one!"},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "Look at all the golden wires radiating off this pillar—Shannon's lower bound, Gibbs' inequality, Markov conditioning, AND prefix-code mismatch all plug straight into it!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Every time two probability distributions duel, slip their ratio beneath that tangent line, watch the probabilities cancel, and one minus one drops straight to zero!"},
            {"speaker": "Theo Holloway", "emotion": "triumphant", "text": "One humble calculus tangent running half the kingdom. Now THAT is leverage!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: measure the vertical gap f(u) equals u minus one minus natural log u for positive u."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: take its derivative—one minus one over u! It slopes strictly down before one, flattens at one, and climbs strictly upward past one!"},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Step three: that locks u equals one as the unique global valley with height zero—so natural log u never pokes above u minus one!"},
            {"step_index": 3, "speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Step four: substitute u_i equals q_i over p_i weighted by p_i, cancel denominators, and watch every information inequality in the Archive fall like dominoes!"},
        ],
    },
    {
        "id": "PRF-MCMILLAN",
        "code": "PROOF · 02",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Medium",
        "layer": 0,
        "label_short": "Proof: McMillan Power Trick & Kraft Tree",
        "title": "Proof Pillar: McMillan Power Expansion & Kraft Tree Allocation",
        "formal_statement_latex": (
            r"For any uniquely decodable code of max length $D$ and any $m \ge 1$: "
            r"$\left(\sum_{i=1}^N 2^{-\ell_i}\right)^m = \sum_{k=m}^{mD} A_k 2^{-k} \le \sum_{k=m}^{mD} 2^k 2^{-k} \le mD \implies K(L) \le (mD)^{1/m} \xrightarrow{m\to\infty} 1$."
        ),
        "plain_summary": "Raising the Kraft sum to the m-th power and sending m → ∞ crushes the linear factor mD, proving even non-prefix uniquely decodable codes obey ∑ 2^(−ℓ_i) ≤ 1!",
        "deep_explanation": (
            "One of the most celebrated 'rabbit-out-of-a-hat' proofs in discrete mathematics (McMillan, 1956)! "
            "Counting single codewords ($m=1$) only yields the uselessly loose bound $K(L) \\le D$. "
            "Yet raising $K(L)$ to the $m$-th power forces the right-hand side to crawl *linearly* ($mD$) while any $K(L) > 1$ explodes *exponentially* ($K^m$)! "
            "Sending $m \\to \\infty$ annihilates $D$ completely and clamps $K(L) \\le 1$, while Kraft's greedy depth allocation proves the converse."
        ),
        "proof_method": "Tensor-power trick ($m \\to \\infty$) + greedy depth allocation",
        "proof_steps": [
            "Expand $K(L)^m = (\\sum 2^{-\\ell_i})^m = \\sum_{k=m}^{mD} A_k 2^{-k}$, where $A_k$ counts $m$-tuples of total encoded length $k$.",
            "Unique decodability maps distinct $m$-tuples injectively to distinct $k$-bit strings, forcing $A_k \\le 2^k$.",
            "Cancel $2^k \\cdot 2^{-k} = 1$ across at most $mD$ terms to get $K(L)^m \\le mD$ for every $m \\ge 1$.",
            "Take $m$-th roots and send $m \\to \\infty$: $(mD)^{1/m} \\to 1$, proving $K(L) \\le 1$. ∎",
        ],
        "key_example": "Even for $D = 60$, $(60 \\cdot 10^6)^{10^{-6}} \\approx 1.000018 \\to 1$ — exponential growth obliterates any excess above 1!",
        "explanation_dialogue": [
            {"speaker": "Master Gideon Crowe", "emotion": "awe", "text": "Folks in the Signal Archive call McMillan's move the tensor-power trick—and watching it unfold feels like watching a grand illusionist!"},
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Why does raising a limp bound of D to the m-th power suddenly squeeze the whole sum right down to one?"},
            {"speaker": "Master Gideon Crowe", "emotion": "excited", "text": "Because linear growth can NEVER outrun exponential explosion! If the Kraft sum were even one point zero-zero-one, raising it to the millionth power rockets off the chart while m times D barely crawls!"},
            {"speaker": "Theo Holloway", "emotion": "triumphant", "text": "Take the m-th root, send m to infinity, and D vanishes like smoke—leaving K of L at most one!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: raise the Kraft sum to any positive integer m and group terms by total concatenated bit length k, with count A_k."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: since every m-tuple of symbols must decode uniquely, at most two to the k distinct m-tuples can land on length k!"},
            {"step_index": 2, "speaker": "Master Gideon Crowe", "emotion": "excited", "text": "Step three: substitute A_k at most two to the k—every power of two cancels cleanly to one, bounding K to the m by at most m times D!"},
            {"step_index": 3, "speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Step four: extract the m-th root and let m march to infinity. Any polynomial m D to the one over m converges to one—locking K of L at or below one forever!"},
        ],
    },
    {
        "id": "PRF-EXCHANGE",
        "code": "PROOF · 03",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Medium",
        "layer": 0,
        "label_short": "Proof: Exchange Argument & Contraction",
        "title": "Proof Pillar: Exchange Argument & Optimal Substructure",
        "formal_statement_latex": (
            r"Given any optimal solution $T^*$ violating a local greedy property, construct a local swap $T^* \mapsto T'$ with $\Delta \text{Cost} = (w_a - w_b)(d_b - d_a) \le 0$ "
            r"to prove an optimal solution exists satisfying the greedy property, then contract and induct."
        ),
        "plain_summary": "Transform any adversary's optimal solution into your greedy choice via a cost-reducing swap, then contract and induct — driving Huffman, Package-Merge, and FGK!",
        "deep_explanation": (
            "How do you prove a local greedy choice is *globally* optimal without checking exponentially many trees? "
            "With the **exchange argument**! Assume an adversary owns the best possible solution $T^*$ violating your rule, then perform one surgical local swap "
            "(swapping deepest leaves in `M01-T1`, swapping two level-$(d+1)$ coins for one level-$d$ coin in `V02-T1`, or collapsing the lightest sibling pair in `XH08-T1`). "
            "Because the swap is legal and $\\Delta \\text{Cost} \\le 0$, your greedy step is provably optimal!"
        ),
        "proof_method": "Cost-preserving local transformation + structural contraction induction",
        "proof_steps": [
            "Assume an optimal structure $T^*$ violates the target greedy or monotone property.",
            "Locate two misplaced elements (leaves in Huffman, coins in Coin Collector, or bottom siblings in FGK).",
            "Execute a feasible swap and verify exact $\\Delta \\text{Cost} \\le 0$ (or strict $< 0$ for contradiction).",
            "Contract the matched pair into a smaller $(N-1)$-element subproblem and finish by induction. ∎",
        ],
        "key_example": "In Huffman (`M01-T1`), swapping yields $(f_u - f_x)(d(x) - d_{\\max}) \\le 0$; in Coin Collector (`V02-T1`), coin swapping strictly cuts weight by $w_i > 0$!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Beatrix, whenever a greedy algorithm somehow conquers a global optimization problem, I always spot an exchange argument hiding under the floorboards!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "It's pure mathematical judo! Never wrestle an adversary's optimal tree head-on—gently reshape it into your tree without ever adding a single bit of cost!"},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "Swap deepest leaves in M01, swap two narrow coins for one wide coin in V02, collapse the bottom siblings in XH08!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "One elegant proof engine powering static Huffman, length-limited Package-Merge, AND live dynamic FGK!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: let an adversary hand you any globally optimal solution T star that breaks your desired greedy pattern."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: hunt down two out-of-order components—like a heavy leaf idling deep while a light leaf lounges shallow."},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Step three: trade their positions and compute delta cost—non-positive (or strictly negative to spark a contradiction)!"},
            {"step_index": 3, "speaker": "Master Gideon Crowe", "emotion": "triumphant", "text": "Step four: once your greedy pattern holds inside an optimal solution, contract that pair and let induction on N finish the job!"},
        ],
    },
    {
        "id": "PRF-DYADIC",
        "code": "PROOF · 04",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Medium",
        "layer": 0,
        "label_short": "Proof: Dyadic Interval Geometry on [0, 1)",
        "title": "Proof Pillar: Dyadic Interval Geometry on [0, 1)",
        "formal_statement_latex": (
            r"Each binary string $w \in \{0,1\}^\ell$ with integer value $c$ corresponds to the half-open dyadic interval "
            r"$I(w) = [c \cdot 2^{-\ell},\, (c+1) \cdot 2^{-\ell}) \subset [0, 1)$. "
            r"Crucially: $w_a \preceq w_b \iff I(w_b) \subseteq I(w_a)$, and disjoint intervals guarantee strict prefix-freeness."
        ),
        "plain_summary": "Every binary codeword is a dyadic tile inside [0, 1): prefixing becomes simple tile nesting I_b ⊆ I_a, making canonical coding geometrically effortless!",
        "deep_explanation": (
            "Translating bitstrings into dyadic tiles $I(w) = [c/2^\\ell, (c+1)/2^\\ell) \\subset [0, 1)$ turns fiddly bit arithmetic into intuitive 1D geometry: "
            "appending `'0'` takes the left half of your tile, appending `'1'` takes the right half. "
            "Hence $w_a$ prefixes $w_b$ *if and only if* tile $I(w_b)$ sits inside tile $I(w_a)$! "
            "This single visual dictionary powers `M02-L1`, `M02-T1`, `XM08-T1`, and the constructive proof of `XE08-T2`."
        ),
        "proof_method": "Bijection between binary trees and half-open dyadic subintervals of $[0, 1)$",
        "proof_steps": [
            "Map every codeword $w$ of length $\\ell$ and integer value $c$ to tile $I(w) = [c/2^\\ell, (c+1)/2^\\ell)$ of width $2^{-\\ell}$.",
            "Verify right-shift equivalence: $\\lfloor c_b / 2^{\\ell_b - \\ell_a} \\rfloor = c_a \\iff c_a/2^{\\ell_a} \\le c_b/2^{\\ell_b} < (c_a+1)/2^{\\ell_a} \\iff I(w_b) \\subseteq I(w_a)$.",
            "Since any two dyadic intervals are either completely disjoint or nested, prefix-freeness is identical to pairwise disjointness.",
            "Packing tiles flush left-to-right in non-increasing width order (canonical Huffman) guarantees disjointness, lexicographic order, and total width $\\sum 2^{-\\ell_i} \\le 1$. ∎",
        ],
        "key_example": "`'0'` is $[0, 0.5)$, `'10'` is $[0.5, 0.75)$, `'110'` is $[0.75, 0.875)$, and `'111'` is $[0.875, 1)$ — four tiles filling $[0, 1)$ cleanly!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "Mapping binary codewords onto tiles across the unit interval zero to one makes Kraft's inequality jump right off the blueprint!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Every bit you append simply bisects your brass tile—left half for zero, right half for one!"},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "So one word prefixes another if and only if the smaller tile sits INSIDE the bigger tile! Laying tiles flush edge-to-edge in descending width makes overlaps impossible!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "One geometric lens unifying Shannon–Fano codes, RFC nineteen fifty-one canonical Huffman, AND contiguous decoding blocks!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: associate each length-L codeword of integer value c with the half-open tile from c over two to the L up to c plus one over two to the L."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: shifting c_b right by L_b minus L_a equals c_a iff c_b over two to the L_b sits inside tile I_a—meaning prefixing IS tile nesting!"},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Step three: dyadic tiles can never half-overlap—they either nest or stay completely disjoint! So disjoint tiles equal a prefix-free code!"},
            {"step_index": 3, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step four: pack sorted tiles side-by-side from zero—zero collisions, exact lexicographic order, and exact fit inside zero to one iff Kraft holds!"},
        ],
    },
    {
        "id": "PRF-JENSEN",
        "code": "PROOF · 05",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Medium",
        "layer": 0,
        "label_short": "Proof: Strict Concavity & Jensen's Bound",
        "title": "Proof Pillar: Strict Concavity & Jensen's Inequality",
        "formal_statement_latex": (
            r"For any strictly concave $\phi$ (e.g. $\phi(t) = -t\log_2 t$ or $\log_2 t$) and weights $\lambda_i > 0$ ($\sum \lambda_i = 1$): "
            r"$\sum \lambda_i \phi(x_i) \le \phi\!\left(\sum \lambda_i x_i\right)$, with equality iff all $x_i$ are equal."
        ),
        "plain_summary": "Jensen's inequality unites the uniform maximum of Shannon entropy (M18-T1), universal CTW leaf redundancy (XH07-T2), and joint convexity of KL divergence (XM07-T3)!",
        "deep_explanation": (
            "When a smooth curve arches strictly downward ($\\phi'' < 0$), the average of function values can never surpass the function evaluated at the average! "
            "Watch Jensen's inequality strike three times across our map: "
            "(1) on $\\phi(t) = -t\\log_2 t$ in `M18-T1`, crowning the uniform distribution at $\\log_2 m$; "
            "(2) on $\\phi(t) = \\log_2 t$ in `XH07-T2`, merging $k$ leaf redundancies into $\\frac{k}{2}\\log_2(N/k)$; and "
            "(3) via the log-sum inequality (Jensen on convex $t\\log t$), proving joint convexity of KL divergence in `XM07-T3`!"
        ),
        "proof_method": "Curvature test $\\phi'' < 0$ + tangent-line convex combination",
        "proof_steps": [
            "Verify downward curvature: $(-t\\log_2 t)'' = -\\frac{1}{t\\ln 2} < 0$ and $(\\log_2 t)'' = -\\frac{1}{t^2\\ln 2} < 0$ on $(0, \\infty)$.",
            "Tangent domination: by concavity, $\\phi$ lies beneath its tangent line at the mean $\\bar{x} = \\sum \\lambda_i x_i$: $\\phi(x_i) \\le \\phi(\\bar{x}) + \\phi'(\\bar{x})(x_i - \\bar{x})$.",
            "Take the $\\lambda_i$-weighted sum: the linear deviation term vanishes ($\\sum \\lambda_i(x_i - \\bar{x}) = 0$), yielding $\\sum \\lambda_i \\phi(x_i) \\le \\phi(\\bar{x})$ with equality iff all $x_i = \\bar{x}$. ∎",
        ],
        "key_example": "Across $k = 4$ tree leaves totaling $N = 100$ bits, $\\sum \\log_2 n_s$ peaks when all four split evenly ($n_s = 25$), capping at $4 \\log_2(25)$!",
        "explanation_dialogue": [
            {"speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Notice how Jensen's inequality anchors BOTH our opening entropy theorem AND our grandest universal coding theorem!"},
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "In M18 it caps entropy at log two m for uniform symbols, and in XH07 Context Tree Weighting it collapses all k visited leaves into k over two times log two of N over k!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Flip the curvature upside down to convex t log t, and Jensen hands you the log-sum inequality—proving joint convexity of KL divergence in XM07!"},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "In the Signal Archive, curvature truly is destiny."},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: check the second derivative—both minus t log two t and log two t have strictly negative curvature everywhere on positive reals."},
            {"step_index": 1, "speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Step two: draw the tangent line touching the dome at the weighted center x-bar—every point on a concave curve sits strictly at or beneath that tangent!"},
            {"step_index": 2, "speaker": "Theo Holloway", "emotion": "triumphant", "text": "Step three: take the weighted average across all points! The deviations around x-bar cancel cleanly to zero, leaving weighted average of phi at most phi of x-bar!"},
        ],
    },
    {
        "id": "PRF-DOUBLE-COUNT",
        "code": "PROOF · 06",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Medium",
        "layer": 0,
        "label_short": "Proof: Double Counting & Telescoping",
        "title": "Proof Pillar: Double Counting & Telescoping Sums",
        "formal_statement_latex": (
            r"Summation reversal $\sum_{v \in I(T)} \sum_{i \in \text{leaves}(v)} f_i = \sum_{i=1}^N f_i d_T(i)$ "
            r"and diagonal telescoping $\sum_{i=1}^{N-L} (r[i+1][i+L] - r[i][i+L-1] + 1) \le 2N$."
        ),
        "plain_summary": "Swapping sum order computes optimal tree cost without building trees (M01 & V19), while diagonal telescoping slashes Knuth–Yao DP from O(N³) to Θ(N²)!",
        "deep_explanation": (
            "Two timeless combinatorial maneuvers — **double counting** and **telescoping** — power some of the fastest algorithms in our Huffman series: "
            "(1) In both `M01-L1` and `V19-T2`, reversing a double sum over leaves and ancestors eliminates tree allocation altogether! "
            "(2) In `V19-T1`, an individual DP cell might inspect $O(N)$ splits — yet summing window widths across an entire fixed-length diagonal makes every interior boundary cancel out, capping the entire diagonal at $\\le 2N$!"
        ),
        "proof_method": "Summation-order exchange + pairwise telescoping cancellation",
        "proof_steps": [
            "Double counting: summing the incidence relation '$v$ is a proper ancestor of leaf $i$' by $v$ gives $\\sum w(v)$, while summing by $i$ gives $\\sum f_i d_T(i)$.",
            "Telescoping: for monotone bounds $r_1 \\le r_2 \\le \\dots \\le r_m \\le N$, interior terms cancel in $\\sum (r_{i+1} - r_i + 1) = r_m - r_1 + m \\le 2N$.",
            "Result: pointerless $O(N)$ summation in Huffman & Garsia–Wachs, plus $\\Theta(N^2)$ Knuth–Yao DP. ∎",
        ],
        "key_example": "Across a 1,000-cell DP diagonal, one greedy cell might check 500 splits — forcing nearly all 999 neighbors on that diagonal to check just 1 or 2 splits each!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Nadia, how can ONE cell in Knuth–Yao DP scan O of N splits in the worst case, yet the entire N-by-N table STILL finishes in theta of N squared?!"},
            {"speaker": "Nadia Calder", "emotion": "excited", "text": "Telescoping! Each cell scans from r[i][j-1] to r[i+1][j]. Add all those widths across a full diagonal of length L—and EVERY interior endpoint cancels out!"},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "So if one greedy cell gobbles a huge window, it steals budget from its neighbors—capping the entire diagonal at two N! Just like double counting steals away the need for Huffman tree pointers!"},
            {"speaker": "Nadia Calder", "emotion": "warm", "text": "Amortized counting at its finest—never judge one step in isolation when the whole sum collapses cleanly!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one, double counting: count ancestor-leaf pairs by internal vertex to get internal weights, or by leaf to get weighted path length—same pairs, identical sum!"},
            {"step_index": 1, "speaker": "Nadia Calder", "emotion": "excited", "text": "Step two, telescoping: add r_{i+1} minus r_i plus one down a monotone chain—every middle r_i appears once positive and once negative, vanishing cleanly!"},
            {"step_index": 2, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step three: pointerless O of N Huffman & Garsia–Wachs totals, plus quadratic theta of N squared Knuth–Yao DP—all from counting smarter!"},
        ],
    },
    {
        "id": "PRF-INDUCTION",
        "code": "PROOF · 07",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Hard",
        "layer": 0,
        "label_short": "Proof: Structural & Backward Induction",
        "title": "Proof Pillar: Structural, Strong & Backward Induction",
        "formal_statement_latex": (
            r"Proving correctness of recursive automata, hierarchical mixtures, and multi-level reductions "
            r"by inducting on bitstring length $m$ (`XE09-T1`), chunk length (`M03-T2`, `XM08-T2`), fallback depth (`V16-T1`), tree height $h$ (`XH07-T2`), or coin level $d$ (`V02-T2`)."
        ),
        "plain_summary": "Structural induction locks down correctness for Mealy decoders, doubling-DP byte tables, PPM-C fallbacks, CTW mixtures, and Package-Merge!",
        "deep_explanation": (
            "As algorithms evolve from flat formulas into recursive automata (`M03`, `XM08`), context trees (`V16`, `XH07`), and multi-level coin reductions (`V02`), **structural induction** becomes the precision lathe that proves infallibility. "
            "Choosing the *right* induction axis and direction does half the work: "
            "forward/strong on bit length for homomorphisms and transducers (`XE09-T1`, `M03-T1`, `XM08-T2`), "
            "and backward/bottom-up for PPM-C conservation (`V16-T1`), CTW expansion (`XH07-T2`), and Package-Merge pairing (`V02-T2`)."
        ),
        "proof_method": "Choosing the structural parameter (length, doubling round, height, level) + invariant step",
        "proof_steps": [
            "Select the exact structural measure (bit length $|\\Lambda(S)|$, doubling round $r$, active order $j$, height $h = D - \\text{depth}(s)$, or coin level $d$).",
            "Verify the base case identically (empty string $\\varepsilon$, 1-bit transducer, order $-1$, leaf $h=0$, or level $d = L_{\\max}$).",
            "Prove the local step (prefix peeling, nibble composition, escape portal, $\\frac12$-$\\frac12$ blend, or pair merging) transports the invariant intact to the next level. ∎",
        ],
        "key_example": "In CTW (`XH07-T2`), four lines of tree-height induction verify that a 2-term recursion sums exactly over $10^{181}$ models!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Master Gideon, notice how almost every 'Hard' scroll across both wings hinges on picking the right direction of induction?"},
            {"speaker": "Master Gideon Crowe", "emotion": "warm", "text": "Choosing which end of the ladder to climb is half the craft! Go forward on bit length for Mealy decoders, bottom-up on tree height for Context Tree Weighting, and backward from order minus one for PPM-C!"},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "And downward from L_max to level one in Package-Merge so every coarser coin stays a clean power-of-two multiple!"},
            {"speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Once the induction invariant clicks into its notch, even the fiercest algorithm collapses into one base case and one crisp step."},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: pick the natural structural clock—string length, doubling round, tree height, or denomination level."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "warm", "text": "Step two: nail down the trivial base rung—empty bitstring, single-bit table, bottom leaf, or finest coin."},
            {"step_index": 2, "speaker": "Master Gideon Crowe", "emotion": "triumphant", "text": "Step three: show one local transition carries the invariant unbroken to the next rung—locking correctness across arbitrary depth and size!"},
        ],
    },
    {
        "id": "PRF-LEX-SANDWICH",
        "code": "PROOF · 08",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Easy",
        "layer": 0,
        "label_short": "Proof: Lexicographic Sandwich Contradiction",
        "title": "Proof Pillar: Lexicographic Sandwich Contradiction",
        "formal_statement_latex": (
            r"If $c_i \prec c_j$ in a sorted sequence ($i < j$), then $c_i \le_{\text{lex}} c_{i+1} \le_{\text{lex}} c_j$ forces $c_i \preceq c_{i+1}$ "
            r"because any differing bit $r \le |c_i|$ would force $c_j <_{\text{lex}} c_{i+1}$, contradicting sortedness."
        ),
        "plain_summary": "In lexicographic order, any string caught between a prefix and its extension MUST share that prefix — forcing collisions onto adjacent neighbors!",
        "deep_explanation": (
            "This razor-sharp three-line contradiction replaces an entire pointer-based binary trie with `sort()` plus one neighbor scan across `XE10-T1` and `XE10-T2`! "
            "Because all strings extending $c_i$ form a single unbroken lexicographic block beginning with $c_i$, no unrelated string can wedge itself between $c_i$ and $c_j$."
        ),
        "proof_method": "Contradiction at the first differing bit position $r$",
        "proof_steps": [
            "Given $c_i \\prec c_j$ ($i < j$) in sorted order, we have the sandwich $c_i \\le_{\\text{lex}} c_{i+1} \\le_{\\text{lex}} c_j$.",
            "Rule out $c_{i+1} \\prec c_i$: that would force $c_{i+1} <_{\\text{lex}} c_i$, contradicting sortedness.",
            "Rule out a first differing bit $r \\le |c_i|$: $c_i \\le_{\\text{lex}} c_{i+1}$ requires $c_i[r]=\\text{'0'} < \\text{'1'}=c_{i+1}[r]$, yet $c_i \\prec c_j$ gives $c_j[1..r]=c_i[1..r]$, forcing $c_j <_{\\text{lex}} c_{i+1}$ — contradiction!",
            "Conclude $|c_{i+1}| \\ge |c_i|$ and $c_{i+1}[1..|c_i|] = c_i$, i.e. $c_i \\preceq c_{i+1}$. ∎",
        ],
        "key_example": "No binary string sits lexicographically between `'01'` and `'0110'` without starting with `'01'` itself!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "playful", "text": "Basically this proof says: in a sorted lexicon, every word starting with 'pre' camps together in one closed tent—'cat' can NEVER sneak between 'pre' and 'prefix'!"},
            {"speaker": "Master Gideon Crowe", "emotion": "amused", "text": "Ha! Precisely right! Inspect the first disagreeing bit r—either you smash the left wall or you smash the right wall. Nowhere to hide!"},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "And that three-line sandwich immediately powers both prefix validation in XE10 Theorem One AND globally minimal error reporting in Theorem Two!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: trap immediate neighbor c_{i+1} right between prefix c_i on the left and its extension c_j on the right."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: could c_{i+1} be a shorter prefix of c_i? Never—that puts it strictly before c_i!"},
            {"step_index": 2, "speaker": "Master Gideon Crowe", "emotion": "dramatic", "text": "Step three: could c_{i+1} differ at some bit r inside c_i? Then c_i has zero and c_{i+1} has one—so c_j ALSO has zero at bit r and sorts BEFORE c_{i+1}! Contradiction!"},
            {"step_index": 3, "speaker": "Theo Holloway", "emotion": "triumphant", "text": "Step four: with both escape doors bolted shut, c_{i+1} MUST start with every single bit of c_i!"},
        ],
    },
    {
        "id": "PRF-EXACT-INT",
        "code": "PROOF · 09",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Medium",
        "layer": 0,
        "label_short": "Proof: Exact Integer & IEEE 754 Analysis",
        "title": "Proof Pillar: Exact Integer Scaling & IEEE 754 Failure Analysis",
        "formal_statement_latex": (
            r"IEEE 754 `binary64` fails unit exactness above $2^{53}$ (`E19-T1`), loses $2^{-55}$ next to $1.0$ (`M17-T2`), suffers ULP jumps at $2^k$ (`XE08-T1`), emits `-0.0` at $p=1$ (`M18-T2`), and underflows below $2^{-1074}$ (`XH07-C1`). "
            r"Exact bit-scaling (`u128`, `clz`) and shifted `logaddexp` provably eliminate all five failure modes."
        ),
        "plain_summary": "Five separate IEEE papers expose silent binary64 and u64 failure modes — replacing them with provably exact 128-bit integer or log-domain arithmetic!",
        "deep_explanation": (
            "Relentless numerical hygiene is the signature thread binding this collection together! Five theorems assemble a complete field guide to silent IEEE 754 `binary64` disasters in compression: "
            "(1) **ULP = 2 past $2^{53}$** (`E19-T1`): $10^{16}-1$ rounds to $10^{16}$; "
            "(2) **53-bit significand loss** (`M17-T2`): `0.5 + 0.5 + 2**-55` rounds to `1.0`, approving an impossible Kraft header; "
            "(3) **ULP jumps at $2^k$** (`XE08-T1`): `ceil(log2(2^k))` drifts to $k+1$; "
            "(4) **Signed negative zero `-0.0`** (`M18-T2`): `-1.0 * log2(1.0)` prints `-0.0000`; "
            "(5) **Subnormal underflow below $2^{-1074}$** (`XH07-C1`): $P_w^\\lambda \\approx 2^{-8192}$ flushes to `0.0`."
        ),
        "proof_method": "Constructive bit-level counterexamples + dynamic-range & exponent bounding",
        "proof_steps": [
            "Compute exact worst-case bit widths of intermediates ($10^{21} \\in (2^{69}, 2^{70})$ in `E19`, $1025 \\cdot 2^{59} < 2^{70}$ in `M17`) against $2^{64}-1$ and $2^{128}-1$.",
            "Construct concrete valid inputs hitting `binary64` limits ($p=53$ bits, subnormal $2^{-1074}$, or sign bit at `0.0`).",
            "Prove exact bit-scaling (`u128`, `bl(floor((N-1)/f))`, `(T60-S60) >> (60-D)`), clamping, or shifted `logaddexp` recovers exact mathematical truth on every valid input. ∎",
        ],
        "key_example": "Master Gideon's checklist: `u64` breaks at $10^{21}$ & $32\\cdot 2^{59}$; `f64` breaks at $10^{16}-1$, `(1,1,55)`, $2^k$, `-0.0`, and $2^{-8192}$!",
        "explanation_dialogue": [
            {"speaker": "Master Gideon Crowe", "emotion": "dramatic", "text": "If anyone in the tower still thinks floating-point bugs are harmless nitpicks, behold FIVE separate IEEE papers wired straight into this proof pillar!"},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "It's a full haunted house of silent binary sixty-four ghosts: erasing a saved byte in E19, stamping an impossible Kraft header in M17, mis-ceiling powers of two in XE08, printing minus zero in M18, and flatlining to zero in XH07!"},
            {"speaker": "Master Gideon Crowe", "emotion": "triumphant", "text": "And every single scroll exorcises its ghost with ironclad proof—u128 scaling, hardware bit-scans, proven clamp gaps, and shifted log-add-exp!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: measure worst-case intermediate bit widths—both E19 and M17 breach sixty-four bits right near two to the seventy, demanding one-twenty-eight-bit integers."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "urgent", "text": "Step two: forge concrete valid test cases aimed dead-center at binary sixty-four's fifty-three-bit mantissa, sign bit, and subnormal floor!"},
            {"step_index": 2, "speaker": "Master Gideon Crowe", "emotion": "triumphant", "text": "Step three: prove exact integer shifts, leading-zero counts, separation clamps, and max-shifted log-add-exp reproduce true mathematical answers with zero drift!"},
        ],
    },
    {
        "id": "PRF-COUNTING-SERIES",
        "code": "PROOF · 10",
        "paper": "PROOF",
        "series": "Proof",
        "kind": "proof",
        "difficulty": "Hard",
        "layer": 0,
        "label_short": "Proof: Counting, Series & Floor Bounds",
        "title": "Proof Pillar: Counting Bounds, Power Series & Floor Recurrences",
        "formal_statement_latex": (
            r"Exact finite bounds without asymptotics: geometric string counts $\sum_{j=0}^{L-k} 2^j = 2^{L-k+1}-1$ (`E19-T3`), "
            r"series bound $(x+\frac12)\ln\frac{x}{x+1} = -\sum_{m=0}^\infty \frac{u^{2m}}{2m+1} < -1$ (`XH07-T1`), "
            r"and floor-halving identity $-\lfloor(-1-u)/2\rfloor = \lfloor u/2\rfloor$ (`V02-L1`)."
        ),
        "plain_summary": "Non-asymptotic geometric counts, Taylor series, and exact floor identities deliver ironclad guarantees for EVERY finite N ≥ 1 — zero hidden O(·) constants!",
        "deep_explanation": (
            "Asymptotic $O(\\cdot)$ bounds only promise behavior as $N \\to \\infty$, yet real codecs run on *finite* files! "
            "This proof pillar gathers the sharp non-asymptotic discrete and analytic tools in our collection: "
            "geometric pigeonhole counting (`E19-T3`), the exact power-series trap $u = 1/(2x+1)$ proving KT redundancy for every $n \\ge 1$ without Stirling error terms (`XH07-T1`), "
            "and the floor-halving identity nailing Package-Merge list sizes down to the last integer (`V02-L1`)."
        ),
        "proof_method": "Exact closed-form finite inequalities valid for every $N \\ge 1$",
        "proof_steps": [
            "Geometric pigeonhole sum: $\\sum_{j=0}^{L-k} 2^j = 2^{L-k+1} - 1$ bounds compressible $L$-bit strings strictly for every $L \\ge 1$.",
            "Logarithmic power series: $\\ln\\frac{1-u}{1+u} = -2\\sum_{m=0}^\\infty \\frac{u^{2m+1}}{2m+1}$ separates $g(a) > e^{-1} > h(n)$ for every integer $n \\ge 1$.",
            "Floor-halving identity: $-\\lfloor(-1-u)/2\\rfloor = \\lfloor u/2\\rfloor$ solves Package-Merge's cardinality law exactly in closed form. ∎",
        ],
        "key_example": "Zero asymptotic hand-waving: every bound here holds strictly starting at $N = 1$!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Master Gideon, I love how none of these three proofs hide behind 'for sufficiently large N'—they hold cleanly starting at N equals ONE!"},
            {"speaker": "Master Gideon Crowe", "emotion": "warm", "text": "That is the hallmark of true clockwork mathematics! Geometric counting, all-negative Taylor series, and exact integer floor identities leave zero shadow for edge-case bugs to lurk in!"},
            {"speaker": "Theo Holloway", "emotion": "triumphant", "text": "And when you're certifying lossless compressors on edge cases like N equals one or two, exact finite guarantees are pure gold!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: sum exact powers of two from zero to L minus k—nailing finite pigeonhole incompressibility for every single file length L."},
            {"step_index": 1, "speaker": "Master Gideon Crowe", "emotion": "excited", "text": "Step two: expand the KT induction logarithm into an all-negative power series strictly under minus one—slicing clean between g(a) and h(n) with zero Stirling approximation error!"},
            {"step_index": 2, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step three: verify the exact integer floor-halving identity to solve Package-Merge list sizes down to the single slot!"},
        ],
    },
]


# 91 Typed Directed Edges connecting Proof Pillars, Lemmas, Theorems, and Corollaries (100% English)
EDGES: list[dict] = [
    # ---- Proof Pillar -> Results ("proves") ----
    {"source": "PRF-LOG-INEQ", "target": "M18-T3", "type": "proves", "label": "ln(u) ≤ u−1 on 2^(−ℓ)/p proves L̄ ≥ H(S)"},
    {"source": "PRF-LOG-INEQ", "target": "XM07-T1", "type": "proves", "label": "ln(Qᵢ/Pᵢ) ≤ Qᵢ/Pᵢ − 1 proves Gibbs' inequality"},
    {"source": "PRF-LOG-INEQ", "target": "XM06-T1", "type": "proves", "label": "Proves I(X;Y) ≥ 0 and H(Y|X) ≤ H(Y)"},
    {"source": "PRF-LOG-INEQ", "target": "XE09-T2", "type": "proves", "label": "Proves D_KL(P ∥ Q) ≥ 0 inside length excess"},

    {"source": "PRF-MCMILLAN", "target": "M17-T1", "type": "proves", "label": "K(L)^m ≤ mD (m→∞) + greedy tree allocation"},

    {"source": "PRF-EXCHANGE", "target": "M01-T1", "type": "proves", "label": "Leaf swap (fᵤ−fₓ)(d−d_max) ≤ 0 + contraction"},
    {"source": "PRF-EXCHANGE", "target": "V02-T1", "type": "proves", "label": "Multi-level coin swap forces monotone staircase"},
    {"source": "PRF-EXCHANGE", "target": "XH08-T1", "type": "proves", "label": "Collapsing bottom siblings proves Sibling Property"},

    {"source": "PRF-DYADIC", "target": "M02-L1", "type": "proves", "label": "Induction on flush edge-to-edge dyadic tiles"},
    {"source": "PRF-DYADIC", "target": "XE08-T2", "type": "proves", "label": "Constructive disjoint dyadic subintervals of [0,1)"},

    {"source": "PRF-JENSEN", "target": "M18-T1", "type": "proves", "label": "φ''(t) < 0 + Jensen caps H(p) ≤ log₂ m"},
    {"source": "PRF-JENSEN", "target": "XM07-T3", "type": "proves", "label": "Log-sum inequality yields joint convexity"},
    {"source": "PRF-JENSEN", "target": "XH07-T2", "type": "proves", "label": "Concave log₂ merges k leaves into (k/2)log₂(N/k)"},

    {"source": "PRF-DOUBLE-COUNT", "target": "M01-L1", "type": "proves", "label": "Swapping sum order over ancestors and leaves"},
    {"source": "PRF-DOUBLE-COUNT", "target": "V19-T1", "type": "proves", "label": "Diagonal telescoping slashes DP to Θ(N²)"},

    {"source": "PRF-INDUCTION", "target": "XE09-T1", "type": "proves", "label": "Strong induction on encoded bit length |Λ(S)|"},
    {"source": "PRF-INDUCTION", "target": "M03-T1", "type": "proves", "label": "Nested induction over single codeword & message"},
    {"source": "PRF-INDUCTION", "target": "M03-T2", "type": "proves", "label": "Induction for m-bit block transducer composition"},
    {"source": "PRF-INDUCTION", "target": "XM08-T2", "type": "proves", "label": "Induction across doubling rounds r = 0, 1, 2, 3"},
    {"source": "PRF-INDUCTION", "target": "V16-T1", "type": "proves", "label": "Backward induction from order −1 up to order K"},
    {"source": "PRF-INDUCTION", "target": "V02-T2", "type": "proves", "label": "Downward level induction + parity pairing"},
    {"source": "PRF-INDUCTION", "target": "XH07-T2", "type": "proves", "label": "Tree-height induction on CTW ½–½ mixture"},

    {"source": "PRF-LEX-SANDWICH", "target": "XE10-T1", "type": "proves", "label": "Sandwich cᵢ ≤ cᵢ₊₁ ≤ cⱼ forces adjacent conflict"},
    {"source": "PRF-LEX-SANDWICH", "target": "XE10-T2", "type": "proves", "label": "Ensures first adjacent hit is globally minimal"},

    {"source": "PRF-EXACT-INT", "target": "E19-T1", "type": "proves", "label": "u64 overflow at 10²¹ & f64 ulp=2 past 2⁵³"},
    {"source": "PRF-EXACT-INT", "target": "XE08-T1", "type": "proves", "label": "Integer sandwich f·2^(k−1) < N ≤ f·2^k"},
    {"source": "PRF-EXACT-INT", "target": "M17-T2", "type": "proves", "label": "Fixed 2⁶⁰ u128 scale vs. f64 failure on (1,1,55)"},
    {"source": "PRF-EXACT-INT", "target": "M18-T2", "type": "proves", "label": "Separates m=1 from m≥2 with > 8.8×10⁻⁵ gap"},
    {"source": "PRF-EXACT-INT", "target": "XH07-C1", "type": "proves", "label": "logaddexp prevents f64 underflow below 2⁻¹⁰⁷⁴"},

    {"source": "PRF-COUNTING-SERIES", "target": "E19-T3", "type": "proves", "label": "Pigeonhole count ∑ 2^j = 2^(L−k+1) − 1"},
    {"source": "PRF-COUNTING-SERIES", "target": "XH07-T1", "type": "proves", "label": "Power series (x+½)ln(x/(x+1)) < −1"},
    {"source": "PRF-COUNTING-SERIES", "target": "V02-L1", "type": "proves", "label": "Floor halving u_{t+1} = ⌊u_t / 2⌋"},

    # ---- Intra-Paper Logical Chains (Entropy) ----
    {"source": "E19-T1", "target": "E19-T2", "type": "depends_on", "label": "Exact R enables razor-sharp 9,999 / 10,000 threshold"},
    {"source": "E19-T3", "target": "E19-T2", "type": "depends_on", "label": "Explains why negative savings S < 0 inevitably occur"},

    {"source": "XE08-T1", "target": "XE08-T2", "type": "depends_on", "label": "Exact ceiling lengths b_c feed the Kraft sum"},
    {"source": "XE08-T2", "target": "XE08-T3", "type": "depends_on", "label": "Kraft feasibility guarantees C_Huff ≤ C_total"},

    {"source": "M18-T1", "target": "M18-T2", "type": "depends_on", "label": "H(p)=0 ⇔ m=1 separates signed-zero from m ≥ 2"},

    {"source": "XM06-T1", "target": "XM06-T2", "type": "depends_on", "label": "Splits empirical ΔH into I(X_t;X_{t+1}) + boundary term"},
    {"source": "XM06-T1", "target": "XM06-C1", "type": "corollarizes", "label": "Iterated chain rule yields Markov entropy rate H(X₂|X₁)"},
    {"source": "XM06-T2", "target": "XM06-C1", "type": "depends_on", "label": "Vanishing O((log N)/N) offset gives ΔH → I(X₁;X₂)"},

    {"source": "XM07-T1", "target": "XM07-T2", "type": "depends_on", "label": "Gibbs' inequality gives H(P,Q) = H(P) + D_KL ≥ H(P)"},
    {"source": "XM07-T1", "target": "XM07-T3", "type": "depends_on", "label": "Characterizes symmetry and convexity of D_KL"},

    {"source": "V16-T1", "target": "V16-T2", "type": "depends_on", "label": "Exclusion tightens denominators in the conserved chain"},
    {"source": "V16-T2", "target": "V16-T3", "type": "depends_on", "label": "Bitmasks accelerate computing excluded totals t_d"},

    {"source": "XH07-T1", "target": "XH07-T2", "type": "depends_on", "label": "KT ½ log₂ n + 1 bounds each visited tree leaf"},
    {"source": "XH07-T1", "target": "XH07-C1", "type": "corollarizes", "label": "KT order-invariance enables O(N) leaf tally + sweep"},
    {"source": "XH07-T2", "target": "XH07-C1", "type": "corollarizes", "label": "Evaluates exact ln P_w^λ free of binary64 underflow"},

    # ---- Intra-Paper Logical Chains (Huffman) ----
    {"source": "XE09-T1", "target": "XE09-T2", "type": "depends_on", "label": "Prefix-free homomorphism guarantees additive coding"},
    {"source": "XE09-T2", "target": "XE09-C1", "type": "corollarizes", "label": "Direct table lookup hits optimal Θ(L_Σ + L) time"},

    {"source": "XE10-T1", "target": "XE10-T2", "type": "depends_on", "label": "Adjacent conflict existence yields canonical witness"},
    {"source": "XE10-T1", "target": "XE10-T3", "type": "depends_on", "label": "Disjoint trie leaves prove Kraft necessity"},

    {"source": "M01-L1", "target": "M01-T1", "type": "proves", "label": "Internal weight sum ∑ s_k = W(T_Huff) without pointers"},
    {"source": "M01-T1", "target": "M01-T2", "type": "depends_on", "label": "Greedy merge order yields monotone sums s_k"},

    {"source": "M02-L1", "target": "M02-T1", "type": "proves", "label": "Prefix-sum identity proves zero overflow ⇔ Kraft"},
    {"source": "M02-T1", "target": "M02-T2", "type": "depends_on", "label": "Preserves lengths and shrinks header to O(|Σ| log ℓ_max)"},

    {"source": "M03-T1", "target": "M03-T2", "type": "depends_on", "label": "Lifts 1-bit Mealy transducer to m-bit blocks"},

    {"source": "M17-T1", "target": "M17-T2", "type": "depends_on", "label": "Scales leaf deficit 2^D − S exactly to fixed 2⁶⁰"},
    {"source": "M17-T2", "target": "M17-C1", "type": "corollarizes", "label": "Fixed 2⁶⁰ removes two-pass buffering → Θ(N), O(1) space"},

    {"source": "XM08-T1", "target": "XM08-C1", "type": "corollarizes", "label": "Contiguous I_ℓ enables pointerless v < f_ℓ + b_ℓ"},
    {"source": "XM08-T1", "target": "XM08-T2", "type": "depends_on", "label": "Canonical codes feed 8-bit doubling-DP DFA"},

    {"source": "V02-T1", "target": "V02-T2", "type": "depends_on", "label": "Coin Collector reduction maps P₁ sum to OPT(w, L_max)"},
    {"source": "V02-L1", "target": "V02-T2", "type": "proves", "label": "Guarantees 2N−2 ≤ |P₁| ≤ 2N−1 and O(N) level space"},

    {"source": "V19-L1", "target": "V19-T1", "type": "proves", "label": "Weight quadrangle identity drives Knuth–Yao inequality"},
    {"source": "V19-L1", "target": "V19-T2", "type": "depends_on", "label": "Defines optimal alphabetic cost C[1][N]"},
    {"source": "V19-T1", "target": "V19-T2", "type": "generalizes", "label": "Garsia–Wachs improves Θ(N²) to O(N log N) comparisons"},

    {"source": "XH08-T1", "target": "XH08-T2", "type": "depends_on", "label": "FGK updates preserve Gallager's Sibling Property"},
    {"source": "XH08-T2", "target": "XH08-C1", "type": "corollarizes", "label": "53-node array yields O(|S||Σ|) time and ≤ 2·OPT bits"},

    # ---- Cross-Paper Bridges ----
    {"source": "M17-T1", "target": "M18-T3", "type": "depends_on", "label": "McMillan's ∑ 2^(−ℓ) ≤ 1 anchors Shannon's lower bound"},
    {"source": "M17-T1", "target": "XE08-T2", "type": "depends_on", "label": "Kraft guarantees ceiling lengths yield a prefix code"},
    {"source": "M17-T1", "target": "M02-T1", "type": "depends_on", "label": "RFC 1951 construction proves Kraft constructively"},
    {"source": "M17-T1", "target": "V02-T1", "type": "depends_on", "label": "Kraft fullness ∑ 2^(−ℓ) = 1 yields coin width N − 1"},
    {"source": "M17-T1", "target": "XE10-T3", "type": "contrasts", "label": "Kraft guarantees existence for lengths, not arbitrary words"},

    {"source": "M18-T3", "target": "XE08-T3", "type": "depends_on", "label": "Supplies lower bound NH(S) in the redundancy sandwich"},
    {"source": "M01-T1", "target": "XE08-T3", "type": "depends_on", "label": "Huffman optimality ensures C_Huff ≤ C_total"},
    {"source": "XM07-T2", "target": "XE09-T2", "type": "depends_on", "label": "KL penalty explains negative ASCII savings on skewed tables"},
    {"source": "M18-T3", "target": "E19-T3", "type": "contrasts", "label": "Probabilistic entropy bound vs. finite pigeonhole counting"},
    {"source": "M18-T2", "target": "XM06-T2", "type": "generalizes", "label": "Lifts division-free count factoring from order 0 to order 1"},

    {"source": "M18-T3", "target": "XM06-T1", "type": "generalizes", "label": "Upgrades memoryless H₀ to order-1 Markov H₁"},
    {"source": "XM06-C1", "target": "V16-T1", "type": "generalizes", "label": "Generalizes fixed order-1 to variable-order PPM-C"},
    {"source": "XM06-C1", "target": "XH07-T2", "type": "generalizes", "label": "Generalizes fixed Markov to exact Bayesian tree mixtures"},
    {"source": "V16-T1", "target": "XH07-T2", "type": "contrasts", "label": "Escape-heuristic blending (PPM-C) vs. exact mixture (CTW)"},

    {"source": "M01-T1", "target": "M02-T2", "type": "depends_on", "label": "Canonicalization preserves Huffman optimality verbatim"},
    {"source": "M01-T1", "target": "V02-T1", "type": "generalizes", "label": "Adds maximum depth ceiling L_max to optimal Huffman"},
    {"source": "M01-T1", "target": "V19-L1", "type": "generalizes", "label": "Adds lexicographic key-order constraint to prefix trees"},
    {"source": "M01-T1", "target": "XH08-T1", "type": "generalizes", "label": "Sibling Property characterizes optimal Huffman dynamically"},
    {"source": "M01-L1", "target": "V19-T2", "type": "proves", "label": "Same internal-weight sum yields Garsia–Wachs Phase 1 cost"},

    {"source": "XE10-T1", "target": "XE09-T1", "type": "depends_on", "label": "Verified prefix-freeness guarantees injective encoding Λ"},
    {"source": "XE09-T1", "target": "M03-T1", "type": "depends_on", "label": "Injective prefix code induces deterministic Mealy decoder"},
    {"source": "M02-T1", "target": "XM08-T1", "type": "generalizes", "label": "Groups canonical codes by length into intervals I_ℓ"},
    {"source": "M03-T2", "target": "XM08-T2", "type": "generalizes", "label": "Upgrades lazy 8-bit block cache to 3-round doubling-DP"},

    {"source": "E19-T1", "target": "M17-T2", "type": "contrasts", "label": "Twin exposures of u64 overflow and 53-bit binary64 failure"},
]


GUIDED_TOURS: list[dict] = [
    {
        "id": "tour-backbone",
        "title": "1. The Backbone: Kraft → Shannon → Huffman",
        "description": "Follow the classical spine from McMillan's power trick and ln(u) ≤ u−1 through Shannon's bound, the ceiling sandwich, and Huffman's greedy optimality.",
        "nodes": ["PRF-MCMILLAN", "M17-T1", "PRF-LOG-INEQ", "M18-T3", "XE08-T2", "M01-L1", "M01-T1", "XE08-T3"],
    },
    {
        "id": "tour-precision",
        "title": "2. Why IEEE 754 and 64-Bit Integers Fail Silently",
        "description": "Tour the five precision hazards uncovered across these IEEE papers: basis points, Kraft at (1,1,55), power-of-two ceilings, signed zero, and CTW underflow.",
        "nodes": ["PRF-EXACT-INT", "E19-T1", "M17-T2", "XE08-T1", "M18-T2", "XH07-C1"],
    },
    {
        "id": "tour-rfc1951",
        "title": "3. From Huffman Trees to Wire-Speed RFC 1951 Decoders",
        "description": "Trace how gzip, PNG, and Brotli move from Huffman lengths through Package-Merge and dyadic tiles to pointer-free and byte-aligned DFA decoders.",
        "nodes": ["M01-T1", "M01-T2", "V02-T1", "V02-T2", "M02-L1", "M02-T1", "XM08-T1", "XM08-C1", "M03-T2", "XM08-T2"],
    },
    {
        "id": "tour-adaptive",
        "title": "4. Context, KL Mismatch & Universal Adaptive Coding",
        "description": "Discover how compressors beat zeroth-order entropy via Markov conditioning, KL divergence, PPM-C full exclusion, universal CTW, and dynamic FGK.",
        "nodes": ["M18-T1", "XM07-T1", "XM07-T2", "XM06-T1", "XM06-T2", "V16-T1", "V16-T2", "XH07-T1", "XH07-T2", "XH08-T1", "XH08-T2"],
    },
]
