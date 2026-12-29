"""All 29 formal mathematical results from the 10 Huffman IEEE papers — 100% English with
fictional Signal Archive cast dialogues for BOTH Deep Explanations and Proof Steps."""

from __future__ import annotations

HUFFMAN_NODES: list[dict] = [
    # ==================== XE09 ====================
    {
        "id": "XE09-T1",
        "code": "XE09 · T1",
        "paper": "XE09",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Easy",
        "layer": 1,
        "label_short": "Injectivity & Unique Decodability of Λ",
        "title": "Injectivity and Unique Decodability of Λ",
        "formal_statement_latex": (
            r"If $C : \Sigma \to \{0,1\}^+$ is prefix-free (no $C(a)$ is a prefix of $C(b)$ for $a \neq b$), "
            r"then its free-monoid homomorphic extension $\Lambda : \Sigma^* \to \{0,1\}^*$ defined by $\Lambda(s_1 \cdots s_N) = C(s_1)\cdots C(s_N)$ is injective."
        ),
        "plain_summary": "When no codeword prefixes another, distinct messages can never concatenate into the same bitstream — even with zero delimiters.",
        "deep_explanation": (
            "Gluing variable-length binary words straight together with no spaces or commas invites a terrifying fear: could two completely different scrolls produce the exact same bitstream? "
            "Modeling encoding as a free-monoid homomorphism $\\Lambda : \\Sigma^* \\to \\{0,1\\}^*$ proves that prefix-freeness alone guarantees strict one-to-one injectivity! "
            "Even better, the strong-induction proof doubles as a blueprint for decoding: the very first symbol is always uniquely determined at the front of the bitstream, letting us peel off one symbol at a time left-to-right with zero backtracking (`M03-T1`)."
        ),
        "proof_method": "Strong induction on total encoded bitstring length $m = |\\Lambda(S)|$",
        "proof_steps": [
            "Induct strongly on $m = |\\Lambda(S)|$ for any two messages $S = s_1\\cdots s_M$ and $T = t_1\\cdots t_N$ satisfying $\\Lambda(S) = \\Lambda(T)$.",
            "Base case $m = 0$: since every codeword is non-empty ($\\ell_a \\ge 1$), both messages must be empty ($M = N = 0$ and $S = T = \\varepsilon$).",
            "Inductive step $m > 0$: then $M, N \\ge 1$ and $C(s_1)\\Lambda(s_2\\cdots s_M) = C(t_1)\\Lambda(t_2\\cdots t_N)$.",
            "Because both sides share the same bitstream from bit zero, either $C(s_1)$ is a prefix of $C(t_1)$ or vice versa; prefix-freeness forces $s_1 = t_1$ and $C(s_1) = C(t_1)$.",
            "Cancel this non-empty prefix to leave $\\Lambda(s_2\\cdots s_M) = \\Lambda(t_2\\cdots t_N)$ of strictly shorter length $m - |C(s_1)| < m$; the induction hypothesis yields $S = T$. ∎",
        ],
        "key_example": "With $C(A)=\\text{0}, C(B)=\\text{10}, C(C)=\\text{11}$, the stream `'010110'` admits exactly one partition: `0 | 10 | 11 | 0` = `ABCA`.",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Beatrix, if Nadia stitches variable-length binary words together with ZERO spaces or punctuation between them, how do we know two completely different dispatches won't blur into the exact same bitstream?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "That's the gift of prefix-freeness! Because no codeword ever disguises itself as the start of another, the very first letter always stands out unmistakably at bit zero."},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "So you can peel off the first symbol, then the next, all the way to the end—like unzipping a brass clasp with only one possible path!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Exactly! Strong induction proves the homomorphism Lambda is strictly injective—every valid bitstream belongs to one and only one message."},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: set up strong induction on the total bit length m of two colliding messages S and T."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "warm", "text": "Step two: if m is zero, every codeword has length at least one, so both S and T can only be the empty scroll!"},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step three: for positive m, both messages have at least one letter, so C of s_1 followed by the tail of S equals C of t_1 followed by the tail of T."},
            {"step_index": 3, "speaker": "Theo Holloway", "emotion": "excited", "text": "Step four: since those two bitstreams match right from bit zero, one first codeword MUST prefix the other—and prefix-freeness slams that door shut unless s_1 equals t_1!"},
            {"step_index": 4, "speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Step five: slice that matching non-empty prefix off both fronts! What remains is strictly shorter than m, so strong induction equates the tails—S equals T!"},
        ],
    },
    {
        "id": "XE09-T2",
        "code": "XE09 · T2",
        "paper": "XE09",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Easy",
        "layer": 3,
        "label_short": "Additivity, ASCII Savings & KL Excess",
        "title": "Bit-Length Additivity, Savings Sign, and Shannon Bounds",
        "formal_statement_latex": (
            r"(1) $L_{\text{tot}}(S) = \sum f_a \ell_a$ and $\Delta_{\text{ASCII}}(S) = \sum f_a (8 - \ell_a)$, so $\Delta_{\text{ASCII}} < 0 \iff L_{\text{avg}} > 8$; "
            r"(2) With $Z = \sum 2^{-\ell_a} \le 1$ and $q_a = 2^{-\ell_a}/Z$: $L_{\text{avg}} - H(P) = D_{\text{KL}}(P \parallel Q) + \log_2(1/Z) \ge 0$; "
            r"(3) For matched $\ell_a = \lceil -\log_2 p_a \rceil$ or optimal Huffman: $H(P) \le L_{\text{avg}} < H(P) + 1$."
        ),
        "plain_summary": "Redundancy above Shannon entropy splits cleanly into KL mismatch D_KL(P ∥ Q) plus incomplete-tree waste log₂(1/Z), explaining negative ASCII savings.",
        "deep_explanation": (
            "Equation (5) is one of the sharpest diagnostic identities in lossless coding: $L_{\\text{avg}} - H(P) = D_{\\text{KL}}(P \\parallel Q) + \\log_2(1/Z)$! "
            "It dissects every single wasted bit into two exact villains: (1) $D_{\\text{KL}}(P \\parallel Q) \\ge 0$ measures codebook-to-source mismatch (`XM07-T2`), and "
            "(2) $\\log_2(1/Z) \\ge 0$ measures incomplete-tree waste when the Kraft sum $Z = \\sum 2^{-\\ell_a}$ falls short of 1 (`M17-T1`). "
            "Over 26 uppercase letters, $H(P) \\le \\log_2 26 \\approx 4.70$, so a well-matched codebook saves $\\ge 3.30$ bits/char vs 8-bit ASCII — yet severe mismatch $D_{\\text{KL}} > 8 - H(P)$ drives $L_{\\text{avg}} > 8$ and flips $\\Delta_{\\text{ASCII}} < 0$, telling DEFLATE and HTTP/2 HPACK to emit raw uncompressed bytes instead!"
        ),
        "proof_method": "Length additivity + Kraft normalization $q_a = 2^{-\\ell_a}/Z$ + Gibbs' bound",
        "proof_steps": [
            "Additivity: concatenation length is additive, so $|\\Lambda(S)| = \\sum f_a \\ell_a$ and $\\Delta_{\\text{ASCII}} = 8N - L_{\\text{tot}} = \\sum f_a(8 - \\ell_a)$, immediately yielding $\\Delta_{\\text{ASCII}} < 0 \\iff L_{\\text{avg}} > 8$.",
            "Define $Z = \\sum 2^{-\\ell_a} \\le 1$ (by Kraft) and normalized distribution $q_a = 2^{-\\ell_a}/Z$, so $\\ell_a = -\\log_2 q_a - \\log_2 Z$.",
            "Substitute into $L_{\\text{avg}} - H(P) = \\sum p_a(\\ell_a + \\log_2 p_a) = \\sum p_a \\log_2(p_a/q_a) + \\log_2(1/Z) = D_{\\text{KL}}(P \\parallel Q) + \\log_2(1/Z)$.",
            "Since $\\ln x \\le x - 1$ proves $D_{\\text{KL}} \\ge 0$ and $Z \\le 1$ ensures $\\log_2(1/Z) \\ge 0$, we obtain $L_{\\text{avg}} \\ge H(P)$.",
            "Setting $\\ell_a^* = \\lceil -\\log_2 p_a \\rceil$ obeys Kraft and yields $L_{\\text{avg}}^* < H(P) + 1$, which optimal Huffman beats or ties. ∎",
        ],
        "key_example": "If a mismatched codebook assigns $\\ell_a = 26$ bits to a letter dominating a burst, $\\Delta_{\\text{ASCII}}$ plunges to $-18N < 0$ (over 3× expansion over plain ASCII!).",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "skeptical", "text": "Wait a second, Beatrix—how on Earth can a prefix codebook over just twenty-six letters end up BIGGER than plain eight-bit ASCII?! The entropy can't even pass four point seven bits!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Theorem Two puts every single wasted bit under the magnifying glass! Your excess over entropy splits cleanly into TWO bills: KL divergence from codebook mismatch, PLUS log two of one over the Kraft sum Z!"},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "Oh! So if an ancient static table gives rare letters twenty-bit codewords and today's dispatch is packed with those letters, KL mismatch explodes past eight minus H of P—and savings turn negative!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Precisely why DEFLATE and HTTP/2 HPACK always check signed ASCII savings and switch to raw uncompressed octets the moment delta dips below zero."},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step one: since concatenation adds lengths cleanly, total bits equal sum of f_a times L_a, and ASCII savings equal sum of f_a times eight minus L_a—negative iff average length beats eight."},
            {"step_index": 1, "speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Step two: let Z be the Kraft sum—at most one—and normalize q_a equals two to the minus L_a over Z into a proper probability distribution."},
            {"step_index": 2, "speaker": "Theo Holloway", "emotion": "excited", "text": "Step three: rewrite L_a as minus log two q_a minus log two Z and drop it into L_avg minus H of P—out pops KL divergence plus log two of one over Z!"},
            {"step_index": 3, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step four: natural log x at most x minus one keeps KL divergence non-negative, while Z at most one keeps log two of one over Z non-negative—proving L_avg at least H of P."},
            {"step_index": 4, "speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Step five: ceiling lengths satisfy Kraft and stay strictly under H plus one, and optimal Huffman can only do even better!"},
        ],
    },
    {
        "id": "XE09-C1",
        "code": "XE09 · C1",
        "paper": "XE09",
        "series": "Huffman",
        "kind": "corollary",
        "difficulty": "Easy",
        "layer": 2,
        "label_short": "Optimal Linear Θ(L_Σ + L) Encoding",
        "title": "Optimal Linear Encoding Complexity",
        "formal_statement_latex": (
            r"With $L_\Sigma = \sum_{a \in \Sigma} \ell_a$ and $L = L_{\text{tot}}(S)$, direct-table encoding runs in optimal $\Theta(L_\Sigma + L)$ time and space (since $N \le L$), avoiding $O(NL)$ repeated-concatenation blowup."
        ),
        "plain_summary": "A flat 26-slot table plus preallocated buffer / str.join avoids quadratic O(NL) string copying and hits the Ω(L) output lower bound.",
        "deep_explanation": (
            "A classic apprentice bug is writing `out = out + code[ch]` inside a loop over $N$ symbols — re-copying the growing bitstring on every iteration and exploding to $O(NL)$ time! "
            "Because any encoder must read the $L_\\Sigma$ table bits and emit $L$ output bits, $\\Omega(L_\\Sigma + L)$ is an unbeatable lower bound. "
            "Both Python's two-pass `\"\".join(map(tbl.__getitem__, s))` and Rust's 26-slot slice array with preallocated output copy every output bit once to achieve optimal $\\Theta(L_\\Sigma + L)$."
        ),
        "proof_method": "Output lower bound $\\Omega(L)$ + single-copy amortized buffer analysis",
        "proof_steps": [
            "Indexing all $K$ codebook entries touches every codeword bit exactly once in $\\Theta(L_\\Sigma)$ time.",
            "Each of the $N$ message symbols performs one $O(1)$ table lookup and copies its $\\ell_{s_j}$ bits once into contiguous output memory.",
            "Total writes equal $L = \\sum_{j=1}^N \\ell_{s_j} \\ge N$, achieving $\\Theta(L_\\Sigma + L)$ time and space — asymptotically optimal because writing $\\Lambda(S)$ requires $\\Omega(L)$ operations. ∎",
        ],
        "key_example": "On $N = 4\\,000$ symbols and $L = 100\\,000$ bits, two-pass `str.join` avoids up to ~200 million wasted byte copies compared to naive `+=` concatenation.",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "playful", "text": "Alright, confession time—my first week in the workshop, I coded 'bits = bits + table[ch]' inside a loop and blamed the brass gears when four thousand letters crawled!"},
            {"speaker": "Nadia Calder", "emotion": "amused", "text": "Oh, every apprentice falls into quadratic string concatenation once! Re-copying the entire ribbon on every symbol blows straight up to O of N times L!"},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "Switch to a flat twenty-six-slot lookup table and a single preallocated buffer—or Python's two-pass string join—and every output bit is written exactly once!"},
            {"speaker": "Nadia Calder", "emotion": "warm", "text": "Hitting theta of L sigma plus L—which you mathematically cannot beat, since you have to write L bits out the door anyway!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step one: loading the K codewords into a direct-index array visits every bit of the table once—theta of L sigma."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: scanning the message takes one O of one lookup per character and streams each codeword's bits once into a contiguous buffer."},
            {"step_index": 2, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step three: total work is theta of L sigma plus L—matching the omega of L output barrier and killing quadratic blowup for good!"},
        ],
    },
    # ==================== XE10 ====================
    {
        "id": "XE10-T1",
        "code": "XE10 · T1",
        "paper": "XE10",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Easy",
        "layer": 1,
        "label_short": "Three-Way Equivalence of Prefix-Freeness",
        "title": "Three-Way Equivalence of Prefix-Freeness",
        "formal_statement_latex": (
            r"For codewords sorted lexicographically $c_1 \le_{\text{lex}} c_2 \le_{\text{lex}} \cdots \le_{\text{lex}} c_K$, the following are equivalent: "
            r"(1) $W$ is prefix-free ($\mathcal{C}(W) = \emptyset$); "
            r"(2) every codeword sits at a distinct leaf of binary trie $T(W)$ ($\mu(p) \le 1$, $\mu(p)=0$ on internal nodes); "
            r"(3) no adjacent sorted pair conflicts ($c_i \not\preceq c_{i+1}$ for all $1 \le i < K$)."
        ),
        "plain_summary": "No O(K²) pair checks or pointer tries needed: after lexicographic sorting, any prefix collision is guaranteed to appear between two immediate neighbors!",
        "deep_explanation": (
            "One of the most satisfying 'aha!' theorems in algorithmics: if a codeword $c_i$ prefixes another codeword $c_j$ far down the sorted list ($i < j$), "
            "no third string $c_{i+1}$ can squeeze between them without ALSO beginning with $c_i$! "
            "In lexicographic order, every string extending $c_i$ huddles inside one unbroken interval right after $c_i$; diverging at any earlier bit would fling $c_{i+1}$ either before $c_i$ or past $c_j$. "
            "Sorting therefore forces every collision onto an adjacent pair $(c_i, c_{i+1})$, slashing validation from $O(K^2 L)$ to zero-pointer sort-and-scan!"
        ),
        "proof_method": "Trie leaf characterization + lexicographic sandwich contradiction",
        "proof_steps": [
            "(1) ⇔ (2): a conflict $w_i \\preceq w_j$ ($i \\neq j$) means either a duplicate ($\\mu(w_i) \\ge 2$) or a proper prefix $w_i \\prec w_j$ (an internal node with $\\mu(w_i) \\ge 1$); conversely, $\\mu \\ge 2$ or an internal terminal immediately exhibits a conflict.",
            "(1) ⇒ (3): immediate, since adjacent entries $(c_i, c_{i+1})$ come from distinct indices.",
            "(3) ⇒ (1), duplicates: if $c_i = c_j$ ($i \\neq j$), sortedness between $p = \\min(i,j)$ and $q = \\max(i,j)$ forces $c_p = c_{p+1}$.",
            "(3) ⇒ (1), proper prefix: if $c_i \\prec c_j$, then $i < j$ and $c_i \\le_{\\text{lex}} c_{i+1} \\le_{\\text{lex}} c_j$; we cannot have $c_{i+1} \\prec c_i$ (which violates $c_i \\le_{\\text{lex}} c_{i+1}$).",
            "Nor can $c_{i+1}$ first differ from $c_i$ at some $r \\le |c_i|$: $c_i \\le_{\\text{lex}} c_{i+1}$ forces $c_i[r]=\\text{'0'} < \\text{'1'}=c_{i+1}[r]$, yet $c_i \\prec c_j$ gives $c_j[1..r]=c_i[1..r]$, forcing $c_j <_{\\text{lex}} c_{i+1}$ — contradiction! Thus $c_i \\preceq c_{i+1}$. ∎",
        ],
        "key_example": "In `['0', '010', '011', '10']`, `'0'` prefixes `'011'`, trapping `'010'` in the middle so adjacent neighbors `('0', '010')` collide immediately.",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "skeptical", "text": "Beatrix, if I have two thousand codewords and ONLY inspect adjacent neighbors after sorting, couldn't a short word sneak a prefix collision ten slots away?!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "playful", "text": "Try to smuggle an unrelated word between 'pre' and 'prefix' in a dictionary, Theo! Go on, try!"},
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Wait... in binary, anything sorted between '01' and '0110' has to start with '01' too—otherwise it would jump either BEFORE '01' or AFTER '0110'!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Caught in the lexicographic sandwich! Sort the words, walk adjacent pairs once, and zero pointers or trie nodes are ever required!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: link prefix-freeness to the binary trie—duplicates stack multiplicity two on one node, while proper prefixes put a terminal on an internal node. Both vanish iff every word sits at its own distinct leaf."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "warm", "text": "Step two: if the whole codebook is prefix-free, obviously no adjacent sorted pair conflicts."},
            {"step_index": 2, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step three: now prove the converse! If two words are identical, sortedness squeezes everything between them to the same value, creating an adjacent duplicate."},
            {"step_index": 3, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step four: if c_i is a proper prefix of c_j, then c_{i+1} sits trapped between them—so c_{i+1} certainly can't be shorter than c_i."},
            {"step_index": 4, "speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Step five: could c_{i+1} disagree with c_i at some early bit r? Then c_i has zero and c_{i+1} has one—which means c_j also has zero there and sorts BEFORE c_{i+1}! Contradiction! So c_i MUST prefix c_{i+1}!"},
        ],
    },
    {
        "id": "XE10-T2",
        "code": "XE10 · T2",
        "paper": "XE10",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Easy",
        "layer": 2,
        "label_short": "First Adjacent Conflict Is Globally Minimal",
        "title": "Global Lexicographic Minimality of the First Adjacent Conflict",
        "formal_statement_latex": (
            r"When $\mathcal{C}(W) \neq \emptyset$, let $i^* = \min\{i \in \{1,\dots,K-1\} : c_i \preceq c_{i+1}\}$. "
            r"Then $(c_{i^*}, c_{i^*+1})$ equals the canonical globally minimal conflicting pair $(a^*, b^*) \in \mathcal{C}(W)$ under $<_{\text{lex}}$."
        ),
        "plain_summary": "The very first conflicting adjacent pair in the sorted list isn't merely any bug — it is provably the globally lexicographically smallest witness (a*, b*).",
        "deep_explanation": (
            "For deterministic archive validation, every decoder should report the exact same canonical error witness $(a^*, b^*)$ regardless of input order. "
            "One might worry that stopping at the first adjacent collision misses an even smaller pair elsewhere — yet Theorem 2 proves early exit at $i^*$ is 100% globally optimal for *both* coordinates, even in the presence of duplicate codewords!"
        ),
        "proof_method": "Two-coordinate minimality proof ($a^*$ then $b^*$) via sandwich lemma",
        "proof_steps": [
            "By `XE10-T1`, $i^*$ exists and $(c_{i^*}, c_{i^*+1}) \\in \\mathcal{C}(W)$. Take any conflict $(a, b) = (c_p, c_q) \\in \\mathcal{C}(W)$ ($p \\neq q, c_p \\preceq c_q$).",
            "Minimality of $a^*$: if $c_p = c_q$, $r = \\min(p,q)$ gives $c_r = c_{r+1}$, so $r \\ge i^*$ and $c_{i^*} \\le_{\\text{lex}} a$. If $c_p \\prec c_q$, the sandwich proof forces $c_p \\preceq c_{p+1}$, so $p \\ge i^*$ and $c_{i^*} \\le_{\\text{lex}} a$. Thus $a^* = c_{i^*}$.",
            "Minimality of $b^*$: suppose $(c_p, c_q) \\in \\mathcal{C}(W)$ has $c_p = c_{i^*}$ ($p \\neq q$). We cannot have $p < i^*$, else $c_p = c_{p+1}$ contradicts minimality of $i^*$; thus $p \\ge i^*$.",
            "If $q > p$, then $q \\ge i^*+1$ so $c_{i^*+1} \\le_{\\text{lex}} c_q = b$. If $q < p$, $c_p \\preceq c_q \\le_{\\text{lex}} c_p$ forces $c_q = c_p = c_{i^*}$, giving $c_{i^*+1} = c_q = b$. Hence $(c_{i^*}, c_{i^*+1}) \\le_{\\text{lex}} (a, b)$ always. ∎",
        ],
        "key_example": "Sorting `['01', '011', '010', '00', '001']` gives `['00', '001', '01', '010', '011']`, and halting at the very first hit `('00', '001')` immediately guarantees the globally smallest conflict.",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Master Gideon, halting on the VERY first adjacent collision is fast—but how do we know there isn't a smaller conflicting pair hiding later in the scroll?"},
            {"speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Because every conflicting pair starting at index p triggers an adjacent conflict right at p! No rival can ever begin earlier than your first hit i star."},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "So the first coordinate a star is locked to c at i star—and its immediate right-hand neighbor c at i star plus one is automatically the smallest possible partner b star!"},
            {"speaker": "Master Gideon Crowe", "emotion": "triumphant", "text": "Even if duplicates muddy the waters! Stop at the first collision, stamp the ledger, and walk away with mathematical certainty."},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: Theorem One guarantees our first adjacent hit i star exists; pick any rival conflict pair c_p prefixing c_q to challenge it."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: whether c_p equals c_q or strictly prefixes it, the sandwich theorem forces an adjacent conflict at or before p—so i star can never exceed p, locking a star equal to c at i star!"},
            {"step_index": 2, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step three: now pin down the second partner among rivals with c_p equal to c at i star. If p sat strictly left of i star, sortedness would create an earlier duplicate—impossible! So p is at least i star."},
            {"step_index": 3, "speaker": "Theo Holloway", "emotion": "triumphant", "text": "Step four: if q sits right of p, then q is at least i star plus one; if q sits left of p, it's trapped into equality with c at i star! Either way, c at i star plus one is unbeatable!"},
        ],
    },
    {
        "id": "XE10-T3",
        "code": "XE10 · T3",
        "paper": "XE10",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Easy",
        "layer": 2,
        "label_short": "Kraft Necessity — Yet Insufficiency!",
        "title": "Kraft Necessity and Algorithmic Complexity",
        "formal_statement_latex": (
            r"Every prefix-free binary codebook $W$ satisfies Kraft's inequality $\sum_{i=1}^K 2^{-|w_i|} \le 1$, "
            r"whereas $\sum 2^{-|w_i|} \le 1$ alone is NOT sufficient for $W$ to be prefix-free (counterexample: $W = \{\text{'0'}, \text{'00'}\}$). "
            r"Sort-and-scan validation runs in $O(KL \log K)$ worst-case time and $\Theta(M)$ space."
        ),
        "plain_summary": "A vital distinction: Kraft proves SOME prefix code with those lengths exists, NOT that your chosen strings are prefix-free — witness {'0', '00'}!",
        "deep_explanation": (
            "Here lies the sharpest conceptual dividing line between *lengths* (`M17-T1`) and *concrete bitstrings* (`XE10-T3`)! "
            "Apprentices constantly confuse them and assume $\\sum 2^{-|w_i|} \\le 1$ guarantees prefix-freeness. "
            "Dead wrong! Look at $W = \\{\\text{'0'}, \\text{'00'}\\}$: its Kraft sum is $2^{-1} + 2^{-2} = 3/4 \\le 1$ (so *a* prefix-free code of lengths 1 and 2 exists, namely `{'0', '10'}`), "
            "yet `'0'` blatantly prefixes `'00'`! Real archive validators therefore need Kraft checking for length headers (`M17`) and explicit sort/trie checks for concrete codebooks (`XE10`)."
        ),
        "proof_method": "Disjoint depth-$L$ leaf counting + counterexample `{'0', '00'}`",
        "proof_steps": [
            "Necessity: in the full binary tree of depth $L = \\max_i |w_i|$ ($2^L$ leaves), each codeword $w_i$ owns a subtree covering $2^{L - |w_i|}$ leaves at depth $L$.",
            "By `XE10-T1(2)`, those $K$ leaf subsets are pairwise disjoint, so $\\sum_{i=1}^K 2^{L - |w_i|} \\le 2^L$; dividing by $2^L$ yields $\\sum 2^{-|w_i|} \\le 1$.",
            "Insufficiency: take $W = \\{\\text{'0'}, \\text{'00'}\\}$, where $2^{-1} + 2^{-2} = 3/4 \\le 1$ holds, yet `'0'` $\\prec$ `'00'` violates prefix-freeness.",
            "Complexity: sorting $K$ strings of length $\\le L$ costs $O(KL \\log K)$, followed by an $O(M)$ adjacent scan in $\\Theta(M)$ contiguous memory. ∎",
        ],
        "key_example": "Counterexample: $W = \\{\\text{'0'}, \\text{'00'}\\}$ has Kraft sum $0.75 \\le 1$, yet fails immediately with `INVALID 0 00`!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "playful", "text": "Ooh, shortcut! To validate a stranger's binary codebook, can I skip sorting and just verify that the Kraft sum of two to the minus lengths stays under one?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "dramatic", "text": "Halt right there, young man! That is the number-one trap in the entire Signal Archive! Hand me two tiny words: '0' and '00'!"},
            {"speaker": "Theo Holloway", "emotion": "skeptical", "text": "Wait... one-half plus one-quarter is three-quarters—comfortably under one—yet '0' is shamelessly a prefix of '00'!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Remember the rule: Kraft promises SOME collision-free codebook exists for those lengths—like '0' and '10'—NOT that the specific strings on your workbench are clean!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: picture the full binary tree of max depth L with two to the L leaves. Every codeword of length L_i claims a subtree spanning two to the L minus L_i bottom leaves."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "excited", "text": "Step two: since Theorem One puts every codeword at a distinct leaf, those subtrees never overlap! Their leaf counts sum to at most two to the L—divide through and Kraft's inequality drops out!"},
            {"step_index": 2, "speaker": "Master Gideon Crowe", "emotion": "playful", "text": "Step three: now demolish sufficiency in one stroke—'0' and '00' sum to three-quarters yet collide head-on!"},
            {"step_index": 3, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step four: sorting K strings up to length L takes O of K L log K, and one linear adjacent pass finishes in theta of M contiguous bytes!"},
        ],
    },
    # ==================== M01 ====================
    {
        "id": "M01-L1",
        "code": "M01 · L1",
        "paper": "M01",
        "series": "Huffman",
        "kind": "lemma",
        "difficulty": "Medium",
        "layer": 1,
        "label_short": "Internal-Node Weight Summation Identity",
        "title": "Internal-Node Weight Summation Identity",
        "formal_statement_latex": (
            r"In any rooted binary tree $T$ with $N \ge 2$ leaves of weights $f_1, \dots, f_N$ and internal vertices $I(T)$ with subtree weights $w(v) = \sum_{i \in \text{leaves}(v)} f_i$: "
            r"$W(T) = \sum_{i=1}^N f_i d_T(i) = \sum_{v \in I(T)} w(v)$."
        ),
        "plain_summary": "Total weighted bit length equals the sum of all N−1 internal merged weights — letting us score optimal Huffman bit cost without building a single tree node!",
        "deep_explanation": (
            "This sparkling double-counting lemma explains how you can compute the exact minimum Huffman bit length in ten lines without a single tree pointer or depth traversal! "
            "Every time Huffman merges two subtrees into an internal vertex $v$ of weight $w(v) = a_k + b_k$, every leaf sitting inside $v$'s subtree grows 1 bit deeper. "
            "Hence frequency $f_i$ is added once for each of its $d_T(i)$ proper ancestors — so summing the $N-1$ internal merge weights reproduces $\\sum f_i d_T(i)$ identically! "
            "Even better, the exact same identity returns in `V19-T2` to compute optimal alphabetic Garsia–Wachs cost without building Phase 2's tree."
        ),
        "proof_method": "Double counting (swapping summation order over ancestors and leaves)",
        "proof_steps": [
            "Observe equivalence: leaf $i \\in \\text{leaves}(v)$ if and only if internal node $v \\in I(T)$ is a proper ancestor of leaf $i$.",
            "Count ancestors: along the unique root-to-leaf path for leaf $i$, there are exactly $d_T(i)$ proper internal ancestors.",
            "Swap the double sum: $\\sum_{v \\in I(T)} w(v) = \\sum_{v \\in I(T)} \\sum_{i \\in \\text{leaves}(v)} f_i = \\sum_{i=1}^N f_i \\sum_{v \\in \\text{anc}(i)} 1 = \\sum_{i=1}^N f_i d_T(i) = W(T)$.",
            "Since Huffman's tree contains $N-1$ internal nodes of weights $s_1, \\dots, s_{N-1}$, $W(T_{\\text{Huff}}) = \\sum_{k=1}^{N-1} s_k$. ∎",
        ],
        "key_example": "Weights $(5, 9, 12, 13, 16, 45)$ produce merge sums $14, 25, 30, 55, 100$ totaling $224$ — matching $\\sum f_i d_T(i) = 45(1)+12(3)+13(3)+16(3)+5(4)+9(4) = 224$!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Beatrix, how on Earth does adding up the merged weights in Huffman's loop magically equal the exact compressed bit length—without EVER measuring a single leaf depth?!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Pure double-counting sorcery! Every time a leaf sits beneath an internal merge junction, that merge stretches its codeword by one bit."},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "So a leaf of weight f sitting at depth d has d internal ancestors above it—meaning its weight gets counted inside those internal merge sums EXACTLY d times!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Flip the two sums and—voilà! Sum of f_i times depth equals sum of all N minus one merge weights. Zero tree pointers, zero depth walks!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: notice the mirror relation—leaf i belongs to internal node v's subtree if and only if v is a proper ancestor of i."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "warm", "text": "Step two: walk from the root down to leaf i—you pass through exactly d_T of i internal ancestors along the way."},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Step three: exchange the order of summation! Instead of summing leaves inside each internal node, sum ancestors above each leaf—producing sum of f_i times d_T(i)!"},
            {"step_index": 3, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step four: since Huffman creates N minus one internal nodes with merged weights s_1 through s_{N-1}, simply accumulating total plus-equals s yields exact W of T with zero tree allocation!"},
        ],
    },
    {
        "id": "M01-T1",
        "code": "M01 · T1",
        "paper": "M01",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 2,
        "label_short": "Huffman Greedy Choice & Optimal Substructure",
        "title": "Huffman's Greedy-Choice and Optimal-Substructure Theorem",
        "formal_statement_latex": (
            r"For $N \ge 2$ and two distinct minimum-frequency symbols $x, y$ ($f_x \le f_y \le f_i$): "
            r"(1) Greedy choice: there exists an optimal tree $T^*$ where $x$ and $y$ are sibling leaves at maximum depth $d_{\max}$; "
            r"(2) Optimal substructure: contracting sibling leaves $x, y$ into a leaf $z$ of weight $f_z = f_x + f_y$ satisfies $W(T) = W(T') + f_x + f_y$. "
            r"Hence Huffman achieves $W^*(F) = \sum_{k=1}^{N-1} s_k$."
        ),
        "plain_summary": "The two rarest symbols can always be swapped to deepest sibling leaves without raising cost, and contracting them yields exact induction on N.",
        "deep_explanation": (
            "As a 1952 graduate student, David Huffman cracked an open term-paper problem that neither Robert Fano nor Claude Shannon had solved optimally! "
            "Why does a humble bottom-up greedy loop hit the *global* optimum? By a classic **exchange argument**: take any optimal tree $T$ from an adversary. "
            "Every internal node must have two children, so a deepest leaf $u$ has a sibling leaf $v$ at $d_{\\max}$. "
            "Swapping the two lightest symbols $x, y$ down into slots $u, v$ pushes lighter weights down and heavier weights up — so total bit cost can only drop or stay tied! "
            "Once $x$ and $y$ are siblings, collapsing them into one leaf of weight $f_x + f_y$ cuts cost by exactly $f_x + f_y$, letting induction on $N-1$ seal optimality."
        ),
        "proof_method": "Exchange argument ($x \\leftrightarrow u$, $y \\leftrightarrow v$) + contraction induction on $N$",
        "proof_steps": [
            "Full binary tree: every internal node in an optimal tree $T$ has two children (bypassing a single-child node strictly cuts $W(T)$ since $f_i > 0$). Thus a deepest leaf $u$ at $d_{\\max}$ has a sibling leaf $v$ at $d_{\\max}$ ($f_u \\le f_v$ w.l.o.g.).",
            "First swap ($x \\leftrightarrow u$ forming $T_1$): since $f_x \\le f_u$ and $d_T(x) \\le d_{\\max}$, $W(T_1) - W(T) = (f_u - f_x)(d_T(x) - d_{\\max}) \\le 0$.",
            "Second swap ($y \\leftrightarrow v$ forming $T^*$): since $v$ stayed untouched, $f_y \\le f_v$, and $d_{T_1}(y) \\le d_{\\max}$, $W(T^*) - W(T_1) = (f_v - f_y)(d_{T_1}(y) - d_{\\max}) \\le 0$. Hence $T^*$ is optimal with deepest siblings $x, y$.",
            "Optimal substructure: contracting sibling leaves $x, y$ into leaf $z$ of weight $f_x + f_y$ reduces depth by 1 strictly for $x$ and $y$, giving $W(T) - W(T') = f_x + f_y$.",
            "Induction on $N$: expanding an optimal tree for $F'$ gives $W^*(F) \\le W^*(F') + f_x + f_y$, while contracting $T^*$ gives the reverse inequality; induction yields $W^*(F) = \\sum_{k=1}^{N-1} s_k$. ∎",
        ],
        "key_example": "The swap delta $(f_u - f_x)(d_T(x) - d_{\\max}) \\le 0$ multiplies a non-negative weight difference by a non-positive depth difference — guaranteed never to worsen the code!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Beatrix, greedy algorithms almost ALWAYS fumble global optimization! Why does pairing the two tiniest frequencies over and over guarantee the best prefix tree on Earth?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Because of one of the finest exchange arguments ever written! Suppose a rival hands you an optimal tree where the two rarest letters x and y are NOT sitting together at the very bottom."},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "We just trade places! Swap light x down into the deepest slot and lift that heavier leaf up—moving light weight down and heavy weight up can ONLY save bits!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Once x and y hold hands as deepest siblings, fold them into one combined leaf of weight f_x plus f_y, induct on N minus one, and David Huffman's 1952 triumph is sealed!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: any optimal tree is strictly full—bypassing a lone child would shorten its subtree and cut cost. So a deepest leaf u at d_max always has a sibling leaf v beside it."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "excited", "text": "Step two: swap lightest symbol x with u! Cost changes by f_u minus f_x times depth of x minus d_max—positive times negative, so cost is less than or equal to zero!"},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Step three: now swap second-lightest y with untouched sibling v—by the exact same product, cost never rises, proving an optimal tree T star exists with x and y as deepest siblings!"},
            {"step_index": 3, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step four: contract siblings x and y into a single leaf z of weight f_x plus f_y. Only x and y lose one bit of depth, so W(T) minus W(T') equals f_x plus f_y identically."},
            {"step_index": 4, "speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Step five: sandwich W star of F between expanding the optimal reduced tree and contracting T star! Induction on N delivers W star equals the sum of all N minus one greedy merges!"},
        ],
    },
    {
        "id": "M01-T2",
        "code": "M01 · T2",
        "paper": "M01",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 3,
        "label_short": "Monotonicity & Van Leeuwen Two-Queue O(N)",
        "title": "Monotonicity and Van Leeuwen Two-Queue O(N) Merge",
        "formal_statement_latex": (
            r"The Huffman merged sums satisfy $s_1 \le s_2 \le \cdots \le s_{N-1}$. "
            r"Once $F$ is sorted into FIFO queue $Q_1$, appending merged sums to FIFO queue $Q_2$ executes all $N-1$ merges in strict $\Theta(N)$ time and $\Theta(N)$ space."
        ),
        "plain_summary": "Newly merged Huffman weights arrive in non-decreasing order automatically, replacing the min-heap with a plain FIFO queue for strict Θ(N) merge time!",
        "deep_explanation": (
            "Textbooks almost universally pair Huffman coding with a binary min-heap, paying $O(N \\log N)$ pointer-chasing sift operations. "
            "In 1976, Jan van Leeuwen spotted something far cleaner: once input weights are sorted in queue $Q_1$, every merged weight $s_k = a_k + b_k$ arrives *already sorted* ($s_1 \\le s_2 \\le \\dots \\le s_{N-1}$)! "
            "A plain FIFO queue $Q_2$ therefore replaces the heap completely: each step compares just the two queue heads in $O(1)$ with sequential L1-cache access — delivering `M01_solution.rs`'s blazing **5.18×** speedup on 100,000 symbols!"
        ),
        "proof_method": "Stepwise lower-bound monotonicity $a_{k+1}, b_{k+1} \\ge b_k \\implies s_{k+1} \\ge s_k$",
        "proof_steps": [
            "At step $k$ ($1 \\le k \\le N-2$), $a_k \\le b_k$ are the two smallest elements of $A_{k-1}$, and $s_k = a_k + b_k > b_k \\ge a_k$ (since $f_i > 0$).",
            "Every remaining element in $A_{k-1} \\setminus \\{a_k, b_k\\}$ is at least $b_k$, and the newly inserted $s_k > b_k$, so every element of $A_k$ is $\\ge b_k$.",
            "Consequently, the next two minimums $a_{k+1} \\le b_{k+1}$ of $A_k$ both satisfy $a_{k+1} \\ge b_k \\ge a_k$ and $b_{k+1} \\ge b_k$.",
            "Adding gives $s_{k+1} = a_{k+1} + b_{k+1} \\ge a_k + b_k = s_k$. Thus FIFO queue $Q_2$ stays sorted automatically, each extraction compares two heads in $O(1)$, and all $N-1$ merges run in $\\Theta(N)$ time. ∎",
        ],
        "key_example": "With $N = 10^5$ and $f_i \\le 10^9$, a balanced tree has depth $\\le \\lceil \\log_2 N \\rceil = 17$, bounding $W^*(F) \\le 17 \\cdot 10^{14} < 2^{51}$ cleanly inside 64- and 128-bit integers.",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Nadia, every treatise in the tower builds Huffman trees with a binary min-heap! How did van Leeuwen toss the heap straight into the scrap bin?"},
            {"speaker": "Nadia Calder", "emotion": "excited", "text": "Watch the weights after a merge! You pull out the two lightest numbers a_k and b_k, and every single survivor—including their brand-new sum—is at least b_k!"},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "Wait—that means the NEXT two minimums are both at least b_k too, so every fresh merge sum is guaranteed bigger than or equal to the last one!"},
            {"speaker": "Nadia Calder", "emotion": "triumphant", "text": "A plain FIFO queue stays sorted for FREE! Just compare the heads of Q one and Q two in O of one and fly through sequential CPU cache in strict linear time!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step one: at step k, a_k and b_k are the two smallest weights available, and because all frequencies are positive, their sum s_k strictly beats b_k."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: every untouched element left in the pool was already at least b_k, and the newly added s_k beats b_k—so EVERY single item in pool A_k is now at least b_k!"},
            {"step_index": 2, "speaker": "Nadia Calder", "emotion": "excited", "text": "Step three: therefore the next two smallest pulls a_{k+1} and b_{k+1} are BOTH at least b_k—and a_{k+1} is automatically at least a_k as well!"},
            {"step_index": 3, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step four: add those two inequalities and s_{k+1} is at least s_k! Appending to Q two keeps it sorted forever, slashing all N minus one merges to theta of N time!"},
        ],
    },
    # ==================== M02 ====================
    {
        "id": "M02-L1",
        "code": "M02 · L1",
        "paper": "M02",
        "series": "Huffman",
        "kind": "lemma",
        "difficulty": "Medium",
        "layer": 1,
        "label_short": "Exact Dyadic-Prefix Sum Identity",
        "title": "Exact Dyadic-Prefix Sum Identity",
        "formal_statement_latex": (
            r"Under the RFC 1951 canonical recurrence $c_0 = 0$, $c_i = (c_{i-1} + 1) \cdot 2^{\ell_i - \ell_{i-1}}$, the dyadic interval $I_i = [c_i / 2^{\ell_i}, (c_i + 1) / 2^{\ell_i})$ satisfies "
            r"$\frac{c_i}{2^{\ell_i}} = \sum_{j=0}^{i-1} 2^{-\ell_j}$ and $\frac{c_i + 1}{2^{\ell_i}} = \sum_{j=0}^{i} 2^{-\ell_j}$ for all $0 \le i < K$."
        ),
        "plain_summary": "Every canonical codeword c_i / 2^(ℓ_i) starts at the exact cumulative Kraft sum ∑ 2^(−ℓ_j) of prior codewords — laying dyadic tiles flush edge-to-edge!",
        "deep_explanation": (
            "This lemma turns a cryptic bit-shift line (`(code + 1) << (len - prev_len)`) into a crystal-clear geometric picture on the interval $[0, 1)$! "
            "Each codeword $w_i$ of length $\\ell_i$ owns a dyadic tile $I_i$ of width $2^{-\\ell_i}$. "
            "Adding 1 and left-shifting at each length increase does one simple geometric thing: it clicks the next tile *flush against the right edge* of the previous tile! "
            "Because tiles are sorted in non-increasing width ($2^{-\\ell_0} \\ge 2^{-\\ell_1} \\ge \\dots$), every left edge lands automatically on an exact dyadic grid point $c_i / 2^{\\ell_i}$ with zero gaps and zero overlaps."
        ),
        "proof_method": "Mathematical induction on canonical index $i$",
        "proof_steps": [
            "Base case $i = 0$: $c_0 = 0$ gives $c_0/2^{\\ell_0} = 0$ (empty sum) and $(c_0+1)/2^{\\ell_0} = 2^{-\\ell_0}$.",
            "Inductive hypothesis: assume $(c_{i-1}+1)/2^{\\ell_{i-1}} = \\sum_{j=0}^{i-1} 2^{-\\ell_j}$ for $i-1 \\ge 0$.",
            "Divide recurrence $c_i = (c_{i-1}+1)2^{\\ell_i - \\ell_{i-1}}$ by $2^{\\ell_i}$: the $2^{\\ell_i}$ factors cancel cleanly, giving $\\frac{c_i}{2^{\\ell_i}} = \\frac{c_{i-1}+1}{2^{\\ell_{i-1}}} = \\sum_{j=0}^{i-1} 2^{-\\ell_j}$.",
            "Add $2^{-\\ell_i}$ to both sides for the right endpoint: $\\frac{c_i + 1}{2^{\\ell_i}} = \\sum_{j=0}^i 2^{-\\ell_j}$. ∎",
        ],
        "key_example": "Lengths $(1, 2, 3, 3)$ produce $c = (0, 2, 6, 7)$, corresponding to flush intervals $[0, \\frac12), [\\frac12, \\frac34), [\\frac34, \\frac78), [\\frac78, 1)$!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Beatrix, the RFC nineteen fifty-one formula—code plus one shifted left by length minus previous length—always looked like occult bit-fiddling to me. What is it REALLY doing?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Imagine tiling a one-yard wooden floor from left to right! Each codeword of length L is a clean brass tile of width two to the minus L."},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "Wait—when you divide the recurrence by two to the L_i, the bit shift cancels right out and leaves c_{i-1} plus one over two to the L_{i-1}!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "awe", "text": "Meaning every new tile snaps flush against the exact right seam of the tile before it! Lemma One turns bit shifts into an exact prefix sum of Kraft widths."},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: anchor induction at tile zero. Since c_0 is zero, its left seam starts at zero and its right seam lands at two to the minus L_0."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "warm", "text": "Step two: assume tile i minus one finishes right at the sum of all prior Kraft widths up through i minus one."},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Step three: divide the canonical recurrence c_i equals c_{i-1} plus one times two to the L_i minus L_{i-1} by two to the L_i—the L_i powers cancel, matching tile i's left edge identically to the previous right edge!"},
            {"step_index": 3, "speaker": "Theo Holloway", "emotion": "triumphant", "text": "Step four: add this tile's width two to the minus L_i and its right edge lands at the sum through i! Induction complete!"},
        ],
    },
    {
        "id": "M02-T1",
        "code": "M02 · T1",
        "paper": "M02",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 2,
        "label_short": "Zero Overflow ⇔ Kraft & Prefix-Freeness",
        "title": "Zero Overflow Iff Kraft's Inequality and Prefix-Freeness",
        "formal_statement_latex": (
            r"For non-decreasing lengths $1 \le \ell_0 \le \cdots \le \ell_{K-1}$ under the canonical recurrence: "
            r"(1) $0 \le c_i < 2^{\ell_i}$ for all $i \iff \sum_{j=0}^{K-1} 2^{-\ell_j} \le 1$; "
            r"(2) whenever Kraft holds, $w_0, \dots, w_{K-1}$ are strictly prefix-free and $w_0 <_{\text{lex}} w_1 <_{\text{lex}} \cdots <_{\text{lex}} w_{K-1}$."
        ),
        "plain_summary": "The canonical recurrence never overflows its ℓ_i-bit width iff Kraft holds, and automatically produces strictly prefix-free, lexicographically sorted codewords!",
        "deep_explanation": (
            "This theorem reveals that RFC 1951 canonical code construction is simultaneously a *one-pass constructive proof* of Kraft's sufficiency theorem! "
            "Because the dyadic tiles from `M02-L1` sit flush edge-to-edge starting at 0 and ending at $\\sum_{j=0}^{K-1} 2^{-\\ell_j}$, the final tile overflows past $1$ (i.e., $c_{K-1} \\ge 2^{\\ell_{K-1}}$) *if and only if* the Kraft sum exceeds 1. "
            "And because $w_a$ prefixes $w_b$ iff tile $I_b$ sits *nested inside* tile $I_a$ — geometrically impossible for side-by-side disjoint tiles — both strict prefix-freeness and lexicographic order follow for free!"
        ),
        "proof_method": "Dyadic endpoint monotonicity (`M02-L1`) + disjoint tile non-nesting ($I_a \\cap I_b = \\emptyset$)",
        "proof_steps": [
            "Zero overflow: since $c_i \\in \\mathbb{Z}_{\\ge 0}$, $c_i < 2^{\\ell_i} \\iff (c_i+1)/2^{\\ell_i} \\le 1$. By `M02-L1`, $(c_i+1)/2^{\\ell_i} = \\sum_{j=0}^i 2^{-\\ell_j}$ rises strictly with $i$ and peaks at $i = K-1$, so zero overflow holds for all $i \\iff \\sum_{j=0}^{K-1} 2^{-\\ell_j} \\le 1$.",
            "Geometric prefix test: for $a < b$ ($\\ell_a \\le \\ell_b$), $w_a$ prefixes $w_b \\iff \\lfloor c_b / 2^{\\ell_b - \\ell_a} \\rfloor = c_a \\iff c_a/2^{\\ell_a} \\le c_b/2^{\\ell_b} < (c_a+1)/2^{\\ell_a} \\iff I_b \\subseteq I_a$.",
            "Disjointness: by `M02-L1`, $\\frac{c_a+1}{2^{\\ell_a}} = \\sum_{j=0}^a 2^{-\\ell_j} \\le \\sum_{j=0}^{b-1} 2^{-\\ell_j} = \\frac{c_b}{2^{\\ell_b}}$, so $I_a$ lies strictly left of $I_b$ ($I_a \\cap I_b = \\emptyset$).",
            "Therefore $w_a$ never prefixes $w_b$, and the strict left-to-right inequality forces a first differing bit $r \\le \\ell_a$ with $w_a[r]=\\text{'0'} < \\text{'1'}=w_b[r]$, proving $w_0 <_{\\text{lex}} \\cdots <_{\\text{lex}} w_{K-1}$. ∎",
        ],
        "key_example": "Invalid lengths $(1, 1, 2)$ have Kraft sum $1.25 > 1$: the third symbol produces $c_2 = (1+1)\\cdot 2^1 = 4 \\not< 2^2$, instantly overflowing 2 bits!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Beatrix, when I feed sorted codeword lengths into the canonical bit-shift loop, how do I know it won't spill past its bit width or create collisions?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Remember our flush brass tiles from Lemma One! The far right edge of the very last tile lands squarely on the total Kraft sum!"},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "So zero bit-width overflow holds if and only if the Kraft sum is at most one—AND because a prefix collision means one tile is nested inside another, side-by-side tiles can NEVER collide!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Plus, marching strictly left-to-right forces exact lexicographic order too! Theorem One constructively proves Kraft's sufficiency in a single clean pass!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: c_i stays below two to the L_i iff c_i plus one over two to the L_i is at most one. By Lemma One that right seam grows strictly with i, peaking at the full Kraft sum—zero overflow iff Kraft holds!"},
            {"step_index": 1, "speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Step two: observe that w_a prefixes w_b iff shifting c_b right by L_b minus L_a recovers c_a—which geometrically says tile I_b sits completely INSIDE tile I_a."},
            {"step_index": 2, "speaker": "Theo Holloway", "emotion": "excited", "text": "Step three: but Lemma One puts tile I_a's right edge at or to the LEFT of tile I_b's left edge! The two tiles are completely disjoint, so nesting is impossible!"},
            {"step_index": 3, "speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Step four: sitting strictly left of I_b also forces a first differing bit where w_a has zero and w_b has one—guaranteeing strict lexicographic order across the whole codebook!"},
        ],
    },
    {
        "id": "M02-T2",
        "code": "M02 · T2",
        "paper": "M02",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 3,
        "label_short": "Optimality Preservation & Compact Headers",
        "title": "Optimality Preservation, Header Compactness, and Complexity",
        "formal_statement_latex": (
            r"(1) Length invariance: $|w_i| = \ell_i$ preserves $\sum f(s_i)|w_i| = \sum f(s_i)\ell_i$ verbatim; "
            r"(2) Header compactness: the length vector $(\ell_s)_{s \in \Sigma} \in \{0,\dots,\ell_{\max}\}^{|\Sigma|}$ uniquely determines the codebook in $|\Sigma|\lceil \log_2(\ell_{\max}+1) \rceil = O(|\Sigma| \log \ell_{\max})$ bits (vs. $\Omega(|\Sigma|\log|\Sigma|)$ for explicit trees); "
            r"(3) Table synthesis + encoding runs in $O(K\log K + L_\Sigma + L)$ time."
        ),
        "plain_summary": "Canonicalization preserves Huffman's exact optimal bit length while shrinking archive headers to just 4 bits/symbol in RFC 1951 by sending lengths instead of tree pointers!",
        "deep_explanation": (
            "Why do PNG, gzip, ZIP, JPEG, Brotli, and Zstandard NEVER serialize an explicit Huffman binary tree into a file header? "
            "Because total encoded length $\\sum f(s_i)\\ell_i$ depends *solely* on the codeword lengths $\\ell_i$, never on arbitrary left/right child swaps! "
            "Canonicalization discards the tree topology and rebuilds one deterministic codebook from lengths alone — costing just $\\lceil \\log_2(16) \\rceil = 4$ bits per symbol in RFC 1951 ($\\ell_{\\max} = 15$, even less after RLE) versus $\\Omega(|\\Sigma|\\log|\\Sigma|)$ for explicit labeled trees, without losing a single payload bit!"
        ),
        "proof_method": "Length invariance + header information counting + sorting complexity",
        "proof_steps": [
            "Optimality preservation: by `M02-T1(2)`, $|w_i| = \\ell_i$ and the code is prefix-free, so $\\sum f(s_i)|w_i| = \\sum f(s_i)\\ell_i$ matches the original Huffman tree verbatim.",
            "Header compactness: over a fixed ordered alphabet $\\Sigma$, filtering $\\ell_s > 0$ and sorting $(\\ell_s, s)$ uniquely reconstructs the entire table from $\\lceil \\log_2(\\ell_{\\max}+1) \\rceil$ bits per symbol.",
            "For RFC 1951 ($\\ell_{\\max} = 15$), that takes just 4 bits/symbol ($O(|\\Sigma|\\log \\ell_{\\max})$) compared to $\\Omega(|\\Sigma|\\log|\\Sigma|)$ for general explicit trees.",
            "Complexity: sorting takes $O(K \\log K)$ (or $O(K + \\ell_{\\max})$ with counting sort), formatting takes $\\Theta(L_\\Sigma)$, and direct lookup emits $L$ bits in $\\Theta(L)$ time. ∎",
        ],
        "key_example": "For DEFLATE's 286 literal/length symbols with $\\ell_{\\max} = 15$, a raw canonical length array takes just $286 \\times 4 = 1\\,144$ bits (143 bytes) even before RLE compression!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Nadia, if we throw away David Huffman's carefully wired tree topology and rebuild a canonical codebook from lengths alone, don't we sacrifice compression?"},
            {"speaker": "Nadia Calder", "emotion": "warm", "text": "Not one single bit! Compressed size depends purely on the multiset of codeword lengths—never on which branches bent left or right."},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "So instead of stuffing bloated tree pointers into every file header, gzip and PNG just send four bits per symbol for lengths zero through fifteen—and the decoder rebuilds the exact same table!"},
            {"speaker": "Nadia Calder", "emotion": "triumphant", "text": "Identical payload bits, razor-thin headers, AND pointer-free decoding. That's why canonical Huffman conquered the modern web!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step one: Theorem One guarantees every canonical codeword keeps exact length L_i and stays prefix-free—so weighted cost sum of f_i times length is unchanged verbatim."},
            {"step_index": 1, "speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Step two: over a known alphabet, transmitting just the length vector uniquely determines the sorted pairs and hence every canonical codeword."},
            {"step_index": 2, "speaker": "Theo Holloway", "emotion": "excited", "text": "Step three: each length between zero and fifteen fits in four bits—O of alphabet size times log L_max—crushing the omega of Sigma log Sigma cost of explicit trees!"},
            {"step_index": 3, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step four: sorting takes O of K log K, formatting takes theta of L sigma, and table-driven encoding streams all L bits in linear theta of L time!"},
        ],
    },
    # ==================== M03 ====================
    {
        "id": "M03-T1",
        "code": "M03 · T1",
        "paper": "M03",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 2,
        "label_short": "Mealy Transducer, Root-Reset & Zero Lookahead",
        "title": "Determinism, Root-Reset Invariant, and Instantaneous Decoding",
        "formal_statement_latex": (
            r"For any prefix-free $C : \Sigma \to \{0,1\}^+$: (1) the induced Mealy transducer $\mathcal{M}_C$ over strict prefixes $Q$ is deterministic; "
            r"(2) on $B = \Lambda(s_1 \cdots s_N)$ with boundaries $k_j = \sum_{r=1}^j |C(s_r)|$, $\mathcal{M}_C$ avoids $\perp$, achieves $\hat{\delta}(q_0, B) = q_0$, $\hat{\omega}(q_0, B) = S$, and visits $q_0$ at bit $t \iff t \in \{k_0,\dots,k_N\}$; "
            r"(3) symbol $s_j$ is emitted at exact bit $k_j$ with zero lookahead."
        ),
        "plain_summary": "A prefix trie as a Mealy automaton is strictly deterministic, visits the root exclusively at codeword boundaries, and emits each symbol the instant its last bit lands!",
        "deep_explanation": (
            "What separates prefix-free (instantaneous) codes from general uniquely decodable codes is *zero lookahead*: "
            "with `{'0', '01'}` (uniquely decodable in reverse, yet not prefix-free), seeing `'0'` forces you to peek at the next bit before committing. "
            "With a prefix-free codebook, the binary trie becomes a deterministic Mealy machine $\\mathcal{M}_C$ whose internal prefix transitions and leaf emissions are strictly disjoint! "
            "The exact tick the final bit of $C(s_j)$ arrives, $\\mathcal{M}_C$ emits $s_j$ and snaps instantly back to root $q_0$ — implemented without a single branch by encoding leaves as negative values `-ord(a)`!"
        ),
        "proof_method": "Disjointness from prefix-freeness + nested induction (single codeword, then message $N$)",
        "proof_steps": [
            "Determinism: if $qb \\in Q$ and $qb = C(a)$ simultaneously, then $C(a) = qb \\prec C(a')$ for some $a'$, violating prefix-freeness; likewise $C(a) = C(a')$ ($a \\neq a'$) is impossible.",
            "Single codeword $C(a) = b_1\\cdots b_\\ell$: every strict prefix $p_t = b_1\\cdots b_t$ ($1 \\le t < \\ell$) sits in $Q \\setminus \\{q_0\\}$, so induction on $t$ yields $\\hat{\\delta}(q_0, p_t) = p_t \\neq q_0$ and empty output.",
            "At bit $t = \\ell$, $p_{\\ell-1} b_\\ell = C(a)$, so the transition rule emits $a$ immediately (zero lookahead) and resets state to $q_0$.",
            "Induct on message length $N \\ge 1$: after $C(s_1)\\cdots C(s_{N-1})$, $\\mathcal{M}_C$ sits at $q_0$ at $k_{N-1}$ having visited $q_0$ solely at $\\{k_0,\\dots,k_{N-1}\\}$; processing $C(s_N)$ stays off $q_0$ until $k_N$, emits $s_N$, and resets to $q_0$. ∎",
        ],
        "key_example": "In a flat `trie: Vec<[i32; 2]>`, non-negative entries step to internal states while negative `-65` simultaneously emits `'A'` and resets state to `0`!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Beatrix, people call prefix codes 'instantaneous.' What makes a binary trie decoder mathematically instantaneous?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Picture the trie as a clockwork Mealy machine! Because no codeword prefixes another, internal waiting states and completed-symbol chimes NEVER collide."},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "So while reading bits mid-word, the needle stays strictly away from root—and the EXACT tick the final bit lands, it strikes the letter and snaps home to root without peeking ahead!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Zero lookahead, zero backtracking, and root-reset locked onto every codeword boundary—a dream for line-rate hardware decoders!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: verify determinism. If qb were both a strict prefix in Q and a finished codeword C(a), then C(a) would prefix a longer codeword—breaking prefix-freeness!"},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: trace one single codeword C(a) starting from root. Every strict prefix before the last bit lands in Q minus root—emitting nothing and never touching root early."},
            {"step_index": 2, "speaker": "Nadia Calder", "emotion": "excited", "text": "Step three: on the exact final bit L, the machine recognizes C(a), fires symbol a with zero lookahead, and snaps right back to root q_0!"},
            {"step_index": 3, "speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Step four: induct across N concatenated codewords—the machine visits root if and only if the bit index hits a true codeword boundary k_j, recovering the whole scroll S!"},
        ],
    },
    {
        "id": "M03-T2",
        "code": "M03 · T2",
        "paper": "M03",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 3,
        "label_short": "Block Transducers, Errors & Θ(|B|) Bounds",
        "title": "Block Transducers, Error Detection, and Linear Bounds",
        "formal_statement_latex": (
            r"(1) Chunked equivalence: partitioning $B = X_1 \cdots X_r R$ ($|X_t|=m$, $|R|<m$) satisfies $\hat{\delta}(q_0, B) = \hat{\delta}(q_r, R)$ and $\hat{\omega}(q_0, B) = (\prod_{t=1}^r \hat{\omega}(q_{t-1}, X_t))\hat{\omega}(q_r, R)$; "
            r"(2) $B \in \Lambda(\Sigma^+) \iff \mathcal{M}_C$ hits no $\perp$ and finishes at $\hat{\delta}(q_0, B) = q_0$; "
            r"(3) $|Q| \le 1 + L_\Sigma - K$ ($K-1$ if complete), single-bit decoding is $\Theta(|B|)$, and lazy $m$-bit memoization is $O(|B| + |Q|2^m)$."
        ),
        "plain_summary": "Lifting the 1-bit Mealy trie to 8-bit cached blocks delivers bit-identical decoding with up to 8× fewer iterations, while flagging dead branches (⊥) and truncation (end ≠ q₀).",
        "deep_explanation": (
            "Why do `zlib`, `libdeflate`, HTTP/2 HPACK, and `M03_solution.py` chew 8–11 bits in a single table lookup rather than crawling one bit at a time? "
            "Theorem 2 proves transducer block-lifting: grouping bits into $m$-bit chunks and memoizing `(next_state, emitted_chars)` yields mathematically bit-identical output to the 1-bit walker! "
            "Part (2) adds airtight corruption diagnostics: hitting an undefined transition $\\perp$ catches illegal bit patterns on incomplete trees, while finishing off-root ($\\hat{\\delta}(q_0, B) \\neq q_0$) catches mid-codeword truncation!"
        ),
        "proof_method": "Transducer composition induction on $|y|$ + root-visit partitioning + state counting",
        "proof_steps": [
            "Chunked equivalence: inducting on $|y|$ gives $\\hat{\\delta}(q, xy) = \\hat{\\delta}(\\hat{\\delta}(q, x), y)$ and $\\hat{\\omega}(q, xy) = \\hat{\\omega}(q, x)\\hat{\\omega}(\\hat{\\delta}(q, x), y)$; iterating over $X_1,\\dots,X_r, R$ proves bit-exact equivalence between 8-bit cached Python and 1-bit Rust.",
            "Error & truncation characterization: if $B$ avoids $\\perp$ and ends at $q_0$, let $0 = k_0 < \\dots < k_N = |B|$ be all root visits; each segment $B[k_{j-1}+1..k_j]$ hits $q_0$ only on its last bit, matching $C(s_j)$ so $B = \\Lambda(s_1\\cdots s_N)$. Any $\\perp$ flags an invalid bit pattern; ending off $q_0$ flags truncation.",
            "State & runtime bounds: each codeword adds at most $|C(a)|-1$ non-root states, so $|Q| \\le 1 + L_\\Sigma - K$ ($K-1$ if full). Single-bit decoding is $\\Theta(|B|)$, and lazy $m$-bit memoization evaluates each $(q, x)$ at most once ($O(m)$) and hits cache in $O(1)$, cutting Python loop trips up to 8×. ∎",
        ],
        "key_example": "A complete 26-symbol Huffman tree has just $|Q| = 25$ internal states — an entire 8-bit lookup table holds only $25 \\times 256 = 6\\,400$ entries, living comfortably inside L1 cache!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Nadia, stepping through a trie one measly bit at a time in Python feels like knitting with mittens on! How does M03 leap eight bits at once without scrambling symbols?"},
            {"speaker": "Nadia Calder", "emotion": "excited", "text": "Block-lifted transducer composition! Theorem Two proves that caching the landing state and emitted characters for any eight-bit byte produces bit-for-bit identical text to a one-bit walker!"},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "And a full twenty-six-letter tree only has twenty-five internal states—so the entire eight-bit cache fits right inside L1 cache and slashes Python loop trips eightfold!"},
            {"speaker": "Nadia Calder", "emotion": "focused", "text": "Plus free corruption alarms: land on a dead branch and you caught illegal bits; finish away from root and you caught a chopped-off transmission!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step one: induct on suffix length y to verify transducer associativity—running chunk x then chunk y equals running x-y as one block. Repeat across all eight-bit bytes and the tail!"},
            {"step_index": 1, "speaker": "Master Gideon Crowe", "emotion": "warm", "text": "Step two: slice any valid run that avoids dead branches and finishes at root across its root visits k_0 through k_N—each slice enters root solely on its last bit, proving it is an exact codeword!"},
            {"step_index": 2, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step three: count internal states—at most one plus L sigma minus K, or just K minus one for complete trees! Lazy m-bit caching pays O of m once per unseen chunk and O of one forever after!"},
        ],
    },
    # ==================== M17 ====================
    {
        "id": "M17-T1",
        "code": "M17 · T1",
        "paper": "M17",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 1,
        "label_short": "Kraft–McMillan Existence & Leaf Deficit",
        "title": "Kraft–McMillan Existence and Completeness",
        "formal_statement_latex": (
            r"A uniquely decodable (and in particular prefix-free) binary code with lengths $L = (\ell_1,\dots,\ell_N) \in \mathbb{Z}_{>0}^N$ exists if and only if "
            r"$K(L) = \sum_{i=1}^N 2^{-\ell_i} \le 1$. When $K(L) \le 1$ and $D = \max_i \ell_i$, every prefix-free realization leaves exactly $2^D - \sum_{i=1}^N 2^{D-\ell_i}$ unused leaves at depth $D$ (zero iff $K(L)=1$)."
        ),
        "plain_summary": "A uniquely decodable OR prefix-free code with lengths L exists iff ∑ 2^(−ℓ_i) ≤ 1 — and any valid tree leaves exactly 2^D − ∑ 2^(D−ℓ_i) unused depth-D leaves.",
        "deep_explanation": (
            "One of the grandest symmetries in mathematics: Leon Kraft (1949) proved $\\sum 2^{-\\ell_i} \\le 1$ characterizes *prefix-free* codes, "
            "and seven years later Brockway McMillan (1956) stunned the field with a dazzling tensor-power trick ($K(L)^m \\le mD$, send $m \\to \\infty$) proving the far wider class of *all uniquely decodable* codes obeys the exact same bound! "
            "Practical consequence: sacrificing instantaneous prefix-freeness never saves even one single bit! "
            "Furthermore, $2^D - S$ counts exact unused depth-$D$ leaves: 0 (`KOMPLETT 0`) means a completely full tree, $> 0$ (`GYLDIG`) quantifies spare room, and $< 0$ (`UMULIG`) catches an oversubscribed archive header."
        ),
        "proof_method": "McMillan's power trick $K(L)^m \\le mD$ (necessity) + Kraft's greedy depth-tree allocation (sufficiency)",
        "proof_steps": [
            "Necessity (McMillan 1956): suppose $\\mathcal{C}$ is uniquely decodable with max length $D$. For any $m \\ge 1$, expand $K(L)^m = (\\sum_{i=1}^N 2^{-\\ell_i})^m = \\sum_{k=m}^{mD} A_k 2^{-k}$, where $A_k$ counts $m$-tuples whose concatenation has length $k$.",
            "Unique decodability forces distinct $m$-tuples to yield distinct $k$-bit strings, so $A_k \\le 2^k$. Thus $K(L)^m \\le \\sum_{k=m}^{mD} 1 \\le mD$, giving $K(L) \\le (mD)^{1/m} \\to 1$ as $m \\to \\infty$.",
            "Sufficiency (Kraft 1949): assume $K(L) \\le 1$ and sort $\\ell_{(1)} \\le \\dots \\le \\ell_{(N)} = D$. Assign leaves sequentially in the height-$D$ tree; each leaf at depth $\\ell_{(i)}$ owns $2^{D - \\ell_{(i)}}$ depth-$D$ leaves.",
            "Before step $i$, previously placed subtrees occupy $M_i = \\sum_{j=1}^{i-1} 2^{\\ell_{(i)} - \\ell_{(j)}}$ nodes at depth $\\ell_{(i)}$. Multiplying $\\sum_{j=1}^i 2^{-\\ell_{(j)}} \\le 1$ by $2^{\\ell_{(i)}}$ gives $M_i + 1 \\le 2^{\\ell_{(i)}}$, guaranteeing at least one free node.",
            "After all $N$ disjoint placements, $S = \\sum 2^{D-\\ell_i}$ depth-$D$ leaves are occupied, leaving exactly $2^D - S$ unused leaves (zero iff $K(L) = 1$). ∎",
        ],
        "key_example": "Lengths $(1, 2, 3)$ have $D=3, T=8, S = 4+2+1 = 7 < 8$: valid with exactly $1$ unused depth-3 leaf (`'111'`).",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Beatrix, surely if we ditch prefix-freeness and allow tricky lookahead codes that are still uniquely decodable, we can pack shorter codewords than Kraft's budget, right?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "awe", "text": "Everyone assumed so—until Brockway McMillan pulled a rabbit straight out of an algebra hat in 1956! He raised the Kraft sum to the m-th power!"},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "Wait—raising it to the m-th power counts length-k chains of m codewords! Unique decodability caps that count at two to the k, leaving K to the m at most m times D!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Take the m-th root, send m to infinity, and m D to the one over m collapses straight to ONE! Giving up prefix-freeness never wins you a single bit!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: for necessity, raise the Kraft sum to any integer power m and expand—each coefficient A_k counts how many m-tuples of codewords concatenate to total bit length k."},
            {"step_index": 1, "speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Step two: unique decodability forbids two m-tuples from yielding the same k-bit string, so A_k is at most two to the k! The twos cancel, leaving K to the m at most m D—whose m-th root plunges to one as m goes to infinity!"},
            {"step_index": 2, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step three: now go the other way! Assume Kraft holds, sort lengths shortest-first, and assign leaves one by one in the height-D tree."},
            {"step_index": 3, "speaker": "Master Gideon Crowe", "emotion": "warm", "text": "Step four: before placing word i, prior placements occupy M_i slots at depth L_i. Multiplying the partial Kraft sum by two to the L_i forces M_i plus one at most two to the L_i—so a free node ALWAYS waits!"},
            {"step_index": 4, "speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Step five: tally all N disjoint subtrees at depth D—they cover S leaves, leaving exactly two to the D minus S unused leaves!"},
        ],
    },
    {
        "id": "M17-T2",
        "code": "M17 · T2",
        "paper": "M17",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 2,
        "label_short": "Fixed 2⁶⁰ Scale vs. u64 & f64 Failure",
        "title": "Fixed-Scale Dyadic Invariance and Precision Bounds",
        "formal_statement_latex": (
            r"For $L \in \{1,\dots,60\}^N$ ($N \le 1\,025$) with $D = \max_i \ell_i$, $T_{60} = 2^{60}$, $S_{60} = \sum_{i=1}^N 2^{60-\ell_i}$: "
            r"(1) $S_{60} = 2^{60-D} S$, $T_{60} = 2^{60-D} T$, and $T - S = (T_{60} - S_{60}) \gg (60 - D)$; "
            r"(2) $S_{60} < 2^{70} < 2^{128}$ is `u128` overflow-free, whereas `u64` wraps at $N=32$ ($\ell_i=1$) and IEEE 754 `f64` misclassifies $L=(1,1,55)$ as complete!"
        ),
        "plain_summary": "Fixed 2⁶⁰ scaling in u128 validates Kraft in one exact pass, whereas f64 rounds 1 + 2⁻⁵⁵ down to 1.0 and approves an impossible oversubscribed table!",
        "deep_explanation": (
            "Imagine a hostile archive header carrying just three code lengths: `L = (1, 1, 55)`. "
            "Its true Kraft sum is $2^{-1} + 2^{-1} + 2^{-55} = 1 + 2^{-55} > 1$ — strictly **impossible** (oversubscribed, ready to trigger out-of-bounds table writes!). "
            "Yet in standard IEEE 754 `binary64` (only 53 significand bits), `0.5 + 0.5 + 2**-55` silently rounds straight to `1.0`, deceiving a float validator into reporting a complete valid tree! "
            "Theorem 2 fixes both precision and pass count at once: scale every length against fixed $T_{60} = 2^{60}$ in `u128`. Even at worst-case $N = 1\\,025$, $S_{60} < 2^{70} \\ll 2^{128}$ — whereas `u64` wraps to 0 on just 32 lengths equal to 1!"
        ),
        "proof_method": "Factoring $2^{60-D}$ + constructive `u64` wraparound and `binary64` `(1,1,55)` counterexamples",
        "proof_steps": [
            "Write $60 - \\ell_i = (60 - D) + (D - \\ell_i)$ with both terms non-negative since $\\ell_i \\le D \\le 60$.",
            "Factor out $2^{60-D} \\ge 1$: $S_{60} = 2^{60-D} S$ and $T_{60} = 2^{60-D} T$. Positive scaling preserves order relations, and $T_{60}-S_{60} = 2^{60-D}(T-S)$ divides evenly via exact right-shift $(T_{60}-S_{60}) \\gg (60-D)$.",
            "Prove `u128` safety: since $\\ell_i \\ge 1$ and $N \\le 1\\,025 < 2^{11}$, $S_{60} \\le 1\\,025 \\cdot 2^{59} < 2^{70} \\ll 2^{128}$.",
            "Expose `u64` wraparound: $N = 32$ lengths $\\ell_i = 1$ give $S_{60} = 32 \\cdot 2^{59} = 2^{64} \\equiv 0 \\pmod{2^{64}}$, falsely approving an impossible table!",
            "Expose `binary64` failure: on $L = (1, 1, 55)$, $K(L) = 1 + 2^{-55} > 1$ (impossible), yet 53-bit significand rounds $\\mathrm{fl}(2^{-1} + 2^{-1} + 2^{-55}) = 1.0$, falsely reporting complete! ∎",
        ],
        "key_example": "Security bomb: `L = (1, 1, 55)` has $K(L) = 1 + 2^{-55} > 1$ (impossible), yet in standard `float64`, `2**-1 + 2**-1 + 2**-55 == 1.0` evaluates to `True`!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "skeptical", "text": "Wait a second, Master Gideon—you're claiming double-precision floating point flunks Kraft's inequality on just THREE codewords?!"},
            {"speaker": "Master Gideon Crowe", "emotion": "dramatic", "text": "Three! Feed it lengths one, one, and fifty-five. The two length-one words ALREADY swallow one hundred percent of the binary tree—there isn't room for a single leaf more!"},
            {"speaker": "Theo Holloway", "emotion": "urgent", "text": "So the true Kraft sum is one plus two to the minus fifty-five—completely impossible! Yet binary sixty-four only carries fifty-three significand bits, so two to the minus fifty-five evaporates into thin air!"},
            {"speaker": "Master Gideon Crowe", "emotion": "triumphant", "text": "A forged archive header slips right past a float validator and crashes the decoder! Nail the ruler at two to the sixty inside one-twenty-eight-bit integers, and every table gets judged with absolute truth!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: split sixty minus L_i into sixty minus D plus D minus L_i—both pieces are non-negative integers since every length sits at most D and at most sixty."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "excited", "text": "Step two: pull two to the sixty minus D straight out! That preserves every comparison AND leaves at least sixty minus D trailing zero bits, so one exact right-shift recovers the true leaf deficit T minus S!"},
            {"step_index": 2, "speaker": "Master Gideon Crowe", "emotion": "warm", "text": "Step three: check bit width—at most one thousand twenty-five terms times two to the fifty-nine stays below two to the seventy, miles below two to the one-twenty-eight!"},
            {"step_index": 3, "speaker": "Theo Holloway", "emotion": "urgent", "text": "Step four: try u64 instead? Just thirty-two ones sum to thirty-two times two to the fifty-nine equals two to the sixty-four—wrapping straight back to ZERO!"},
            {"step_index": 4, "speaker": "Master Gideon Crowe", "emotion": "triumphant", "text": "Step five: try binary sixty-four? Lengths one, one, and fifty-five round to one point zero, rubber-stamping an impossible header as complete! Case closed!"},
        ],
    },
    {
        "id": "M17-C1",
        "code": "M17 · C1",
        "paper": "M17",
        "series": "Huffman",
        "kind": "corollary",
        "difficulty": "Medium",
        "layer": 3,
        "label_short": "Single-Pass Θ(N) & O(1) Memory Check",
        "title": "Single-Pass Linear Complexity",
        "formal_statement_latex": (
            r"Fixed-scale $2^{60}$ evaluation classifies each query in $\Theta(N)$ time and $O(1)$ auxiliary working memory beyond the input stream, giving $\Theta(\sum_{q=1}^Q N_q)$ total time."
        ),
        "plain_summary": "Fixing the scale at 2⁶⁰ removes the need to learn max depth D beforehand, streaming Kraft validation in one linear pass with O(1) working memory.",
        "deep_explanation": (
            "A naive exact Kraft checker must read and store all $N$ lengths in a buffer ($\\Theta(N)$ RAM) just to find $D = \\max_i \\ell_i$ before taking a second pass to add $2^{D-\\ell_i}$. "
            "Corollary 1 flows directly from `M17-T2`: because $2^{60}$ covers every legal length $\\ell_i \\le 60$ up front, `M17_solution.rs` streams bytes straight into two scalar registers (`s60: u128`, `max_d: u32`) — zero heap allocation per query and 15.50 ms across all 16 tests!"
        ),
        "proof_method": "Direct consequence of fixed-scale dyadic invariance (`M17-T2`)",
        "proof_steps": [
            "For each incoming length $\\ell_i$, shift $1 \\ll (60 - \\ell_i)$ in $O(1)$, add into `s60`, and update `max_d = max(max_d, l)` on the fly.",
            "Only two scalar registers (`s60`, `max_d`) persist across the stream — strict $O(1)$ auxiliary working memory.",
            "Finish with one comparison and (when $S_{60} < T_{60}$) one exact right-shift `(t60 - s60) >> (60 - max_d)` in $O(1)$, achieving $\\Theta(\\sum_{q=1}^Q N_q)$ total time. ∎",
        ],
        "key_example": "Ideal for deep-space CCSDS telemetry decoders under tight RAM budgets: validates an entire code-length header in two CPU registers while streaming.",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "Wait—fixing the brass ruler at two to the sixty doesn't just slay floating-point bugs, it eliminates the entire first pass to hunt for max depth D!"},
            {"speaker": "Master Gideon Crowe", "emotion": "warm", "text": "Two birds with one stone! Normally you'd buffer every length in memory just to learn D before summing. With our fixed two-to-the-sixty gauge, every length goes straight into one u128 register as it arrives."},
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Zero heap allocations per query, constant O of one working memory, and one right-shift at the finish line gives the exact unused leaf count?"},
            {"speaker": "Master Gideon Crowe", "emotion": "triumphant", "text": "That's why deep-space probes and avionics decoders swear by fixed-scale dyadic checks!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step one: as each length arrives, shift one left by sixty minus L_i in O of one, add into s60, and track max_d simultaneously."},
            {"step_index": 1, "speaker": "Master Gideon Crowe", "emotion": "warm", "text": "Step two: notice nothing else is stored—just s60 and max_d in CPU registers, strict O of one auxiliary space."},
            {"step_index": 2, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step three: finish with one comparison and one right-shift by sixty minus max_d, validating every query in linear theta of N time!"},
        ],
    },
    # ==================== XM08 ====================
    {
        "id": "XM08-T1",
        "code": "XM08 · T1",
        "paper": "XM08",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 3,
        "label_short": "Contiguous Canonical Intervals I_ℓ",
        "title": "Contiguous Canonical Intervals and Prefix-Freeness",
        "formal_statement_latex": (
            r"Let $b_\ell = |\{i : L_i = \ell\}|$ and $f_\ell = 2(f_{\ell-1} + b_{\ell-1})$ with $f_0 = b_0 = 0$. "
            r"If $\sum 2^{-L_i} \le 1$, then (1) length-$\ell$ canonical codes form the exact contiguous integer interval $I_\ell = [f_\ell, f_\ell + b_\ell - 1] \subseteq [0, 2^\ell - 1]$ with $f_\ell = \sum_{j=1}^{\ell-1} b_j 2^{\ell - j}$; "
            r"(2) the resulting bitstrings are strictly prefix-free."
        ),
        "plain_summary": "All canonical codewords of the same length ℓ form one unbroken integer block [f_ℓ, f_ℓ + b_ℓ − 1], with closed-form starting code f_ℓ = ∑ b_j 2^(ℓ−j).",
        "deep_explanation": (
            "Whereas `M02-T1` viewed canonical codes one symbol at a time on $[0, 1)$, `XM08-T1` groups all codewords of *equal length* $\\ell$ into one contiguous integer block $I_\\ell = [f_\\ell, f_\\ell + b_\\ell - 1]$! "
            "This block contiguity lets browser PNG, gzip, and Brotli decoders throw away binary trees entirely: for each length $\\ell = 1, \\dots, 15$, the decoder stores only two tiny integers — first code $f_\\ell$ and count $b_\\ell$! "
            "Unrolling $f_\\ell = 2(f_{\\ell-1} + b_{\\ell-1})$ gives a clean closed sum proving no shorter block can ever prefix a longer block."
        ),
        "proof_method": "Induction unrolling of $f_\\ell$ + prefix right-shift contradiction",
        "proof_steps": [
            "Induct on $\\ell \\ge 1$ to unroll $f_\\ell = 2(f_{\\ell-1} + b_{\\ell-1})$ into the exact closed form $f_\\ell = \\sum_{j=1}^{\\ell-1} b_j 2^{\\ell - j}$.",
            "Within a constant-length block, canonical codes increment by $+1$ across $[a_\\ell, a_\\ell + b_\\ell - 1]$; jumping between consecutive active lengths $\\ell_1 < \\ell_2$ yields $a_{\\ell_2} = (a_{\\ell_1}+b_{\\ell_1})2^{\\ell_2-\\ell_1} = \\sum_{j=1}^{\\ell_1} b_j 2^{\\ell_2-j} = f_{\\ell_2}$.",
            "Multiplying Kraft's bound $\\sum_{j=1}^\\ell b_j 2^{-j} \\le 1$ by $2^\\ell$ proves $f_\\ell + b_\\ell \\le 2^\\ell$, so $I_\\ell \\subseteq [0, 2^\\ell - 1]$.",
            "Prefix-freeness: if $w_i$ (length $\\ell_1$) prefixed $w_j$ (length $\\ell_2 > \\ell_1$), then $c_j < (c_i+1)2^{\\ell_2-\\ell_1}$; yet $c_i \\le f_{\\ell_1}+b_{\\ell_1}-1$ forces $c_j \\ge f_{\\ell_2} \\ge (f_{\\ell_1}+b_{\\ell_1})2^{\\ell_2-\\ell_1} \\ge (c_i+1)2^{\\ell_2-\\ell_1}$ — contradiction! ∎",
        ],
        "key_example": "Length counts $b_1=0, b_2=1, b_3=5, b_4=2$ immediately produce $f_2=0$ ($I_2=[0,0]$), $f_3=2$ ($I_3=[2,6]$), and $f_4=14$ ($I_4=[14,15]$)!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Nadia, how do web browsers unpack PNG and gzip headers in a couple of microseconds without constructing a single binary tree?"},
            {"speaker": "Nadia Calder", "emotion": "excited", "text": "Contiguous integer blocks! Theorem One proves every codeword of length L sits shoulder-to-shoulder in one unbroken stretch from first_code[L] up to first_code[L] plus count[L] minus one!"},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "You don't even store the individual codewords—just fifteen pairs of tiny integers for lengths one through fifteen!"},
            {"speaker": "Nadia Calder", "emotion": "triumphant", "text": "And unrolling first_code proves every deeper block begins strictly past every shallower block—making prefix collisions mathematically impossible!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step one: induct on L to unroll f_L equals two times f_{L-1} plus b_{L-1} into the closed sum of b_j times two to the L minus j."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "warm", "text": "Step two: inside one length block, canonical codes step up by one; jumping from length L_1 to L_2 shifts the right endpoint up to land squarely on f_{L_2}!"},
            {"step_index": 2, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step three: scale Kraft's bound by two to the L and f_L plus b_L sits at or below two to the L—fitting every block inside L bits with zero overflow."},
            {"step_index": 3, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step four: suppose a shorter word prefixed a longer one—then c_j would fall below c_i plus one shifted up, yet f_{L_2} forces c_j AT OR ABOVE that exact boundary! Contradiction—strictly prefix-free!"},
        ],
    },
    {
        "id": "XM08-C1",
        "code": "XM08 · C1",
        "paper": "XM08",
        "series": "Huffman",
        "kind": "corollary",
        "difficulty": "Medium",
        "layer": 4,
        "label_short": "Pointer-Free O(1)/Bit Histogram Decoder",
        "title": "Pointer-Free O(1)-per-Bit Histogram Decoding",
        "formal_statement_latex": (
            r"Let $s_\ell = \sum_{j=1}^{\ell-1} b_j$ index sorted symbols $\sigma$. "
            r"Shifting bits into $v \leftarrow 2v + b$ from $(v, \ell) = (0, 1)$ terminates at the unique first $\ell$ with $v < f_\ell + b_\ell$, emitting $\sigma[s_\ell + v - f_\ell]$ in $O(1)$ per bit and $O(L_{\max} + K)$ memory without tree pointers."
        ),
        "plain_summary": "Shift incoming bits into an integer v until v < f_ℓ + b_ℓ, then index the symbol with one subtraction — the entire decoder fits in under 64 bytes of RAM!",
        "deep_explanation": (
            "Moffat and Turpin's (1997) pointer-free histogram decoder is pure embedded-systems poetry! "
            "Because every valid length-$\\ell$ code occupies the bottom range $[f_\\ell, f_\\ell + b_\\ell - 1]$ while every $\\ell$-bit proper prefix of a *longer* codeword sits strictly $\\ge f_\\ell + b_\\ell$, "
            "you simply shift each bit into register `v = (v << 1) | bit` and test one comparison: `v < f[len] + b[len]`. "
            "The instant it triggers, `sigma[s[len] + v - f[len]]` delivers the decoded symbol in under 64 bytes of RAM!"
        ),
        "proof_method": "Threshold separation between longer prefixes ($v \\ge f_\\ell + b_\\ell$) and valid codes ($v \\in I_\\ell$) via `XM08-T1`",
        "proof_steps": [
            "By `XM08-T1`, any longer codeword $c_j$ ($L_j > \\ell$) satisfies $c_j \\ge f_{L_j} \\ge (f_\\ell + b_\\ell) 2^{L_j - \\ell}$.",
            "Therefore its $\\ell$-bit proper prefix $v = \\lfloor c_j / 2^{L_j - \\ell} \\rfloor$ obeys $v \\ge f_\\ell + b_\\ell$, guaranteeing the loop never halts prematurely.",
            "At the exact true codeword length $\\ell = L_j$, $v = c_j \\in [f_\\ell, f_\\ell + b_\\ell - 1]$, triggering $v < f_\\ell + b_\\ell$ for the first and unique time.",
            "The offset $v - f_\\ell \\in [0, b_\\ell - 1]$ uniquely indexes $\\sigma[s_\\ell + v - f_\\ell]$ in $O(1)$ per bit and $O(L_{\\max} + K)$ memory. ∎",
        ],
        "key_example": "Fifteen-entry tables `f`, `b`, `s` plus a 26-byte `sigma` array let a tiny sensor microcontroller decode RFC 1951 streams in 5 lines of code and <64 bytes of RAM!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "Nadia, you're telling me a tiny brass beacon with LESS than sixty-four bytes of memory can decode full Huffman streams with ZERO tree pointers?!"},
            {"speaker": "Nadia Calder", "emotion": "excited", "text": "That's Moffat and Turpin's legendary trick! Shift each incoming bit into one register v and ask one single question: is v less than f_L plus b_L?"},
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Because every proper prefix of a LONGER codeword is forced to sit at or above f_L plus b_L, it can never false-fire early!"},
            {"speaker": "Nadia Calder", "emotion": "triumphant", "text": "And the exact heartbeat v dips beneath that line, subtract f_L and grab your symbol straight out of the sorted array!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step one: pull the closed form from Theorem One—every longer codeword c_j starts at or above f_L plus b_L shifted left by L_j minus L."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: shift right back to L bits—its L-bit prefix v sits at or above f_L plus b_L, so our threshold test never triggers early!"},
            {"step_index": 2, "speaker": "Nadia Calder", "emotion": "excited", "text": "Step three: the moment we read the final bit at true length L equals L_j, v lands inside I_L, tripping v less than f_L plus b_L uniquely!"},
            {"step_index": 3, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step four: subtract f_L to get the exact index inside sigma—O of one per bit, zero pointers, and O of L_max plus K bytes of RAM!"},
        ],
    },
    {
        "id": "XM08-T2",
        "code": "XM08 · T2",
        "paper": "XM08",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Medium",
        "layer": 4,
        "label_short": "Doubling-DP 8-Bit Byte-Aligned DFA",
        "title": "Doubling-DP Byte-Aligned Mealy Transducer",
        "formal_statement_latex": (
            r"Define $(\delta_{2^r}, \lambda_{2^r})$ on $Q \times \{0,\dots,2^{2^r}-1\}$ for $r = 1, 2, 3$ via "
            r"$\delta_{2^r}(q, a \cdot 2^{2^{r-1}} + b) = \delta_{2^{r-1}}(\delta_{2^{r-1}}(q, a), b)$ and "
            r"$\lambda_{2^r}(q, a \cdot 2^{2^{r-1}} + b) = \lambda_{2^{r-1}}(q, a) \parallel \lambda_{2^{r-1}}(m, b)$. "
            r"Retiring $\lfloor M/8 \rfloor$ bytes via $(\delta_8, \lambda_8)$ plus $M \bmod 8$ tail bits decodes $B$ in $O(256 S + M/8)$ time ($S \le \sum L_i \le 15K$)."
        ),
        "plain_summary": "Three table-doubling DP rounds (1 → 2 → 4 → 8 bits) build a 256-entry-per-state byte DFA in just 276·S steps, retiring an entire byte per O(1) lookup!",
        "deep_explanation": (
            "Building directly on `M03-T2`'s chunked transducer, `XM08_solution.{py,rs}` pushes decoding to memory-bandwidth speed! "
            "Rather than simulating 8 individual bits for every `(state, byte)` pair ($2\\,048 S$ steps), **binary table-doubling DP** composes the 1-bit table with itself into 2 bits ($4S$), 2-bit into 4 bits ($16S$), and 4-bit into 8 bits ($256S$) — just $276 S$ total transitions! "
            "During decoding, each byte indexes `delta8[state][byte]` and `emit8[state][byte]` directly — retiring 8 bits (often multiple symbols!) in one branchless lookup."
        ),
        "proof_method": "Induction on doubling round $r = 0, 1, 2, 3$ via MSB/LSB half-splitting",
        "proof_steps": [
            "Base case $r = 0$: the 1-bit Mealy transducer $(\\delta_1, \\lambda_1)$ is exact by Definition 2 and `XM08-T1`.",
            "Inductive step $r-1 \\to r$: any valid $2^r$-bit chunk splits uniquely into MSB half $a$ and LSB half $b$ of width $2^{r-1}$, with integer value $a \\cdot 2^{2^{r-1}} + b$.",
            "Consuming $a$ from state $q$ reaches intermediate state $m = \\delta_{2^{r-1}}(q, a)$ emitting $\\lambda_{2^{r-1}}(q, a)$, and consuming $b$ from $m$ reaches $\\delta_{2^{r-1}}(m, b)$ appending $\\lambda_{2^{r-1}}(m, b)$.",
            "Work bound: rounds $r = 1, 2, 3$ evaluate $S(4 + 16 + 256) = 276 S$ transitions where $S \\le \\sum L_i \\le 15K$ ($K'-1$ if complete), and each byte retires 8 bits in $O(1)$ for $O(256 S + M/8)$ total time. ∎",
        ],
        "key_example": "For a 26-symbol complete tree ($S = 25$), doubling-DP builds the full 8-bit DFA in just $276 \\times 25 = 6\\,900$ operations — then decodes a whole byte per array lookup!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Nadia, M03 built an eight-bit cache lazily—why does XM08 run three rounds of table doubling: one to two to four to eight bits?"},
            {"speaker": "Nadia Calder", "emotion": "excited", "text": "Dynamic programming for state machines! Slice any eight-bit byte into its top nibble and bottom nibble—just compose two four-bit transitions in O of one!"},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "Wait—four plus sixteen plus two-fifty-six is only two hundred seventy-six transitions per state! For twenty-five states, the whole byte-aligned DFA compiles in under seven thousand ops!"},
            {"speaker": "Nadia Calder", "emotion": "triumphant", "text": "And once compiled, every single table lookup retires an entire byte—frequently emitting two or three decoded characters at once without a single per-bit branch!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step one: base round r equals zero is our exact one-bit Mealy trie from Theorem One."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: split any two-to-the-r-bit chunk cleanly into its upper half a and lower half b."},
            {"step_index": 2, "speaker": "Nadia Calder", "emotion": "excited", "text": "Step three: walk half a from state q to midpoint m, then walk half b from m to the final state, concatenating both output strings—exact by induction!"},
            {"step_index": 3, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step four: rounds one, two, and three cost S times four plus sixteen plus two-fifty-six equals two seventy-six S, and then every byte lookup retires eight bits in O of one!"},
        ],
    },
    # ==================== V02 ====================
    {
        "id": "V02-T1",
        "code": "V02 · T1",
        "paper": "V02",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Hard",
        "layer": 3,
        "label_short": "Coin Collector Equivalence & Kraft Fullness",
        "title": "Coin Collector's Equivalence and Kraft Completeness",
        "formal_statement_latex": (
            r"For $N \ge 2$, $0 < w_1 \le \cdots \le w_N$, and $L_{\max} \ge \lceil \log_2 N \rceil$: "
            r"minimizing $\sum w_i \ell_i$ over $\ell \in \{1,\dots,L_{\max}\}^N$ with $\sum 2^{-\ell_i} \le 1$ equals the minimum-weight subset $C^* \subseteq \{(i, d) : 1 \le i \le N, 1 \le d \le L_{\max}\}$ of dyadic width $\sum_{(i,d)\in C} 2^{-d} = N - 1$, "
            r"and every optimum is Kraft-complete ($\sum 2^{-\ell_i} = 1$)."
        ),
        "plain_summary": "Length-limited Huffman transforms identically into the Binary Coin Collector's Problem of target width N−1 via ∑(1 − 2^(−ℓ_i)) = N − 1!",
        "deep_explanation": (
            "Standards like DEFLATE ($L_{\\max} = 15$), JPEG ($L_{\\max} = 16$), and Zstandard ($L_{\\max} = 11$) cap codeword lengths tightly, breaking unconstrained Huffman (Fibonacci weights reach depth $N-1 = 285$!). "
            "Larmore and Hirschberg (1990) reframed the problem ingeniously: mint $L_{\\max}$ coin denominations $2^{-1}, 2^{-2}, \\dots, 2^{-L_{\\max}}$, where symbol $i$ offers one coin per level at cost $w_i$. "
            "Buying levels $1, \\dots, \\ell_i$ for symbol $i$ costs $w_i \\ell_i$ and buys width $\\sum_{d=1}^{\\ell_i} 2^{-d} = 1 - 2^{-\\ell_i}$. "
            "Summing over all $N$ symbols of a Kraft-complete code ($\\sum 2^{-\\ell_i} = 1$) gives exact total width $N - 1$! "
            "A sharp multi-level coin-exchange proof guarantees any cheapest coin set of width $N-1$ forms a monotone staircase ($n_1 \\ge \\dots \\ge n_{L_{\\max}}$) translating straight back into legal code lengths!"
        ),
        "proof_method": "Geometric identity $\\sum_{d=1}^{\\ell_i} 2^{-d} = 1 - 2^{-\\ell_i}$ + multi-level coin-exchange contradiction",
        "proof_steps": [
            "Kraft completeness: if an optimum $\\ell^*$ had $\\sum 2^{-\\ell_i^*} < 1$, shortening a depth-$D$ ($D \\ge 2$) symbol to $D-1$ keeps Kraft validity while strictly cutting cost by $w_i > 0$ — contradiction.",
            "Code $\\to$ Coins: for any Kraft-complete $\\ell$, $C(\\ell) = \\{(i, d) : 1 \\le d \\le \\ell_i\\}$ has weight $\\sum w_i \\ell_i$ and width $\\sum_{i=1}^N (1 - 2^{-\\ell_i}) = N - 1$, proving $W(C^*) \\le \\mathrm{OPT}(w, L_{\\max})$.",
            "Coins $\\to$ Code setup: let $C^*$ minimize weight at width $N-1$ with $n_d$ lightest coins at level $d$; assume for contradiction $n_d < n_{d+1}$ for some $d$.",
            "Coin-exchange contradiction: if $n_{d+1} \\ge 2$, replacing $(j, d+1)$ and another level-$(d+1)$ coin by unused $(j, d)$ preserves width $2^{-d}$ and cuts weight by $w_i > 0$. If $n_{d+1} = 1, n_d = 0$, integrality of $N-1$ supplies a deeper subset $S$ ($|S| \\ge 2$) of exact width $2^{-d}$ and weight $\\ge 2w_1$ replaceable by $(1, d)$ — contradiction!",
            "Hence $N = n_1 \\ge n_2 \\ge \\dots \\ge n_{L_{\\max}} \\ge 0$; setting $\\ell_i = |\\{d : i \\le n_d\\}| \\in [1, L_{\\max}]$ recovers $C^* = C(\\ell)$ and $\\mathrm{OPT}(w, L_{\\max}) \\le W(C^*)$. ∎",
        ],
        "key_example": "On Fibonacci weights $1, 1, 2, 3, 5, 8, 13, \\dots$, unconstrained Huffman builds a lopsided depth-$(N-1)$ spine, while DEFLATE caps at $L_{\\max} = 15$ — solved exactly by this reduction!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Nadia, why can't we just build a regular Huffman tree and trim every codeword longer than fifteen bits down to fifteen?"},
            {"speaker": "Nadia Calder", "emotion": "urgent", "text": "Trim a long codeword shorter and you smash straight through Kraft's budget of one! And Fibonacci frequencies stretch unconstrained Huffman to depth two hundred eighty-five!"},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "So Larmore and Hirschberg turned length-limited Huffman into... collecting dyadic brass coins of width two to the minus d that total N minus one?! How do coins know about prefix trees?!"},
            {"speaker": "Nadia Calder", "emotion": "triumphant", "text": "Geometric series! Buying coins one through L_i for symbol i gives width one minus two to the minus L_i. Sum over all N symbols and a Kraft-complete code totals EXACTLY N minus one!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: any optimal length-limited code is Kraft-complete—if slack remained, shortening a deepest codeword by one bit stays legal and saves positive weight!"},
            {"step_index": 1, "speaker": "Nadia Calder", "emotion": "excited", "text": "Step two: map any Kraft-complete code into coins by taking levels one through L_i for each symbol—their widths sum to N minus sum of two to the minus L_i, which is EXACTLY N minus one!"},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "curious", "text": "Step three: now prove the reverse! Take the cheapest coin set C star of width N minus one; suppose a deeper level d plus one picks MORE coins than level d."},
            {"step_index": 3, "speaker": "Master Gideon Crowe", "emotion": "dramatic", "text": "Step four: coin exchange! Two level d-plus-one coins trade for one unused level-d coin of the exact same width at strictly lower cost—and even if only one sits at d-plus-one, integrality of N minus one pulls deeper coins to match width two to the minus d! Contradiction!"},
            {"step_index": 4, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step five: therefore coin counts form a monotone staircase starting at n_1 equals N, reading directly back into valid optimal lengths L_i!"},
        ],
    },
    {
        "id": "V02-L1",
        "code": "V02 · L1",
        "paper": "V02",
        "series": "Huffman",
        "kind": "lemma",
        "difficulty": "Hard",
        "layer": 3,
        "label_short": "Exact Level-List Cardinality Law",
        "title": "Exact Level-List Cardinality",
        "formal_statement_latex": (
            r"With $|P_{L_{\max}}| = N$ and $|P_{d-1}| = N + \lfloor |P_d|/2 \rfloor$, after $t \in [0, L_{\max}-1]$ steps: "
            r"$|P_{L_{\max}-t}| = 2N - 1 - \lfloor (N - 1) / 2^t \rfloor$. "
            r"Since $L_{\max} \ge \lceil \log_2 N \rceil$, the final list always satisfies $2N - 2 \le |P_1| \le 2N - 1$."
        ),
        "plain_summary": "A closed-form law proves Package-Merge lists stay strictly below 2N elements at every level and ALWAYS hold at least 2N−2 items on level 1!",
        "deep_explanation": (
            "As Package-Merge pairs adjacent items and merges them with $N$ fresh coins at each level, two crucial worries arise: "
            "(1) Could list sizes blow up memory? (2) Could the final list $P_1$ ever contain *fewer* than $2N - 2$ packages, crashing `sum(P1[:2*N - 2])`? "
            "Lemma 1 settles both with one slick substitution: define the gap $u_t = 2N - 1 - |P_{L_{\\max}-t}|$. Every merge step simply right-shifts that gap in half ($u_{t+1} = \\lfloor u_t / 2 \\rfloor$)! "
            "Hence $|P_d| < 2N$ everywhere ($O(N)$ space) and at $t = L_{\\max}-1 \\ge \\lceil \\log_2 N \\rceil - 1$, $u_t \\in \\{0, 1\\}$ guarantees $|P_1| \\in \\{2N-2, 2N-1\\}$!"
        ),
        "proof_method": "Gap substitution $u_t = 2N - 1 - |P_{L_{\\max}-t}|$ & floor-halving identity",
        "proof_steps": [
            "Define deficit $u_t = 2N - 1 - |P_{L_{\\max}-t}|$; at $t = 0$, $|P_{L_{\\max}}| = N$ gives $u_0 = N - 1$.",
            "Substitute $|P_{L_{\\max}-t}| = 2N - 1 - u_t$ into $|P_{d-1}| = N + \\lfloor |P_d|/2 \\rfloor$: $u_{t+1} = N - 1 - \\lfloor (2N - 1 - u_t)/2 \\rfloor = -\\lfloor (-1 - u_t)/2 \\rfloor$.",
            "Apply the exact integer identity $-\\lfloor (-1 - u)/2 \\rfloor = \\lfloor u/2 \\rfloor$ (check both even and odd $u$) to obtain $u_{t+1} = \\lfloor u_t / 2 \\rfloor$.",
            "Induct on $t$: $u_t = \\lfloor (N-1)/2^t \\rfloor$, giving $|P_{L_{\\max}-t}| = 2N - 1 - \\lfloor (N-1)/2^t \\rfloor$.",
            "At $t = L_{\\max} - 1$, $L_{\\max} \\ge \\lceil \\log_2 N \\rceil$ forces $2^{L_{\\max}-1} \\ge N/2$, so $(N-1)/2^{L_{\\max}-1} < 2$, locking $u_{L_{\\max}-1} \\in \\{0, 1\\}$ and $|P_1| \\in \\{2N-2, 2N-1\\}$. ∎",
        ],
        "key_example": "In DEFLATE ($N=286, L_{\\max}=15$): $285 / 2^{14} < 1 \\implies u_{14} = 0$, so $|P_1| = 571$ — plenty of room to sum the lightest $2N-2 = 570$ packages!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Master Gideon, Package-Merge finishes by summing the first two N minus two packages of P one. How do we know P one never comes up short—or explodes our memory?"},
            {"speaker": "Master Gideon Crowe", "emotion": "playful", "text": "Watch this delicious change of variables! Don't count how big the list is—count how far SHORT of two N minus one it sits! Call that gap u sub t."},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "Wait—plugging two N minus one minus u into the pairing step collapses straight to u_{t+1} equals floor of u_t divided by two!"},
            {"speaker": "Master Gideon Crowe", "emotion": "triumphant", "text": "Every single level bit-shifts the gap right by one! So the list NEVER hits two N, and once L_max is at least ceil log two N, the final gap is zero or one—guaranteeing P one holds two N minus two or two N minus one items!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: define the gap u_t as two N minus one minus the list length. At t equals zero, length is N, so u_0 starts at N minus one."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: substitute two N minus one minus u_t into the pairing rule N plus floor of half the previous length—algebra simplifies u_{t+1} to minus floor of minus one minus u_t over two."},
            {"step_index": 2, "speaker": "Master Gideon Crowe", "emotion": "excited", "text": "Step three: apply the neat parity identity minus floor of minus one minus u over two equals floor of u over two—true for every even and odd integer!"},
            {"step_index": 3, "speaker": "Theo Holloway", "emotion": "warm", "text": "Step four: halving t times lands at u_t equals floor of N minus one over two to the t, giving the exact closed-form list size!"},
            {"step_index": 4, "speaker": "Master Gideon Crowe", "emotion": "triumphant", "text": "Step five: since L_max is at least ceil log two N, at the final step the ratio sits strictly below two—pinning u to zero or one, so P one always contains at least two N minus two packages!"},
        ],
    },
    {
        "id": "V02-T2",
        "code": "V02 · T2",
        "paper": "V02",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Hard",
        "layer": 4,
        "label_short": "Package-Merge Correctness & O(N L_max)",
        "title": "Package-Merge Correctness and Complexity",
        "formal_statement_latex": (
            r"Starting from sorted $P_{L_{\max}} = w$, let $P_{d-1}$ ($d = L_{\max},\dots,2$) be the sorted merge of $w$ with consecutive pair sums $(P_d[2j] + P_d[2j+1])$. "
            r"Then $\sum_{k=0}^{2N-3} P_1[k] = \mathrm{OPT}(w, L_{\max})$ in $O(N L_{\max})$ time and $O(N)$ space."
        ),
        "plain_summary": "Because target width N−1 is an integer, every level must pick an even count of coins — pairing neighbors and merging upward solves length-limited Huffman in O(N L_max)!",
        "deep_explanation": (
            "Naive height-capped dynamic programming costs $O(N^2 L_{\\max})$ time. Package-Merge slices that down to blazing $O(N L_{\\max})$ via a gorgeous parity argument! "
            "Start at the finest denomination $2^{-L_{\\max}}$: because every coarser coin and the integer target $N-1$ are exact multiples of $2^{-(L_{\\max}-1)}$, *every* feasible coin collection must pick an *even* number $2r$ of bottom coins! "
            "The cheapest $2r$ coins are simply the first $r$ consecutive pairs $(P[0]+P[1]), (P[2]+P[3]), \\dots$ glued into width-$2^{-(L_{\\max}-1)}$ packages (discarding any odd straggler!). "
            "Merge those packages with level-$(d-1)$ coins and climb all the way to level 1, where width $N-1 = (2N-2) \\cdot 2^{-1}$ simply picks the lightest $2N-2$ items!"
        ),
        "proof_method": "Downward induction on level $d = L_{\\max}, \\dots, 1$ + parity pairing + `V02-T1` & `V02-L1`",
        "proof_steps": [
            "Induction hypothesis ($d = L_{\\max}, \\dots, 1$): $P_d$ lists uniform width-$2^{-d}$ packages sorted by weight such that an optimal integer-width selection over denominations $\\ge d$ takes a prefix of $P_d$. Base $d = L_{\\max}$ is immediate.",
            "Step $d \\to d-1$ ($d \\ge 2$): since all coarser denominations and target $N-1$ are multiples of $2^{-(d-1)}$, any feasible choice selects an even count $2r$ from $P_d$.",
            "Optimality selects the $2r$ lightest packages, equal to the $r$ lightest consecutive pairs $(P_d[2j] + P_d[2j+1])$; any trailing odd item can never join an even prefix and is safely discarded.",
            "Merging these width-$2^{-(d-1)}$ packages with sorted level-$(d-1)$ coins yields sorted $P_{d-1}$. At $d=1$, target $N-1 = (2N-2)\\cdot 2^{-1}$ picks the $2N-2$ lightest items in $P_1$ (feasible by `V02-L1`), equaling $\\mathrm{OPT}(w, L_{\\max})$ by `V02-T1`.",
            "Complexity: initial sorting takes $O(N \\log N)$, and each of $L_{\\max}-1$ levels pairs and linearly merges sorted lists of size $< 2N$ (`V02-L1`) in $O(N)$, totaling $O(N L_{\\max})$ time and $O(N)$ space. ∎",
        ],
        "key_example": "Zopfli, libdeflate, OxiPNG, and mozjpeg run this exact algorithm on 286 symbols and $L_{\\max} = 15$ in just 14.23 ms in Rust!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Nadia, we turned length-limited Huffman into coin collecting—now how does Package-Merge crush quadratic DP down to O of N times L_max?"},
            {"speaker": "Nadia Calder", "emotion": "excited", "text": "Parity! Look at the tiniest coins on the bottom shelf: every bigger coin is twice as wide, and our target N minus one is a whole integer—so ANY legal collection MUST grab an EVEN number of bottom coins!"},
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "WAIT A SECOND! If you always take an even prefix of a sorted list, you can solder adjacent pairs into double-width packages, toss any lone odd straggler, and merge with the shelf above!"},
            {"speaker": "Nadia Calder", "emotion": "triumphant", "text": "Climb straight up to half-width coins, add the first two N minus two weights in P one, and—boom—optimal DEFLATE and JPEG lengths in O of N L_max!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step one: induct downward from L_max to level one—P_d always holds uniform width two-to-the-minus-d packages sorted by weight."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "excited", "text": "Step two: at level d, all coarser coins and target N minus one are multiples of two to the minus d minus one—forcing every valid solution to choose an EVEN count two r from P_d!"},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Step three: optimality picks the two r lightest packages, which are identically the r lightest consecutive pairs—any odd leftover at the tail can never join an even prefix!"},
            {"step_index": 3, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step four: merge those double-width packages with level d-minus-one coins into sorted P_{d-1}. At level one, grabbing the lightest two N minus two items hits exact width N minus one by Lemma One and Theorem One!"},
            {"step_index": 4, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step five: since Lemma One caps every list below two N, each of L_max minus one two-pointer merges runs in O of N—total O of N L_max time and O of N space!"},
        ],
    },
    # ==================== V19 ====================
    {
        "id": "V19-L1",
        "code": "V19 · L1",
        "paper": "V19",
        "series": "Huffman",
        "kind": "lemma",
        "difficulty": "Hard",
        "layer": 2,
        "label_short": "Bellman Optimality & Weight Quadrangle",
        "title": "Bellman Optimality and Weight Quadrangle Identity",
        "formal_statement_latex": (
            r"For optimal alphabetic coding on ordered weights $w_1,\dots,w_N$, $C[1][N] = C^*$ where $C[i][j] = W(i,j) + \min_{i \le k < j}(C[i][k] + C[k+1][j])$. "
            r"Moreover, for all $a \le b \le c \le d$, $W(i,j) = \sum_{t=i}^j w_t$ satisfies monotonicity ($W(b,c) \le W(a,d)$) and the exact quadrangle identity $W(a,c) + W(b,d) = W(a,d) + W(b,c)$."
        ),
        "plain_summary": "Preserving alphabetical key order locks every subtree to a contiguous range [i, j], and interval weights W(i, j) satisfy the quadrangle identity with exact equality!",
        "deep_explanation": (
            "Standard Huffman (`M01-T1`) permutes symbols freely by frequency — disastrous when a database index needs range queries (`k1 < k2 ⇔ c(k1) < c(k2)`) directly on compressed bitstrings! "
            "With leaves locked in order $1, \\dots, N$ left-to-right, every root split partitions leaves into contiguous slices $[i, k]$ and $[k+1, j]$, deepening every leaf in $[i, j]$ by 1 (cost $W(i, j)$). "
            "Crucially, because $W(i, j) = P_j - P_{i-1}$ is a prefix-sum difference, it satisfies the quadrangle identity $W(a,c)+W(b,d)=W(a,d)+W(b,c)$ identically — unlocking Knuth–Yao's quadratic speedup (`V19-T1`)!"
        ),
        "proof_method": "Subtree-span induction on $j - i$ + prefix-sum algebra",
        "proof_steps": [
            "Bellman recurrence: splitting an ordered tree on leaves $i, \\dots, j$ at its root creates contiguous subtrees $[i, k]$ and $[k+1, j]$, increasing every leaf's depth by 1 and adding $\\sum_{t=i}^j w_t = W(i, j)$; induction on $j - i$ gives $C[1][N] = C^*$.",
            "Introduce prefix sums $P_u = \\sum_{t=1}^u w_t$ ($P_0 = 0$) so $W(i, j) = P_j - P_{i-1}$.",
            "Expand both sides of the quadrangle identity: $W(a,c) + W(b,d)$ and $W(a,d) + W(b,c)$ both equal $P_c + P_d - P_{a-1} - P_{b-1}$ identically!",
            "Positive weights $w_t > 0$ on $[b, c] \\subseteq [a, d]$ immediately prove monotonicity $W(b, c) \\le W(a, d)$. ∎",
        ],
        "key_example": "For $a=1, b=2, c=3, d=4$: $W(1,3)+W(2,4) = (w_1+w_2+w_3)+(w_2+w_3+w_4) = (w_1+w_2+w_3+w_4)+(w_2+w_3) = W(1,4)+W(2,3)$.",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Beatrix, why does insisting on alphabetical codeword order shatter Huffman's greedy merge so badly?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Because in a compressed dictionary index, you can't drag 'Zebra' across the room to pair it with 'Aardvark'! Every subtree has to span one unbroken slice from leaf i to leaf j."},
            {"speaker": "Theo Holloway", "emotion": "thoughtful", "text": "So splitting the root cuts i..j into i..k and k+1..j, adding slice weight W(i, j)—classic Gilbert–Moore interval DP, except naively that's cubic O of N cubed!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Ah, but watch what Lemma One unlocks! Because interval weights are differences of prefix sums, W obeys the quadrangle identity with EXACT equality—the golden key to slashing cubic DP straight down to quadratic!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: splitting an ordered tree at its root cuts leaves into contiguous slices i..k and k+1..j, adding one bit to every leaf's depth—weight W(i, j). Induction on span proves C[1][N] equals C star."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "warm", "text": "Step two: write every slice weight W(i, j) as prefix sum P_j minus P_{i-1}."},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Step three: expand W(a,c) plus W(b,d) and W(a,d) plus W(b,c)—BOTH equal P_c plus P_d minus P_{a-1} minus P_{b-1} identically!"},
            {"step_index": 3, "speaker": "Theo Holloway", "emotion": "triumphant", "text": "Step four: and because every weight w_t is positive, any smaller nested slice [b, c] inside [a, d] trivially weighs less—monotonicity proved!"},
        ],
    },
    {
        "id": "V19-T1",
        "code": "V19 · T1",
        "paper": "V19",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Hard",
        "layer": 3,
        "label_short": "Knuth–Yao Quadrangle DP in Θ(N²)",
        "title": "Knuth–Yao Quadrangle Inequality and Θ(N²) DP",
        "formal_statement_latex": (
            r"DP table $C$ satisfies $C[a][c] + C[b][d] \le C[a][d] + C[b][c]$ for all $1 \le a \le b \le c \le d \le N$, "
            r"and its leftmost optimal splits obey monotonicity $r[i][j-1] \le r[i][j] \le r[i+1][j]$. "
            r"Restricting $k \in [r[i][j-1], r[i+1][j]]$ computes $C[1][N]$ in $\Theta(N^2)$ time."
        ),
        "plain_summary": "The quadrangle inequality propagates into the DP table C, forcing optimal splits to shift monotonically so telescoping search windows slash DP from O(N³) to Θ(N²)!",
        "deep_explanation": (
            "Donald Knuth (1971) and Frances Yao (1980) established one of dynamic programming's finest speedups! "
            "Split monotonicity $r[i][j-1] \\le r[i][j] \\le r[i+1][j]$ has a vivid physical meaning: hanging extra weight on the right end of a balanced tree can only pull its optimal balance point to the *right*, never to the left! "
            "Restricting each cell's search to $[r[i][j-1], r[i+1][j]]$ makes adjacent window boundaries cancel in a telescoping sum across each fixed diagonal $L = j - i$ — totaling at most $2N$ split checks per diagonal, or $\\Theta(N^2)$ overall!"
        ),
        "proof_method": "Span induction on $\\Delta = d - a$ + crossing-split swap + diagonal telescoping",
        "proof_steps": [
            "Induct on span $\\Delta = d - a \\ge 0$ to prove $C[a][c] + C[b][d] \\le C[a][d] + C[b][c]$. Let $x = r[a][d]$ and $y = r[b][c]$.",
            "Crossing-split swap ($a < b < c < d$, assume $x \\le y$ w.l.o.g.): $x \\in [a, c)$ and $y \\in [b, d)$ are valid splits for $[a, c]$ and $[b, d]$.",
            "By optimality, weight quadrangle identity (`V19-L1`), and induction on shorter span $x+1 \\le y+1 \\le c \\le d$: $C[a][c] + C[b][d] \\le C_x[a][c] + C_y[b][d] \\le C_x[a][d] + C_y[b][c] = C[a][d] + C[b][c]$.",
            "Split monotonicity: applying quadrangle to $k+1 < k'+1 \\le j-1 < j$ gives $C_{k'}[i][j-1] - C_k[i][j-1] \\ge C_{k'}[i][j] - C_k[i][j]$; setting $k' = r[i][j-1]$ forces $r[i][j] \\ge r[i][j-1]$ (and symmetrically $\\le r[i+1][j]$).",
            "Telescoping: across fixed length $L = j - i$, total split checks $\\sum_{i=1}^{N-L}(r[i+1][i+L] - r[i][i+L-1] + 1) \\le 2N$; summing over $L = 2,\\dots,N-1$ gives $\\Theta(N^2)$ time. ∎",
        ],
        "key_example": "At $N = 1\\,500$, Knuth–Yao cuts split checks from $N^3/6 \\approx 560\\text{ million}$ down to $\\approx 2.25\\text{ million}$ — a 250× speedup!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Beatrix, why does the optimal root split NEVER drift backward to the left when you append a new key onto the right end of an interval?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Think of a brass balance beam! Hang an extra weight on the right arm, and the fulcrum can only slide rightward to restore balance—never leftward!"},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "And Yao proved that cleanly by inducting on span d minus a using the quadrangle inequality—then summing the search windows along every diagonal makes all the interior split points telescope away!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Slashing cubic O of N cubed right down to quadratic theta of N squared—and unlocking fast sequence alignment and matrix-chain DP along the way!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one: induct on the total span d minus a, picking optimal roots x for [a, d] and y for [b, c]."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "curious", "text": "Step two: assuming x is at most y, notice x is a legal split for [a, c] and y is a legal split for [b, d]!"},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "excited", "text": "Step three: combine optimality, Lemma One's weight quadrangle equality, and the induction hypothesis on the shorter span—proving C[a][c] plus C[b][d] is at most C[a][d] plus C[b][c]!"},
            {"step_index": 3, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step four: plug two candidate splits k and k prime into that quadrangle inequality—any split beating k on [i, j-1] STILL beats k on [i, j], locking r[i][j] monotonically between r[i][j-1] and r[i+1][j]!"},
            {"step_index": 4, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step five: sum those search intervals across an entire fixed-length diagonal—every middle r cancels out in a telescoping sum capped at two N, delivering theta of N squared!"},
        ],
    },
    {
        "id": "V19-T2",
        "code": "V19 · T2",
        "paper": "V19",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Hard",
        "layer": 4,
        "label_short": "Garsia–Wachs & Two-Parity Binary Search",
        "title": "Garsia–Wachs Cost Equivalence and Parity Monotonicity",
        "formal_statement_latex": (
            r"In Garsia–Wachs Phase 1 on $a[0..m)$ ($a[0]=a[m]=+\infty$) merging the leftmost index $i$ with $a[i-1] \le a[i+1]$: "
            r"(1) summing all $N-1$ merged weights $s = a[i-1] + a[i]$ equals the optimal alphabetic cost $C[1][N]$; "
            r"(2) strictly left of $i$, BOTH the even prefix $(a[0], a[2], \dots)$ and odd prefix $(a[1], a[3], \dots)$ are strictly decreasing, locating the insertion index $j$ in $O(\log N)$ comparisons."
        ),
        "plain_summary": "Garsia–Wachs computes exact optimal alphabetic cost in O(N) space and O(N log N) comparisons via two binary searches over strictly decreasing even and odd prefixes!",
        "deep_explanation": (
            "Can we beat Knuth–Yao's $\\Theta(N^2)$ time and $\\Theta(N^2)$ table space? YES! "
            "Garsia and Wachs (1977) pulled off an audacious maneuver: in Phase 1, merge the leftmost locally minimal pair ($a[i-1] \\le a[i+1]$) into $s = a[i-1]+a[i]$, and slide $s$ *backward to the left* past all lighter nodes! "
            "Even though that temporarily scrambles key order, the Garsia–Wachs theorem proves Phase 2 builds a true *alphabetic* tree with identical leaf depths — so by our internal-weight lemma (`M01-L1`), simply summing the $N-1$ merge weights in Phase 1 ALREADY equals $C[1][N]$! "
            "And `V19_solution.{py,rs}` exploits a hidden gem: leftmost minimality forces *both* even-indexed and odd-indexed prefixes left of $i$ to be strictly decreasing, locating insertion target $j$ in $O(\\log N)$ comparisons!"
        ),
        "proof_method": "Garsia–Wachs depth preservation + internal-weight lemma (`M01-L1`) + even/odd parity split",
        "proof_steps": [
            "Cost equivalence: by the Garsia–Wachs theorem, Phase 2 builds an ordered binary tree with the exact same leaf depths as Phase 1's merge tree $\\mathcal{M}$.",
            "Invoke `M01-L1`: every internal node of $\\mathcal{M}$ contributes its merged weight $s$ once per descendant leaf, so $\\sum w_t \\mathrm{depth}_{\\mathcal{M}}(t)$ equals the sum of all $N-1$ Phase 1 merge weights.",
            "Two-parity monotonicity: leftmost minimality of $i$ forces $a[t-1] > a[t+1]$ for every $1 \\le t < i$.",
            "Separating even and odd $t$ yields TWO strictly decreasing prefixes $a[0] > a[2] > \\dots$ and $a[1] > a[3] > \\dots$ up to $i-1$, letting two independent binary searches locate $\\max(j_e, j_o)$ in $O(\\log N)$ comparisons.",
            "After deleting $a[i-1], a[i]$ and inserting $s$ at $j+1$, indices $< j$ stay untouched; if $a[j-1] \\le s$, pushing the suffix distance onto a `todo` stack restores the leftmost-minimal invariant across all $N-1$ merges. ∎",
        ],
        "key_example": "`V19_solution.rs` solves $N = 1\\,500$ in $O(N)$ memory in just 15.28 ms — never allocating a $1500 \\times 1500$ DP matrix!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "awe", "text": "Nadia, wait—Garsia–Wachs literally breaks alphabetical order in Phase One by sliding merged pairs backward to the left, yet STILL nails the exact optimal alphabetic cost?!"},
            {"speaker": "Nadia Calder", "emotion": "excited", "text": "It looks like pure sleight of hand! Phase Two guarantees a legal order-preserving tree exists with the EXACT same leaf depths—so by our internal-weight lemma from M01, summing the N minus one merge weights gives the answer immediately!"},
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "And why does your code split the left prefix into EVEN indices and ODD indices?"},
            {"speaker": "Nadia Calder", "emotion": "triumphant", "text": "Because picking the leftmost i where a[i-1] is at most a[i+1] forces a[t-1] strictly greater than a[t+1] everywhere earlier! Separate even and odd lanes—BOTH are strictly decreasing, so two binary searches pinpoint the reinsertion slot in O of log N comparisons!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Step one: recall the Garsia–Wachs theorem—Phase Two always constructs an order-preserving binary tree sharing the exact leaf depths of Phase One's merge tree M."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "excited", "text": "Step two: apply Lemma One from M01! Since leaf depths match identically, the optimal alphabetic cost equals the sum of all N minus one merged weights in Phase One!"},
            {"step_index": 2, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step three: now inspect every index t strictly left of our leftmost merge i—each must violate the merge rule, forcing a[t-1] strictly greater than a[t+1]."},
            {"step_index": 3, "speaker": "Nadia Calder", "emotion": "excited", "text": "Step four: untangle even and odd positions! That two-step inequality splits cleanly into a[0] > a[2] > a[4]... AND a[1] > a[3] > a[5]...—two monotone lists ready for twin O of log N binary searches!"},
            {"step_index": 4, "speaker": "Master Gideon Crowe", "emotion": "triumphant", "text": "Step five: after inserting s at j plus one, everything left of j stays untouched—and if a[j-1] is at most s, a tiny todo stack resumes deferred merges cleanly across all N minus one rounds!"},
        ],
    },
    # ==================== XH08 ====================
    {
        "id": "XH08-T1",
        "code": "XH08 · T1",
        "paper": "XH08",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Hard",
        "layer": 3,
        "label_short": "Gallager's Sibling Property ⇔ Optimal",
        "title": "Gallager's Sibling Property Theorem",
        "formal_statement_latex": (
            r"A full binary tree $T$ with $r \ge 1$ leaves of positive weights $w_1, \dots, w_r > 0$ is an optimal Huffman tree "
            r"if and only if $T$ satisfies the Sibling Property: its nodes admit a listing $v_{2r-1}, \dots, v_1$ (root $v_{2r-1}$) with "
            r"(1) $w(v_{2r-1}) \ge w(v_{2r-2}) \ge \cdots \ge w(v_1)$, and (2) every pair $(v_{2j}, v_{2j-1})$ ($1 \le j < r$) consists of siblings."
        ),
        "plain_summary": "A full binary tree is Huffman-optimal if and only if its nodes list in non-increasing weight order with every adjacent pair being siblings!",
        "deep_explanation": (
            "Static Huffman (`M01-T1`) demands two passes over the file plus a frequency-table header. "
            "How can an encoder instead maintain an optimal Huffman tree *live, character by character*, without rebuilding from scratch? "
            "Robert Gallager (1978) unlocked online adaptation with a local structural mirror: **The Sibling Property**! "
            "List every node from bottom to top in Huffman's merge order — weights stay non-decreasing and siblings sit side-by-side. "
            "Remarkably, the converse holds too (*if and only if*): so long as your live updates keep weights sorted along the fixed sibling slots after each $+1$ increment, your tree stays 100% Huffman-optimal at every instant!"
        ),
        "proof_method": "Necessity via Huffman merge order + sufficiency via bottom-pair contraction induction",
        "proof_steps": [
            "Necessity (⇒): build $T$ by Huffman's greedy merges (`M01-T1`). At step $j$, merge the two lightest active roots $(x_j, y_j)$ into parent $p_j$ of weight $w(x_j)+w(y_j) \\ge \\max(w(x_j), w(y_j))$.",
            "Number $(v_{2j-1}, v_{2j}) = (x_j, y_j)$ and root $v_{2r-1}$; since minimum active weight never decreases (`M01-T2`), $w(v_1) \\le \\dots \\le w(v_{2r-1})$ with adjacent sibling pairs; reversing satisfies Definition 1.",
            "Sufficiency (⇐): induct on $r \\ge 1$ (base $r=1$ trivial). For $r \\ge 2$, the bottom sibling pair $(v_2, v_1)$ minimizes weight across all nodes of $T$.",
            "Neither $v_1$ nor $v_2$ can be internal: any internal node $x$ with positive children $a, b$ obeys $w(a) < w(a)+w(b) = w(x)$, contradicting minimality. Hence $(v_1, v_2)$ are two lightest leaves paired as siblings under parent $p$.",
            "Collapse $(v_1, v_2)$ into leaf $p$ of weight $w(v_1)+w(v_2)$: the Sibling Property survives on the remaining $2(r-1)-1$ nodes. By induction the collapsed tree is Huffman-optimal; re-expanding $p$ yields an optimal Huffman tree on $w_1,\\dots,w_r$. ∎",
        ],
        "key_example": "In FGK coding, the unique weight-0 NYT leaf sits anchored at minimum slot $52 - 2m$, preserving Huffman optimality over all seen symbols after every single letter!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Beatrix, how can an adaptive Huffman tree stay optimal after EVERY incoming letter without tearing itself down and rebuilding from scratch?"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "awe", "text": "Through Robert Gallager's 1978 Sibling Property! It transforms global Huffman optimality into a tidy, inspectable roster invariant."},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "List the nodes from the root down to the bottom: if weights never rise AND every consecutive pair of slots are siblings, the tree IS an optimal Huffman tree—if and only if?!"},
            {"speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "If and only if! Because the bottom pair has the smallest weight in the whole tree, neither can be internal—they MUST be the two lightest leaves! Collapse them, induct, and single-pass adaptive Huffman springs to life!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step one, necessity: trace Huffman's greedy merges one by one. Each parent weighs at least either of its two lightest children."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "warm", "text": "Step two: number each merged pair back-to-back from the bottom up! Because minimum weights never fall, the list stays sorted with siblings side by side—reverse it for Definition One."},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "focused", "text": "Step three, sufficiency: induct on the leaf count r. For r at least two, the bottom sibling pair v_2 and v_1 owns the lowest weight in the entire tree."},
            {"step_index": 3, "speaker": "Master Gideon Crowe", "emotion": "excited", "text": "Step four: could v_1 or v_2 be an internal node? Impossible—with positive leaf weights, any internal node strictly outweighs its own children! So v_1 and v_2 MUST be two lightest leaves!"},
            {"step_index": 4, "speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Step five: collapse v_1 and v_2 into their parent p! The Sibling Property still holds on the r minus one remaining weights, so induction hands us an optimal Huffman tree upon re-expansion!"},
        ],
    },
    {
        "id": "XH08-T2",
        "code": "XH08 · T2",
        "paper": "XH08",
        "series": "Huffman",
        "kind": "theorem",
        "difficulty": "Hard",
        "layer": 4,
        "label_short": "FGK Invariance, Acyclicity & NYT Shortcut",
        "title": "Invariant Preservation and Acyclicity of FGK Updates",
        "formal_statement_latex": (
            r"After every character $c \in S$ under FGK rules: "
            r"(1) no block-leader swap exchanges $u$ with an ancestor or descendant, so $T$ remains an acyclic full binary tree; "
            r"(2) $T$ preserves the Sibling Property across positions $52,\dots,52-2m$, and on an NYT split, setting $w(\text{old\_NYT})=1$ and starting `update` at `parent[old_NYT]` is exact."
        ),
        "plain_summary": "Excluding solely parent[u] from block-leader swaps guarantees zero cycles, restores monotonicity even for NYT's sibling, and proves the zero-scan NYT shortcut exact.",
        "deep_explanation": (
            "FGK adaptive coding has one infamous bug that wrecks careless implementations: before incrementing node $u$'s weight, you swap $u$ with the highest-numbered node $v$ sharing $w(v) = w(u)$ — what if $v$ is an *ancestor* of $u$?! Swapping a subtree with its own ancestor rips the tree into a cycle! "
            "Theorem 2 proves a startling fact: any proper ancestor $a$ weighs $w(a) = w(u) + \\sum_{z \\in \\mathcal{S}(u,a)} w(z)$, and because NYT is the *sole* zero-weight subtree anywhere in $T$, **only** `parent[u]` (when $u$ is NYT's sibling) can ever tie $w(u)$! "
            "So excluding `v == parent[u]` guarantees complete acyclicity — and the momentary 1-step monotonicity dip is repaired immediately on the very next iteration at `parent[u]`!"
        ),
        "proof_method": "Path-weight decomposition + unique zero-weight NYT + two-case block-leader analysis",
        "proof_steps": [
            "No descendant swaps: inductively every parent holds a strictly higher slot number `num` than its children; since any swap partner $v$ satisfies `num[v] > num[u]`, $v$ can never be a descendant of $u$.",
            "Only possible ancestor: for any proper ancestor $a$ of $u$, $w(a) = w(u) + \\sum_{z \\in \\mathcal{S}(u, a)} w(z)$ over off-path siblings; equality requires every $z$ to weigh 0, which happens ONLY for `parent[u]` when $u$ is NYT's sibling. Excluding `parent[u]` guarantees disjoint subtrees and acyclicity.",
            "Standard block-leader case (`node_at[h] != parent[u]`): swapping equal-weight subtrees preserves the weight sequence and sibling pairs (slot numbers stay bound to positions); moving $u$ to top slot $h$ of block $w$ lets $+1$ preserve monotonicity.",
            "NYT-sibling case (`node_at[h] == parent[u]`): $u$ swaps to $h-1$ and increments to $w+1 > w$, temporarily inverting $(h-1, h)$; the very next iteration visits `parent[u]` at $h$ (block top), performs no swap, and increments it to $w+1$, instantly restoring monotonicity!",
            "NYT split shortcut: at $k = 52-2m$, `old_NYT` was the unique weight-0 node (all slots $> k$ have weight $\\ge 1$), so `update(old_NYT)` never swaps, sets `weight[old_NYT] = 1`, and proceeds directly to `parent[old_NYT]`. ∎",
        ],
        "key_example": "Right after the first letter `'a'` arrives, `'a'` has weight 1, NYT has weight 0, and their root parent ALSO has weight 1 — without `v != parent[u]`, `'a'` would try to swap with its own root parent!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "urgent", "text": "Master Gideon, help! When FGK swaps node u with the highest-numbered node of the same weight, what stops u from swapping with its OWN ancestor and tangling the tree into a cycle?!"},
            {"speaker": "Master Gideon Crowe", "emotion": "warm", "text": "Weigh any ancestor a above u: it equals u's weight PLUS every off-path sibling branching off the path up to a!"},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "Oh! And because the Not-Yet-Transmitted leaf is the ONLY zero-weight node in the entire tree, the ONLY ancestor that can EVER tie u's weight is u's immediate parent—right when u sits beside NYT!"},
            {"speaker": "Master Gideon Crowe", "emotion": "triumphant", "text": "Forbid just parent of u, and cycles become mathematically impossible! Better yet, on an NYT split, old_NYT already sits atop weight zero—so set its weight to one and leap straight to its parent with zero scan!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Master Gideon Crowe", "emotion": "focused", "text": "Step one: every parent strictly outnumbers its children—so swapping only upward to higher numbers can never pick a descendant of u."},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "excited", "text": "Step two: sum off-path sibling weights up to any proper ancestor a. Since NYT is the sole zero-weight subtree, ONLY parent of u can ever tie u's weight—excluding parent guarantees disjoint subtrees and zero cycles!"},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "warm", "text": "Step three: swapping two equal-weight nodes leaves the slot-weight list untouched while keeping sibling slots intact. If the block leader isn't parent[u], u glides to top slot h and increments cleanly!"},
            {"step_index": 3, "speaker": "Master Gideon Crowe", "emotion": "playful", "text": "Step four: what if parent[u] IS the block leader at h? Then u moves to h minus one and ticks up to w plus one—creating a one-tick inversion that the VERY NEXT loop step fixes by ticking parent[u] at h up to w plus one!"},
            {"step_index": 4, "speaker": "Nadia Calder", "emotion": "triumphant", "text": "Step five: on an NYT split, every higher slot already weighs at least one—so old_NYT never swaps, flips directly to weight one, and jumps straight to parent[old_NYT]!"},
        ],
    },
    {
        "id": "XH08-C1",
        "code": "XH08 · C1",
        "paper": "XH08",
        "series": "Huffman",
        "kind": "corollary",
        "difficulty": "Hard",
        "layer": 4,
        "label_short": "53-Node Array FGK & ≤ 2·OPT Bound",
        "title": "Complexity and Single-Pass Overhead",
        "formal_statement_latex": (
            r"Both verified 53-node flat-array FGK implementations encode $S$ in $O(|S||\Sigma|)$ time ($O(|S|)$ for $|\Sigma|=26$) and $O(|\Sigma|)$ fixed tree space ($2|\Sigma|+1 = 53$ entries), "
            r"emitting at most $2\,\mathrm{OPT}_{\text{static}}(S) + O(|\Sigma| \log |\Sigma|)$ bits without buffering or transmitting a frequency table."
        ),
        "plain_summary": "The entire adaptive tree lives in five 53-entry L1-cache arrays, compresses in one pass with zero frequency header, and emits at most 2·OPT_static + O(|Σ| log |Σ|) bits.",
        "deep_explanation": (
            "What is the price of compressing live on-the-fly without ever peeking at future symbol frequencies? "
            "Knuth (1985) and Vitter (1987) proved FGK never exceeds twice the optimal two-pass static Huffman length (plus a modest startup constant for first occurrences) — with zero buffering latency and zero header! "
            "For a fixed 26-letter alphabet, a full binary tree with one NYT leaf holds at most $2 \\cdot 26 + 1 = 53$ nodes: the entire engine resides in five tiny 53-element L1-cache arrays (or 53 fixed ASIC registers without external DRAM)!"
        ),
        "proof_method": "Fixed tree-size count $2|\\Sigma|+1$ + Knuth–Vitter single-pass overhead bound via `XH08-T1` & `XH08-T2`",
        "proof_steps": [
            "Any full binary tree over $m \\le |\\Sigma|$ seen symbols plus 1 NYT leaf has exactly $2m + 1 \\le 2|\\Sigma| + 1 = 53$ nodes — strictly $O(|\\Sigma|)$ fixed space.",
            "Per character, `update` walks up the root path ($O(|\\Sigma|)$ steps) scanning `node_at[nu+1..51]` directly inside L1 cache, giving $O(|S||\\Sigma|)$ time ($O(|S|)$ for fixed alphabet).",
            "By `XH08-T1` and `XH08-T2`, the Sibling Property holds after every letter, and Knuth–Vitter potential analysis bounds total emitted bits by $2\\,\\mathrm{OPT}_{\\text{static}}(S) + O(|\\Sigma|\\log|\\Sigma|)$. ∎",
        ],
        "key_example": "From classic Unix `compact` to low-latency IoT beacons, a device compresses live telemetry from byte zero inside just 53 fixed array slots!",
        "explanation_dialogue": [
            {"speaker": "Theo Holloway", "emotion": "curious", "text": "Nadia, if FGK compresses blind without ever reading the whole dispatch first, how badly can it lose against an oracle two-pass static Huffman encoder?"},
            {"speaker": "Nadia Calder", "emotion": "warm", "text": "Knuth proved an airtight worst-case cap: at most twice the static optimum plus a tiny startup fee for introducing new letters—with zero header and zero waiting!"},
            {"speaker": "Theo Holloway", "emotion": "excited", "text": "And for twenty-six letters plus one NYT leaf, the whole adaptive tree never grows past fifty-three slots—tiny enough to live permanently inside L1 cache or fifty-three brass registers!"},
            {"speaker": "Nadia Calder", "emotion": "triumphant", "text": "From Unix compact to drifting sensor streams—adaptive Huffman proves you don't need a crystal ball to start compressing right now!"},
        ],
        "proof_dialogue": [
            {"step_index": 0, "speaker": "Nadia Calder", "emotion": "focused", "text": "Step one: a full binary tree with m seen leaves plus one NYT leaf holds exactly two m plus one nodes—capped at fifty-three fixed entries for twenty-six letters!"},
            {"step_index": 1, "speaker": "Theo Holloway", "emotion": "warm", "text": "Step two: each incoming symbol walks at most O of alphabet size steps up to root, scanning flat L1-cache arrays for total O of S times Sigma time."},
            {"step_index": 2, "speaker": "Prof. Beatrix Halstead", "emotion": "triumphant", "text": "Step three: Theorems One and Two maintain Huffman optimality at every single character, and Knuth–Vitter analysis caps total single-pass output at twice the static optimum plus O of Sigma log Sigma bits!"},
        ],
    },
]
