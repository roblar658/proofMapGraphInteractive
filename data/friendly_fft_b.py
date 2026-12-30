"""Friendly everyday explanations, interactive Q&A, and step-by-step proof guides
for the 28 medium and hard FFT theorem, lemma, and corollary nodes (FM08 through XH18).
"""

from __future__ import annotations

FRIENDLY_FFT_B: dict[str, dict] = {
    "FM08-T1": {
        "deep_explanation": (
            r"The Sylvester–Hadamard matrix $H_k$ is a square table of $+1$ and $-1$ signs indexed by $k$-bit patterns, "
            r"where row $u$ and column $x$ record the parity character $\chi_u(x) = (-1)^{\langle u, x \rangle}$. "
            r"Because the mod-2 inner product is symmetric, $H_k$ equals its own transpose, and its rows act like mutually perpendicular waves over the Boolean hypercube $\mathbb{Z}_2^k$. "
            r"Squaring $H_k$ gives $2^k I_{2^k}$ because every row reinforces itself across all $2^k$ columns while any two distinct rows agree on half the columns and disagree on the other half, cancelling cleanly to zero. "
            r"This involution property means the inverse Walsh–Hadamard transform is the exact same operation as the forward transform, scaled down by $2^k$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Okay, picture a whole wall of light switches that only ever point up or down. How can a giant checkerboard of pluses and minuses undo itself simply by running the exact same shuffle twice?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Think of each row as a secret handshake made of coin flips tied to those switches! When a row meets itself, every plus hugs a plus and every minus hugs a minus, so every single spot adds up in full harmony.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And when two different rows meet, they have to disagree on at least one light switch! Flipping that one switch pairs up every matching room with a mirror-image room of the opposite sign, so the whole tally wipes out to zero!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "That clean cancellation is a huge gift in practice. It means you never need to build a separate reverse machine — running the forward board one more time and dividing by the number of settings takes you straight back home.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do two different rows always cancel out so perfectly?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Because the two rows cannot be identical, there is guaranteed to be at least one switch where one row cares about it and the other does not. Grouping every board setting with its twin that has that one switch flipped creates perfect plus-and-minus pairs that erase each other!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Oh, like pairing every person voting yes with a partner voting no — you do not even have to count them individually to know the final vote is a tie!",
                    },
                ],
            },
            {
                "question": "What does symmetry mean for the big sign table?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "It means reading down a column gives the exact same pattern of pluses and minuses as reading across the matching row. Flipping the table along its diagonal changes nothing at all!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "amused",
                        "text": "Which is why inputs and frequencies treat each other as total equals — there is no awkward one-way twist to untangle later.",
                    },
                ],
            },
            {
                "question": "Why do we have to divide by the table size after running it twice?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "When a row lines up with itself, every single column chips in a plus one, so the diagonal piles up to the full width of the table instead of just one. Dividing at the end shrinks that amplified echo back to the original strength.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "And since the table size is always a doubling number like four, eight, or sixteen, dividing is just halving a few times!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof has two clean halves: first, induction on the bit-width $k$ shows that the recursive Kronecker construction $H_k = H_1 \otimes H_{k-1}$ matches the explicit parity character formula $(-1)^{\langle u, x \rangle}$ and is therefore symmetric. "
            r"Second, expanding the entries of $H_k^2$ reduces each dot product to a single character sum over $\mathbb{Z}_2^k$, where equal indices sum $2^k$ ones while distinct indices pair every bit-vector with a single-bit neighbor of opposite sign to cancel identically to zero."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"For $k = 1$, the base matrix $H_1$ has rows $(1, 1)$ and $(1, -1)$. "
                    r"Checking all four pairs $(u_0, x_0) \in \{0, 1\}^2$ confirms that $(-1)^{u_0 x_0}$ equals $-1$ only when $u_0 = x_0 = 1$ and $+1$ otherwise, matching $H_1$ entry by entry."
                ),
                "why_needed": (
                    r"Every inductive proof needs a verified starting rung; checking $H_1$ anchors the parity formula before scaling up to larger $k$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Starting with a tiny two-by-two table makes it easy to check by eye — only the bottom-right corner flips to minus.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right! One switch, four tiny boxes, and our rule nails every single one before we start doubling the board.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Assuming the formula holds for $k-1$ bits, splitting $u$ and $x$ into their highest bits $(u_{k-1}, x_{k-1})$ and lower $(k-1)$-bit suffixes $(u', x')$ matches the $2 \times 2$ block structure of $H_1 \otimes H_{k-1}$. "
                    r"Multiplying the outer sign $(-1)^{u_{k-1} x_{k-1}}$ by the inner sign $(-1)^{\langle u', x' \rangle}$ adds their exponents to give $(-1)^{\langle u, x \rangle}$, and symmetry follows immediately because $u_r x_r = x_r u_r$ at every bit."
                ),
                "why_needed": (
                    r"This bridges the recursive block definition of $H_k$ (used by fast algorithms) with the closed-form parity character formula (used to prove orthogonality)."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Each time we add one more switch to the board, we just paste four copies of the smaller table together and flip the signs in the bottom-right quadrant!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And because checking whether two switches are both on works the same whichever one you name first, the whole enlarged table stays perfectly symmetric.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"By matrix multiplication and symmetry, entry $(u, v)$ of $H_k^2$ equals $\sum_x (H_k)_{u,x} (H_k)_{v,x} = \sum_x (-1)^{\langle u, x \rangle + \langle v, x \rangle}$. "
                    r"Since exponents of $-1$ only depend on parity modulo $2$, $\langle u, x \rangle + \langle v, x \rangle \equiv \langle u \oplus v, x \rangle \pmod{2}$, collapsing the product of two characters into the single character $\chi_{u \oplus v}(x)$."
                ),
                "why_needed": (
                    r"Combining the two rows into a single difference mask $u \oplus v$ isolates exactly which bit positions distinguish $u$ from $v$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Instead of juggling two separate sign patterns at once, we blend them into one difference pattern that simply highlights wherever the two rows disagree!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "That shrinks the whole check down to asking whether that single difference pattern stays balanced.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"When $u = v$, the difference mask $u \oplus v$ is all zeros, so every summand is $(-1)^0 = 1$ and the $2^k$ terms sum to $2^k$. "
                    r"When $u \neq v$, at least one bit position $r$ has $(u \oplus v)_r = 1$; toggling bit $r$ partitions $\mathbb{Z}_2^k$ into disjoint pairs $\{x, x \oplus e_r\}$ whose signs are exact negatives of each other, forcing the entire sum to $0$ and proving $H_k^2 = 2^k I_{2^k}$."
                ),
                "why_needed": (
                    r"This completes the orthogonality proof and establishes the exact scaling factor $2^k$ needed to invert the transform."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "If the two rows are identical, all signs turn positive and stack up tall. If they differ anywhere, pick one differing switch and pair every setting with its flipped buddy to wipe the sum to zero!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "No tedious casework needed — one clever pairing trick settles every off-diagonal entry in one stroke.",
                    },
                ],
            },
        ],
    },
    "FM08-T2": {
        "deep_explanation": (
            r"Direct bitwise XOR convolution pairs every index $i$ with every index $j$ and adds $a_i b_j$ into bucket $i \oplus j$, taking $O(N^2)$ work. "
            r"Theorem 2 shows that the Walsh–Hadamard transform diagonalizes this operation: in the Boolean spectral domain, the complicated XOR mixing becomes plain element-by-element multiplication $(H_k a) \odot (H_k b)$. "
            r"The deeper reason is that every Boolean character $\chi_u$ turns bitwise XOR into ordinary sign multiplication, $\chi_u(i \oplus j) = \chi_u(i)\chi_u(j)$, letting a double sum factor cleanly into two separate single sums. "
            r"Applying the involution identity from Theorem 1 then brings the pointwise product straight back to the exact XOR convolution $c = 2^{-k} H_k((H_k a) \odot (H_k b))$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "skeptical",
                "text": "Mixing two huge lists by combining every pair of light-switch patterns sounds painfully slow. How does transforming both lists turn all that cross-talk into simple side-by-side multiplication?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Imagine tuning two radios to the exact same station! In normal time, every note from band one bumps into every note from band two. Once you switch to the frequency dial, each channel only ever talks to its own matching channel!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "And the secret bridge is how our switch patterns behave: flipping two sets of switches together multiplies their plus-or-minus signatures separately, so the tangled double list snaps cleanly into two independent totals.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Then you just multiply those matching channel totals side by side, flip back with the very same transform, divide by the list size, and the exact combined result drops right into place.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does combining two switch patterns split cleanly into multiplying two signs?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Every channel just checks whether an odd or even number of chosen switches got flipped. If pattern one flips an odd count and pattern two flips an odd count, together they flip an even count — which behaves identically to multiplying minus one by minus one!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Oh! Odd-and-even counting follows the exact same flip rules as multiplying pluses and minuses!",
                    },
                ],
            },
            {
                "question": "How much work does this trick actually save?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "dramatic",
                        "text": "Instead of comparing every item in the first list against every item in the second list — over a billion pairings for a medium-sized list — you transform once, multiply straight down the line, and transform back in milliseconds!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "You trade a giant all-pairs grid for two quick passes and a single straight-line multiplication pass.",
                    },
                ],
            },
            {
                "question": "Does this work with negative numbers too, without losing exactness?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Completely! Nothing in the recipe uses messy fractions or sines and cosines — it only ever adds, subtracts, and multiplies whole numbers, so negative values pass through with total precision.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "No rounding smudges, no decimal drift — just crisp whole numbers from start to finish.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof turns the XOR convolution theorem into a three-line algebraic factorization. "
            r"First, it verifies that each parity character $\chi_u$ is a group homomorphism from $(\mathbb{Z}_2^k, \oplus)$ to $(\{\pm 1\}, \times)$; second, it applies $H_k$ to $c$ and factors the resulting double sum into $(H_k a)_u (H_k b)_u$; finally, it multiplies both sides by $2^{-k} H_k$ using the involution law $H_k^2 = 2^k I_{2^k}$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"For any bit position $r$, $(i \oplus j)_r \equiv i_r + j_r \pmod{2}$, so multiplying by $u_r$ and summing over $r$ gives $\langle u, i \oplus j \rangle \equiv \langle u, i \rangle + \langle u, j \rangle \pmod{2}$. "
                    r"Raising $-1$ to both sides yields $\chi_u(i \oplus j) = (-1)^{\langle u, i \rangle} (-1)^{\langle u, j \rangle} = \chi_u(i)\chi_u(j)$."
                ),
                "why_needed": (
                    r"This homomorphism law is the sole algebraic engine that decouples the index $i$ from the index $j$ inside the convolution sum."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So toggling switches from the first item and then the second gives the same sign as checking each item on its own and multiplying the two signs?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Spot on! Parity only cares about odd or even totals, so you can separate the two toggle patterns cleanly.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Writing out the $u$-th transformed coordinate $(H_k c)_u = \sum_m \chi_u(m) c_m$ and substituting $c_m = \sum_{i \oplus j = m} a_i b_j$ gathers every ordered pair $(i, j) \in \mathbb{Z}_2^k \times \mathbb{Z}_2^k$ exactly once. "
                    r"Because $m = i \oplus j$ on each term, the nested sum simplifies to $\sum_{i, j} a_i b_j \chi_u(i \oplus j)$."
                ),
                "why_needed": (
                    r"Dropping the constraint $i \oplus j = m$ by summing over all $m$ turns a constrained diagonal sum into an unconstrained sum over all pairs $(i, j)$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Once we sum over every possible destination bucket, every pair of inputs shows up exactly once — no buckets left out and nothing double-counted.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Removing that bucket constraint frees us up to split the two loops completely apart.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Replacing $\chi_u(i \oplus j)$ with $\chi_u(i)\chi_u(j)$ separates all $i$-dependent factors from all $j$-dependent factors: "
                    r"$\sum_{i,j} (a_i \chi_u(i))(b_j \chi_u(j)) = (\sum_i a_i \chi_u(i))(\sum_j b_j \chi_u(j)) = (H_k a)_u (H_k b)_u$."
                ),
                "why_needed": (
                    r"Factoring the double sum proves that every spectral coordinate of the convolution depends solely on the matching spectral coordinates of $a$ and $b$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Boom — the giant tangled grid just broke neatly into two independent totals multiplied together!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Each channel of the answer literally equals channel-one times channel-two. No cross-channel chatter anywhere!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"We now have the vector equation $H_k c = (H_k a) \odot (H_k b)$. "
                    r"Multiplying both sides on the left by $2^{-k} H_k$ turns the left side into $2^{-k} H_k^2 c = c$ by Theorem 1, giving the explicit inversion formula $c = 2^{-k} H_k((H_k a) \odot (H_k b))$."
                ),
                "why_needed": (
                    r"The spectral equality alone only computes $H_k c$; invoking Theorem 1 recovers the actual convolution vector $c$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Now Theorem 1 cashes in its paycheck: running the exact same transform on those multiplied channels and scaling down hands back the exact answer.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Forward, multiply, forward again, divide — clean as clockwork!",
                    },
                ],
            },
        ],
    },
    "FM08-T3": {
        "deep_explanation": (
            r"Multiplying by the dense $N \times N$ matrix $H_k$ directly would still take $O(N^2)$ time, so Theorem 3 decomposes $H_k = H_1^{\otimes k}$ into $k$ ultra-sparse butterfly stages, or $\lceil k/2 \rceil$ cache-friendly radix-4 stages using $H_2 = H_1 \otimes H_1$, cutting work to $N \log_2 N$ additions and subtractions. "
            r"Crucially, if you wait until the very end of the inverse transform to divide by $N = 2^k$, intermediate sums can climb to $N^3 V^2 \approx 3.52 \times 10^{19}$ and silently overflow signed 64-bit integers. "
            r"Theorem 3 proves a striking stage invariant: after inverting the lowest $t$ bit dimensions, every array entry is still an exact integer transform of $c$, so dividing by $2$ at each radix-2 pass or by $4$ at each radix-4 pass leaves zero remainder! "
            r"Dividing immediately at every pass caps every intermediate value below $4 N^2 V^2 \approx 4.29 \times 10^{15}$, keeping 64-bit integer arithmetic completely exact and overflow-free."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — if we divide by four in the middle of the steps instead of waiting until the very end, shouldn't we get messy leftover fractions and lose accuracy?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "amused",
                "text": "You would totally expect crumbs left behind, right? Yet every single number coming out of a four-way merge is guaranteed to be an exact multiple of four — zero remainder, every single time!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "urgent",
                "text": "And doing that early trim saves the whole calculation from disaster! If you let the numbers keep doubling until the final curtain, they grow past the ceiling of a standard wide integer register and wrap into gibberish.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "By bundling two switch stages into one four-way pass and trimming by four as we go, we cut memory traffic in half, keep every number safely under the ceiling, and never drop a single remainder.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why is doing four-way passes faster than two-way passes?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Every time the processor fetches numbers from memory, it pays a travel delay. Combining two rounds of pairing into one four-way shuffle does the exact same total additions while making half as many trips back and forth to memory!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "playful",
                        "text": "Like carrying four grocery bags in one trip from the car instead of making twice as many walks up the driveway.",
                    },
                ],
            },
            {
                "question": "How can we be sure dividing by four at each round leaves zero remainder?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Because the data we are undoing started as a genuine whole-number answer that was transformed across every switch. Undoing two switches at a time literally leaves the exact whole-number transform of the remaining switches — so the factor of four cancels cleanly before the next round even begins.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "awe",
                        "text": "It is like unpeeling an onion layer by layer — every layer beneath is already a crisp whole number waiting for you.",
                    },
                ],
            },
            {
                "question": "What happens if someone forgets to divide early and waits until the end?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "dramatic",
                        "text": "At full size, the unshrunk totals surge almost four times past the largest number a standard signed integer slot can hold! The number flips negative silently and poisons the entire output.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "skeptical",
                        "text": "Oof — trimming along the way keeps the numbers thousands of times smaller than the danger line!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof first applies the Kronecker mixed-product rule to factor $H_k$ into $k$ sparse butterfly passes and pairs consecutive passes into $\lceil k/2 \rceil$ radix-4 butterflies. "
            r"It then tracks the exact algebraic state $v^{(t)}$ after inverting the lowest $t$ bit dimensions to prove both exact integer divisibility at every pass and a tight $4 N^2 V^2$ upper bound that stays safely inside signed 64-bit arithmetic."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Using the Kronecker mixed-product rule $(A \otimes B)(C \otimes D) = (AC) \otimes (BD)$ repeatedly splits $H_k = H_1^{\otimes k}$ into a product of $k$ sparse matrices $I_{2^{k-1-s}} \otimes H_1 \otimes I_{2^s}$. "
                    r"Stage $s$ only pairs indices differing in bit $s$, replacing $(x, y)$ with $(x+y, x-y)$ in place."
                ),
                "why_needed": (
                    r"This factorization replaces $N^2$ dense multiply-adds with $k = \log_2 N$ lightweight passes of $N$ additions and subtractions each."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Instead of mixing every slot with every other slot all at once, we just handle one light switch at a time?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! Each round pairs neighbors across just one switch, so the workload drops from huge grids down to a handful of quick sweeps.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Grouping stages $2q$ and $2q+1$ combines two $H_1$ factors into $H_2 = H_1 \otimes H_1$. "
                    r"On each 4-tuple $(a_0, a_1, a_2, a_3)$, computing $p_0 = a_0 + a_1$, $m_0 = a_0 - a_1$, $p_1 = a_2 + a_3$, $m_1 = a_2 - a_3$ and then $(p_0 + p_1, m_0 + m_1, p_0 - p_1, m_0 - m_1)$ uses $8$ add/subs per $4$ elements — the exact same $N \log_2 N$ total arithmetic in half as many memory passes."
                ),
                "why_needed": (
                    r"Halving the number of full-array sweeps cuts memory bandwidth usage roughly in half while preserving exact arithmetic parity with radix-2."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Doing four numbers together in registers means we write back to memory half as often, with the exact same addition count!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And if the number of switches is odd, we simply finish with one leftover two-way sweep.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Start from $d = H_k c = (H_{k-t} \otimes H_t) c$ where $c \in \mathbb{Z}^N$ is the true integer XOR convolution. "
                    r"Applying $I_{2^{k-t}} \otimes (2^{-t} H_t)$ cancels $H_t^2 = 2^t I_{2^t}$ on the lowest $t$ dimensions, leaving $v^{(t)} = (H_{k-t} \otimes I_{2^t}) c$. "
                    r"Because both $H_{k-t}$ and $c$ have strictly integer entries, $v^{(t)} \in \mathbb{Z}^N$ at every stage, proving every pre-division radix-2 sum is divisible by $2$ and every pre-division radix-4 sum is divisible by $4$."
                ),
                "why_needed": (
                    r"This invariant guarantees that integer bit-shifts ($\gg 1$ or $\gg 2$) performed inside the inverse butterfly loop never truncate any nonzero fractional part."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Here is the jewel of the proof: after peeling off each group of switches, what remains is still a pure whole-number transform of the true answer.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "So dividing by four right then and there never drops a single stray fraction!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Since every entry of $a$ and $b$ satisfies $|a_i|, |b_i| \leq V$, the forward transform obeys $|(H_k a)_u| \leq NV$, so the pointwise product satisfies $|d_u| \leq N^2 V^2 \leq 1.074 \times 10^{15}$. "
                    r"At stage $t$, $|v_u^{(t)}| \leq 2^{k-t} \|c\|_\infty \leq N \cdot (N V^2) = N^2 V^2$, so adding four entries inside a radix-4 butterfly before shifting right by $2$ never exceeds $4 N^2 V^2 \approx 4.29 \times 10^{15} \ll 2^{63} - 1 \approx 9.22 \times 10^{18}$, completely avoiding the $N^3 V^2 \approx 3.52 \times 10^{19}$ unscaled overflow."
                ),
                "why_needed": (
                    r"This quantitative bound certifies that fast native 64-bit signed integers are 100% safe at maximum problem scale without needing slower 128-bit arithmetic."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Because we divide right inside every pass, the peak temporary sum never gets anywhere near the danger ceiling — we keep more than a two-thousand-fold safety cushion!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Fast, exact, and zero overflow surprises even on the absolute worst-case input.",
                    },
                ],
            },
        ],
    },
    "FM14-T1": {
        "deep_explanation": (
            r"Traditional string matching struggles with wildcards because `?` breaks simple equality tests and disrupts linear-time automaton skips like KMP. "
            r"Theorem 1 replaces symbolic character comparisons with an algebraic penalty score: map `?` to $0$ and letters `a`–`z` to $1$–$26$, then sum $p_j t_{i+j} (t_{i+j} - p_j)^2$ (or $p_j (t_{i+j} - p_j)^2$ when only the pattern has wildcards) across every position $j$ of the alignment. "
            r"Because every factor is non-negative, positive and negative discrepancies can never cancel each other out across different positions. "
            r"Consequently, the total score equals zero if and only if every single slot is either a wildcard or an exact letter match — turning pattern matching into a purely numerical zero-test."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "How on earth do you turn a crossword clue with blank spaces into an arithmetic problem without two different wrong letters accidentally cancelling each other out?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Give each letter of the alphabet its own badge number from one to twenty-six, and hand every blank wildcard a zero! Whenever two letters clash, square the gap between their badge numbers so every penalty is strictly positive!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And then multiply by the wildcard badge! If a slot is a blank wildcard, multiplying by zero erases any penalty automatically. If it is a real letter and the text disagrees, that slot drops a positive penalty into the jar!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "Because nothing can ever put a negative penalty in the jar, the only way the total comes out completely empty at zero is if every single letter lines up or sits on a blank.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do we square the gap between the two letter numbers?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Without squaring, being one letter too high in the first slot and one letter too low in the second slot would add up to zero and fool you into thinking you found a match! Squaring turns every mismatch positive so mistakes can only pile up.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Haha, no sneaking two wrong letters past the bouncer by having them cancel each other out!",
                    },
                ],
            },
            {
                "question": "Why can we drop the text-letter multiplier when only the clue has blanks?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Because every letter in the main text has a badge from one to twenty-six — never zero! So that extra multiplier could never excuse a mismatch anyway, and dropping it keeps the penalty numbers much smaller later on.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Less extra weight, same exact zero test, and as we will see next, it cuts a whole transform pass out of the solver!",
                    },
                ],
            },
            {
                "question": "What if a wildcard appears in the text too?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Then you simply keep both badge multipliers in the score! Whenever either side has a blank tile, its zero badge wipes out that slot's penalty cleanly.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "That one tiny zero badge handles blanks on one side or both sides without a single special-case branch.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof relies on the elementary fact that a sum of non-negative real numbers equals zero if and only if every summand equals zero. "
            r"Factoring each summand shows it vanishes precisely when one of the aligned characters is a wildcard ($0$) or the two character codes are equal, and when $T$ has no wildcards the strictly positive factor $t_{i+j}$ can be removed without changing the zero set."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"By definition of the encoding $\phi$, $p_j \geq 0$ and $t_{i+j} \geq 0$ for every position $j$, and any real square $(t_{i+j} - p_j)^2$ is at least $0$. "
                    r"Multiplying three non-negative numbers gives $p_j t_{i+j} (t_{i+j} - p_j)^2 \geq 0$ at every position $j$."
                ),
                "why_needed": (
                    r"Establishing non-negativity of every term rules out any possibility of false cancellation between mismatches at different positions."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So every single letter slot adds either zero or something strictly above zero to the scoreboard?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yep! No slot can ever award a negative credit to hide a mistake somewhere else.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $S_{\mathrm{sym}}(i)$ is a finite sum of non-negative integers, it equals $0$ if and only if every individual term $p_j t_{i+j} (t_{i+j} - p_j)^2$ equals $0$ for $0 \leq j < m$."
                ),
                "why_needed": (
                    r"This converts a single global test on the sum $S_{\mathrm{sym}}(i)$ into $m$ simultaneous local conditions, one per pattern index."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "That means checking one single total at the end is completely equivalent to inspecting every letter slot one by one!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And computing a single sum across all alignments is something fast convolution excels at.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"A product of integers equals $0$ if and only if at least one factor is $0$: either $p_j = 0$ (meaning $P_j = ?$), or $t_{i+j} = 0$ (meaning $T_{i+j} = ?$), or $(t_{i+j} - p_j)^2 = 0$ (meaning $t_{i+j} = p_j$, hence $T_{i+j} = P_j$ since $\phi$ is injective on $\Sigma$)."
                ),
                "why_needed": (
                    r"This confirms the algebraic zero condition matches the exact combinatorial definition of two-sided wildcard matching."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "There are literally only three ways a slot scores zero: blank in the clue, blank in the text, or an exact letter twin!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Anything else leaves a leftover positive smudge on the scoreboard.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"In FM14, the text $T \in \Sigma^n$ contains no wildcards, so $t_{i+j} \in \{1, \ldots, 26\}$ is never $0$. "
                    r"Removing the strictly positive factor $t_{i+j}$ leaves $p_j (t_{i+j} - p_j)^2 \geq 0$, which vanishes for all $j$ if and only if $p_j = 0$ or $t_{i+j} = p_j$, proving $S(i) = 0$ characterizes exact matches."
                ),
                "why_needed": (
                    r"Eliminating the redundant $t_{i+j}$ factor shrinks the polynomial degree by one, which later reduces both the number of NTT convolutions and the maximum score size."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Since the text never has blank tiles, carrying around its extra badge weight does nothing for correctness and only bloats the score.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Trimming it right here sets up a massive speedup in the very next theorem!",
                    },
                ],
            },
        ],
    },
    "FM14-T2": {
        "deep_explanation": (
            r"Computing the mismatch score $S(i) = \sum_{j=0}^{m-1} p_j (t_{i+j} - p_j)^2$ separately at each shift $i$ would take $O(nm)$ time, which is far too slow at $n = 32{,}768$. "
            r"Theorem 2 expands the square and reverses the pattern vector so that all $n - m + 1$ alignment scores collapse into just two linear convolutions plus one shift-independent constant $K = \sum_j p_j^3$, cutting total time to $O(n \log n)$. "
            r"Even better, because the one-sided score dropped the $t_{i+j}$ factor, every term is bounded by $26 \cdot 25^2 = 16{,}250$, keeping the full sum $S(i) \leq 532{,}480{,}000$ strictly below the classic NTT prime $p = 998{,}244{,}353$. "
            r"That single-prime bound guarantees no true mismatch can ever wrap around modulo $p$ and masquerade as a zero match, avoiding slower floating-point FFTs or multi-prime CRT."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Okay, the penalty score is clever, but sliding the clue across every spot in a giant book still checks one position at a time. How do we score every spot all at once?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "If you multiply out the squared gap into three simple pieces and flip the clue backwards, the whole sliding check turns into just two fast wave blends plus one fixed number you compute up front!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "triumphant",
                "text": "And here is the real kicker: because we trimmed that extra text multiplier earlier, even the worst possible wall of clashes stays comfortably under a billion — safely inside a single clock-arithmetic prime!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "That matters hugely. If a genuine mismatch ever wrapped all the way around the prime clock and landed back on zero, it would trigger a phantom match — and our worst-case ceiling proves that can never happen.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do we have to flip the clue backwards before blending?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Standard wave blending slides one strip backwards across the other, matching indices that add up to a constant. Reversing the clue beforehand flips the direction back so the clue slides forward smoothly over the text!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "A classic double-negative flip — reverse it once so the sliding blender lines everything right-side up.",
                    },
                ],
            },
            {
                "question": "Why does the one-sided score only need two blends instead of three?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "When you expand the three pieces, the third piece only uses the clue letters and never touches the text at all! That means it is the exact same single number at every alignment, so you add it up once in a flash.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Cutting out a third of the transform work while simultaneously shrinking the maximum penalty by more than four times is a rare double win.",
                    },
                ],
            },
            {
                "question": "Which two letters create the single biggest possible mismatch penalty?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Putting the very last letter of the alphabet in the clue against the very first letter in the text! That maximizes both the clue weight at twenty-six and the squared distance of twenty-five.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "And even if every single slot in a huge clue had that exact worst-case clash, the total still sits safely below the prime wraparound ceiling!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof expands the squared mismatch polynomial into individual cross-correlations, turns each cross-correlation into a standard linear convolution via index reversal, and then solves a tiny discrete maximization problem over $\{0,\ldots,26\} \times \{1,\ldots,26\}$. "
            r"Multiplying the per-character maximum by the maximum pattern length $m \leq 32{,}768$ proves $S(i) < 998{,}244{,}353$, certifying exact single-prime NTT evaluation."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Expanding $(t_{i+j} - p_j)^2 = t_{i+j}^2 - 2 t_{i+j} p_j + p_j^2$ splits $S_{\mathrm{sym}}(i)$ into three cross-correlations of $(t^3, p)$, $(t^2, p^2)$, and $(t, p^3)$. "
                    r"For the one-sided score $S(i)$, the $p_j^3$ term does not depend on $i$ at all, yielding $S(i) = K - 2\sum_j t_{i+j} p_j^2 + \sum_j t_{i+j}^2 p_j$ where $K = \sum_{j=0}^{m-1} p_j^3$."
                ),
                "why_needed": (
                    r"Separating powers of $t$ from powers of $p$ turns a nonlinear mismatch test into a linear combination of polynomial products."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Multiplying out the square untangles the text badges from the clue badges into three neat buckets!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "And the third bucket does not even mention the text, so we just total it once and reuse it everywhere.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Defining the reversed pattern arrays $u_r^{(a)} = p_{m-1-r}^a$ and substituting $j = m - 1 - r$ rewrites $\sum_{j=0}^{m-1} t_{i+j}^b p_j^a$ as $\sum_{r=0}^{m-1} t_{(i+m-1)-r}^b u_r^{(a)} = (t^b * u^{(a)})_{i+m-1}$. "
                    r"Padding to the next power of two $L = 2^{\lceil \log_2(n+m-1) \rceil} = \Theta(n)$ evaluates each linear convolution via NTT in $O(n \log n)$ time."
                ),
                "why_needed": (
                    r"Standard FFT/NTT computes sums over $k + r = \text{const}$ rather than $k - j = \text{const}$; reversing $p$ bridges cross-correlation to fast convolution."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Flipping the clue array end-to-end turns every sliding alignment score into a single entry of a standard polynomial product!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Two fast transforms later, you have scored all tens of thousands of alignments simultaneously.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"To bound the per-position term $f(p, t) = p(t - p)^2$ over $p \in \{0,\ldots,26\}$ and $t \in \{1,\ldots,26\}$, fix $p$ and note that $(t - p)^2$ is convex in $t$, so its maximum occurs at an endpoint $t = 1$ or $t = 26$. "
                    r"Checking both endpoints gives $\max_{p \leq 26} p(p-1)^2 = 26 \cdot 25^2 = 16{,}250$ (at $p = 26, t = 1$), which dominates $\max_p p(26 - p)^2 = 9 \cdot 17^2 = 2{,}601$."
                ),
                "why_needed": (
                    r"A sharp per-position upper bound is essential to verify whether the modular score can ever overflow the chosen NTT prime."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "To push a single letter clash as high as possible, you want the heaviest clue letter colliding with the farthest text letter on the opposite end of the alphabet.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Zed against A wins by a landslide — sixteen thousand two hundred fifty points in one slot!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Multiplying the per-position maximum $16{,}250$ by the maximum pattern length $m \leq 32{,}768$ gives $0 \leq S(i) \leq 532{,}480{,}000 < p = 998{,}244{,}353$. "
                    r"Therefore $S(i) \equiv 0 \pmod{p}$ holds if and only if $S(i) = 0$ over $\mathbb{Z}$, certifying that single-prime modular arithmetic introduces zero false positives."
                ),
                "why_needed": (
                    r"Without proving $S(i) < p$, a true mismatch of exact size $p$ could reduce to $0 \pmod{p}$ and falsely report a match."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Even if the entire clue were nothing but worst-case clashes from start to finish, the grand total still stays nearly half a billion below our prime ceiling!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "So seeing zero on the clock face is an ironclad guarantee of a genuine match!",
                    },
                ],
            },
        ],
    },
    "FM14-T3": {
        "deep_explanation": (
            r"While two-NTT polynomial convolution handles worst-case dense patterns in $O(n \log n)$ time, practical alphabets often allow an even faster bit-parallel machine-word approach. "
            r"Theorem 3 shows that for each distinct non-wildcard character $c$ in the pattern, the surviving candidate alignments can be updated by two algebraically identical bitset operations: intersecting shifted text-presence masks for every occurrence of $c$ in $P$, or clearing shifted reversed-pattern masks for every position where $T$ differs from $c$. "
            r"When a letter is rare in the pattern, the first mode performs very few bit-ANDs; when a letter dominates almost the entire text (like a string of nearly all `a`s), the second complement mode performs very few bit-clears instead. "
            r"Dynamically picking the sparser direction per letter — and processing the rarest text characters first — preserves exact equivalence to $S(i) = 0$ while running at raw memory-bandwidth speed."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — if you are hunting for matches using punched-card stencils, what happens when the text is almost entirely one repeated letter like a huge wall of A's?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "If you stamp a stencil for every single A in your clue, you would be stamping all afternoon! Instead, flip the game around: look for the handful of spots in the text that are NOT an A, and cross out the clues that would land on them!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Both ways cross off the exact same impossible positions! You just count which list is shorter for each letter — the clue spots or the text mismatches — and always pick the shorter stack of stamps!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "And if you check the rarest letters in the text first, almost every wrong spot gets eliminated on the very first pass, leaving barely any work for the rest.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why are stamping matches and crossing out mismatches guaranteed to leave the exact same survivors?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "A starting spot fails for a letter if and only if some clue position demanding that letter lands on a text spot holding a different letter. Whether you keep spots where all clue copies land on matches or erase spots hit by any text non-match, you are describing the exact same clash!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Same rule, just viewed from whichever side has fewer items to check!",
                    },
                ],
            },
            {
                "question": "Why is bit-parallel stencil work so fast on a real computer?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Because a single processor instruction combines sixty-four yes-or-no checkboxes in one tick! Instead of testing one alignment at a time, you filter sixty-four candidate starting spots in a single heartbeat.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "It is like checking an entire row of lockers with one giant master key instead of trying every padlock individually.",
                    },
                ],
            },
            {
                "question": "Why should we process rare text letters before common ones?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Imagine searching a crowd for someone wearing a purple top hat and black shoes. Check for the purple top hat first and you shrink ten thousand people down to three in one glance!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "And if nobody is wearing the purple top hat, you can pack up and go home early without checking a single shoe!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof translates the failure condition $T_{i+j} \neq c$ at any pattern position $j \in M_P(c)$ into two dual index shifts: fixing $j$ shifts the valid text mask $M_T(c)$ left by $j$, whereas fixing a bad text index $k \notin M_T(c)$ shifts the reversed pattern mask $\widetilde{M}_P(c)$ to erase all alignments $i = k - j$. "
            r"Since both updates remove the exact same set of failing alignments for each letter $c \in \Sigma_P$, choosing whichever side has fewer shifts yields the exact wildcard match set."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"For any letter $c$ present in the pattern, an alignment $i \in \{0, \ldots, n-m\}$ violates letter $c$ if and only if there is some pattern offset $j \in M_P(c)$ where $T_{i+j} \neq c$. "
                    r"Since $T_{i+j} = c$ is equivalent to $i + j \in M_T(c)$, or $i \in M_T(c) - j$, failing at $(c, j)$ means $i \notin M_T(c) - j$."
                ),
                "why_needed": (
                    r"Expressing character matching as shifted set membership bridges string indices to bitwise shift-and-mask operations."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So if the clue expects a letter five steps in, we just slide that letter's map back five steps to see which starting spots line up?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right on the nose! Sliding the map backward lines every match directly over its legal starting point.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Intersecting $B$ with $M_T(c) - j$ over every $j \in M_P(c)$ keeps precisely those indices $i \in B$ satisfying $T_{i+j} = c$ for all $j \in M_P(c)$. "
                    r"Repeating across every distinct letter $c \in \Sigma_P$ enforces every non-wildcard position in $P$, proving update (a)."
                ),
                "why_needed": (
                    r"This establishes the correctness of the standard shift-AND mode whenever $|M_P(c)|$ is small."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Every slide-and-intersect trims down our candidate list until only spots matching every copy of that letter survive!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Clean and direct — especially when the letter only shows up a few times in the clue.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Alternatively, let $k = i + j$ denote a text index where $T_k \neq c$ (so $k \notin M_T(c)$). "
                    r"Then $i = k - j = (m - 1 - j) + k - (m - 1) \in \widetilde{M}_P(c) + k - (m - 1)$. "
                    r"Removing the union of these shifted reversed-pattern sets over all $k \notin M_T(c)$ deletes every alignment that places a required $c$ onto a non-$c$ text position, matching update (a) identically."
                ),
                "why_needed": (
                    r"This proves the complement mode (b) is mathematically identical to mode (a), rescuing worst-case dense inputs where a single letter fills both $T$ and $P$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Flipping the stencil around lets each mismatch in the text wipe out every starting spot that would collide with it!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "So if a huge text of A's only has two B's in it, just two quick wipe passes do the work of ten thousand stamps!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because modes (a) and (b) leave the exact same surviving bitset $B$, the algorithm can independently choose mode (b) whenever $n - |M_T(c)| < |M_P(c)|$ and mode (a) otherwise, doing $\min(|M_P(c)|, n - |M_T(c)|)$ shifts per letter. "
                    r"Ordering $\Sigma_P$ by ascending text frequency $|M_T(c)|$ collapses $B$ rapidly and allows early exit if $B$ becomes empty."
                ),
                "why_needed": (
                    r"Combining the dual-mode threshold with rare-character ordering explains why the filter achieves massive practical speedups with zero loss of exactness."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "You always pay the smaller of the two shift counts, and starting with rare letters empties out false candidates almost immediately.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Best of both worlds — rock-solid exactness at blazing machine-word speed!",
                    },
                ],
            },
        ],
    },
    "XM18-T1": {
        "deep_explanation": (
            r"When you want a circular convolution of length $N$ — where products past index $N - 1$ wrap seamlessly back around to index $0$ — the naive NTT recipe pads both arrays with zeros to length $2N$ and folds the overflow afterward, wasting half your memory and butterfly work. "
            r"Theorem 1 shows that because $N = 2^k$ divides $p - 1 = 119 \cdot 2^{23}$ for $p = 998{,}244{,}353$, the polynomial $x^N - 1$ factors completely into $N$ distinct linear factors $(x - \omega_N^r)$ over $\mathbb{F}_p$. "
            r"By the Chinese Remainder Theorem, multiplying polynomials modulo $x^N - 1$ is algebraically isomorphic to evaluating them at the $N$ roots of unity, multiplying those $N$ values pointwise, and interpolating back. "
            r"Thus a single length-$N$ NTT performs exact circular convolution natively with zero padding."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Usually when we multiply two long lists with fast transforms, we have to pad them with a huge tail of empty zeros so nothing wraps around. Why can we throw all that padding away here?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Because wrap-around is not a bug this time — it is the exact feature we want! Think of a merry-go-round track: when a horse passes the finish line, it naturally loops right back onto seat one without needing a giant empty runway!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And our special prime clock has exact evenly spaced tick marks around the circle! Sampling both lists at those tick marks turns circular blending straight into side-by-side multiplication at the exact original size!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Skipping the double-size padding cuts both memory and butterfly work right in half — the ring geometry does the wrapping automatically for free.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does this specific prime clock work so smoothly for power-of-two circles?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Because one less than this prime divides cleanly by two twenty-three times in a row! That guarantees we can slice the multiplicative circle into exact halves, quarters, eighths, all the way up to millions of evenly spaced points.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Like a clock face specifically built so you can split it cleanly into any doubling number of slices without ever landing between ticks.",
                    },
                ],
            },
            {
                "question": "What does the Chinese Remainder Theorem actually do here?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "It tells us that knowing a circular polynomial's values at all those distinct tick marks identifies it uniquely, and multiplying two circular polynomials matches multiplying their snapshots at every single tick mark independently.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Instead of one tangled circular loop, you get a row of completely independent mini-channels that never interfere with each other!",
                    },
                ],
            },
            {
                "question": "Wait — does zero-padding-free circular multiplication ever lose information?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Not a drop! If your goal is circular convolution where overflow is supposed to fold back onto the front, wrapping automatically at the circle length gives the exact right sum in every single slot.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "You only ever needed padding when you wanted to prevent wrap-around; here wrap-around is literally the answer!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof exhibits $N$ distinct roots of $x^N - 1$ inside $\mathbb{F}_p^\times$ using the generator $g = 3$, factoring $x^N - 1$ into pairwise coprime linear polynomials. "
            r"Applying the Chinese Remainder Theorem identifies the quotient ring $\mathbb{F}_p[x]/(x^N - 1)$ with the product ring $\mathbb{F}_p^N$ via the evaluation map $\Phi = \mathrm{NTT}_N$, immediately turning cyclic multiplication into pointwise multiplication at length $N$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because $g = 3$ is a primitive root modulo $p = 998{,}244{,}353$ and $p - 1 = 2^{23} \cdot 7 \cdot 17$ is divisible by $N = 2^k$ ($k \leq 15$), the element $\omega_N = g^{(p-1)/N}$ has exact multiplicative order $N$. "
                    r"Hence the powers $1, \omega_N, \omega_N^2, \ldots, \omega_N^{N-1}$ are $N$ pairwise distinct elements of $\mathbb{F}_p$, and each satisfies $(\omega_N^r)^N = 1$."
                ),
                "why_needed": (
                    r"Having $N$ distinct roots inside $\mathbb{F}_p$ guarantees that no two linear factors collide and no field extension is needed."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So stepping around the circle by our chosen generator hits every single stop without repeating early?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! You land on a full set of distinct stops around the ring and return to start right on the final step.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"A monic polynomial of degree $N$ over a field with $N$ distinct roots splits completely into linear factors: $x^N - 1 = \prod_{r=0}^{N-1} (x - \omega_N^r)$. "
                    r"Because the roots $\omega_N^r$ are distinct, any two factors $(x - \omega_N^r)$ and $(x - \omega_N^s)$ ($r \neq s$) are coprime in the principal ideal domain $\mathbb{F}_p[x]$."
                ),
                "why_needed": (
                    r"Pairwise coprimality of the factors is the exact hypothesis required to invoke the Chinese Remainder Theorem."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Because all the stops around the circle are different, the big wrap-around rule breaks completely into separate one-point factors that share no overlap!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That clean split is the green light for the Chinese Remainder Theorem.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"The Chinese Remainder Theorem gives a ring isomorphism $\mathbb{F}_p[x]/(x^N - 1) \cong \prod_{r=0}^{N-1} \mathbb{F}_p[x]/(x - \omega_N^r) \cong \mathbb{F}_p^N$. "
                    r"Reducing a polynomial $f(x)$ modulo $(x - \omega_N^r)$ is simply evaluating $f(\omega_N^r) = \sum_{j=0}^{N-1} f_j \omega_N^{jr}$, which is precisely the $r$-th entry of $\mathrm{NTT}_N(f)$."
                ),
                "why_needed": (
                    r"This proves that the length-$N$ NTT is not merely an invertible linear map, but an exact ring isomorphism preserving both addition and cyclic multiplication."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Taking a remainder modulo each linear piece literally just plugs that tick mark into the polynomial — which is what the transform computes!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Oh, so the transform is just a fast simultaneous lookup table for all those remainders at once!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $\Phi$ is a ring homomorphism, $\Phi(A \cdot B \bmod (x^N - 1)) = \Phi(A) \odot \Phi(B)$, and because $\Phi$ is bijective, applying $\Phi^{-1} = \mathrm{INTT}_N$ recovers $a *_{\mathrm{circ}} b$ directly at length $N$. "
                    r"Avoiding $2N$ zero-padding halves memory footprint and butterfly operations."
                ),
                "why_needed": (
                    r"This delivers the exact zero-padding-free circular convolution algorithm and quantifies its $2\times$ resource savings."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Multiply the snapshots side by side, run the inverse back, and the circular product lands right on target at half the memory!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Zero padding, zero wasted butterflies — pure algebraic efficiency!",
                    },
                ],
            },
        ],
    },
    "XM18-T2": {
        "deep_explanation": (
            r"Classic iterative FFTs and NTTs include an explicit bit-reversal permutation pass that scrambles indices across memory, causing costly cache misses on large arrays. "
            r"Theorem 2 eliminates bit-reversal completely by pairing a Decimation-in-Frequency (DIF) forward transform — which naturally produces outputs in digit-reversed order $P \Phi(a)$ — with a Decimation-in-Time (DIT) inverse transform that expects its input in that exact scrambled order! "
            r"Because pointwise multiplication treats every index identically, scrambling two vectors by the same permutation $P$ and multiplying them gives the exact same result as multiplying first and scrambling afterward. "
            r"When the reversed DIT stages unwind $P^\top$ right on top of $P$, the two permutations annihilate via $P^\top P = I_N$ with zero data swaps."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — if the forward pass leaves all the channels jumbled out of order, doesn't multiplying them while they are scrambled wreck the final answer?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Think of two decks of cards shuffled in the exact same way! As long as you match card three from deck one with card three from deck two, every pair still finds its true partner even though the decks are out of numerical order!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And then instead of straightening the deck out in the middle, we run the reverse machine backwards! It naturally expects the shuffled order and deals every card straight back into clean sorted order on the way out!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "amused",
                "text": "You completely dodge that painful middle-of-the-road re-sorting shuffle that normally stalls modern processor caches.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does pointwise multiplication not care what order the channels are in?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Because channel multiplication never looks left or right at its neighbors! Each slot only multiplies the value from list one at that exact spot by the value from list two at that exact spot, so any shared rearrangement gives the exact same products, just sitting in those rearranged slots.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "As long as both lists wore the exact same shuffle, every partner stays lined up face-to-face.",
                    },
                ],
            },
            {
                "question": "Why is skipping the bit-reversal shuffle such a big speed boost?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "urgent",
                        "text": "Bit-reversal jumps all over memory in wild strides, thrashing the processor's fast nearby cache! Pairing forward top-down passes with inverse bottom-up passes keeps every stage streaming smoothly without a single random-jump swap pass.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "excited",
                        "text": "Less frantic running across the warehouse, more smooth assembly-line flow!",
                    },
                ],
            },
            {
                "question": "Can we still use this trick if we want to inspect the true frequency spectrum in sorted order?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "If a human or another algorithm specifically needs the sorted frequencies in the middle, you would have to unscramble them. Whenever you are doing convolution — transform, multiply, transform back — nobody ever needs the middle sorted, so skipping the shuffle is pure profit!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Why fold your laundry neatly right before tossing it straight into the next machine?",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof combines two elementary matrix identities: pointwise Hadamard multiplication commutes with every permutation matrix $P$, and every permutation matrix is orthogonal ($P^\top P = I_N$). "
            r"Composing the digit-reversed forward DIF transform with the matching reversed-stage inverse DIT transform cancels $P^\top P$ algebraically so Theorem 1 delivers the exact circular convolution with zero index swaps."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"A permutation matrix $P$ rearranges entries by a bijection $\pi$: $(Pu)_r = u_{\pi(r)}$. "
                    r"Hence entry $r$ of $(Pu) \odot (Pv)$ equals $u_{\pi(r)} v_{\pi(r)} = (u \odot v)_{\pi(r)} = (P(u \odot v))_r$, proving $(Pu) \odot (Pv) = P(u \odot v)$."
                ),
                "why_needed": (
                    r"This permutation-equivariance identity justifies performing the pointwise product directly in the digit-reversed domain without unscrambling."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Shuffling two rows the same way and multiplying spot-by-spot gives the exact same numbers as multiplying first and shuffling afterward!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly — pointwise multiplication is totally blind to seating arrangements as long as both teams sit by the same seating chart.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Setting $u = \Phi(a)$ and $v = \Phi(b)$, the unpermuted DIF output satisfies $F_{\mathrm{DIF}}(a) = P\Phi(a)$ and $F_{\mathrm{DIF}}(b) = P\Phi(b)$. "
                    r"Applying Step 1 immediately gives $F_{\mathrm{DIF}}(a) \odot F_{\mathrm{DIF}}(b) = P(\Phi(a) \odot \Phi(b))$."
                ),
                "why_needed": (
                    r"This identifies the exact vector sitting in memory right after the pointwise multiplication loop."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "So right after we multiply the two forward outputs together, we are holding the true spectral product just wearing that single shuffle!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And crucially, it is only wearing one copy of the shuffle, not two.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Applying $F_{\mathrm{DIT}}(w) = \Phi^{-1}(P^\top w)$ to $w = P(\Phi(a) \odot \Phi(b))$ gives $\Phi^{-1}(P^\top P(\Phi(a) \odot \Phi(b)))$. "
                    r"Because every permutation matrix satisfies $P^\top P = I_N$, this collapses to $\Phi^{-1}(\Phi(a) \odot \Phi(b))$, which equals $a *_{\mathrm{circ}} b$ by Theorem 1."
                ),
                "why_needed": (
                    r"Cancelling $P^\top P = I_N$ proves the combined DIF-multiply-DIT pipeline computes the exact same circular convolution as the standard sorted NTT."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "The reverse pass automatically un-shuffles the deck before converting back, so the two shuffles cancel into thin air!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And Theorem 1 finishes the job by turning the clean product straight into our circular answer.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"At the stage level, if the forward DIF transform factors into stages $S_L \cdots S_2 S_1$, running the inverse DIT stages in reverse order $S_1^{-1} S_2^{-1} \cdots S_L^{-1}$ cancels adjacent pairs from the inside out, yielding $F_{\mathrm{DIT}} \circ F_{\mathrm{DIF}} = I_N$ with zero explicit bit-reversal permutations and a single final $N^{-1}$ scaling."
                ),
                "why_needed": (
                    r"Viewing inversion stage-by-stage confirms the implementation requires no auxiliary permutation table or swap loop."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Every single forward stage gets met by its exact mirror-image inverse stage in reverse order, like zipping a coat up and then unzipping it straight back down.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Zero swap tables, zero cache-thrashing shuffles — just pure consecutive butterfly sweeps!",
                    },
                ],
            },
        ],
    },
    "XM18-C1": {
        "deep_explanation": (
            r"To make the bit-reversal-free DIF/DIT strategy fly at maximum speed, XM18 fuses pairs of radix-2 stages into radix-4 butterflies that halve memory sweeps and use the modular quarter-turn constant $\iota \equiv \omega_4 \pmod{p}$ satisfying $\iota^2 \equiv -1 \pmod{p}$. "
            r"Corollary 1 verifies directly that the $4 \times 4$ DIT butterfly matrix $B_{\mathrm{DIT}}$ and the $4 \times 4$ DIF butterfly matrix $B_{\mathrm{DIF}}$ multiply to $4 I_4 \pmod{p}$, while matching inverse and forward twiddle diagonals cancel cleanly to the identity. "
            r"Scaling once at the very end by $N^{-1} \pmod{p}$ removes every accumulated factor of $4$ (and any leftover radix-2 factor of $2$) in one sweep. "
            r"Finally, when an application asks for circular convolution at a non-power-of-two length $N \nmid (p - 1)$, a single zero-padded linear NTT of power-of-two length $M \geq 2N - 1$ followed by linear wrap-around folding $c_k \equiv \tilde{c}_k + \tilde{c}_{k+N} \pmod{p}$ handles arbitrary $N$ in $O(N \log N)$ time."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Hold on — earlier our four-way butterfly only used pluses and minuses, and now we have a special quarter-turn constant sitting inside the four-way mix. Does that still unwind cleanly?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Like clockwork! Think of that quarter-turn constant as rotating ninety degrees clockwise on a compass, and its partner as rotating ninety degrees counterclockwise! Pair them up and every sideways spin cancels out, leaving four clean copies right on the main line!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "And what if someone hands us an awkward circle size like a hundred instead of a neat power of two? No sweat — we multiply them on a slightly bigger straight track and simply fold the spillover tail back onto the front!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "So power-of-two circles fly through with zero padding and half the memory passes, while oddball circle sizes still finish fast with one simple wrap-around fold.",
            },
        ],
        "interactive_qa": [
            {
                "question": "How can a whole number act like a ninety-degree rotation?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "On our big prime clock, there is a special whole number that, when multiplied by itself, wraps all the way around to minus one! Multiplying by it once acts just like a quarter turn, twice gives a half turn, and four times brings you right back to one!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "No imaginary decimals needed at all — just plain whole-number clock arithmetic behaving like a compass!",
                    },
                ],
            },
            {
                "question": "Why wait until the very end to divide by the circle length here?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Because every step stays modulo our prime, numbers can never overflow out of control! Multiplying once at the very end by the modular inverse of the length sweeps away every factor of four from every stage in a single pass.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "That saves divisions inside every inner loop and keeps the butterfly core lean and fast.",
                    },
                ],
            },
            {
                "question": "How does folding the spillover tail work for non-power-of-two circle lengths?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Say your circle has length ten. When you multiply two length-ten strips straight across, you get answers up to slot eighteen. Folding simply adds slot ten onto slot zero, slot eleven onto slot one, and so on — exact circular wrap-around in one quick pass!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Like taping the overhang of a ribbon right back onto the start of the loop!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof checks the $4 \times 4$ matrix product $B_{\mathrm{DIT}} B_{\mathrm{DIF}} \equiv 4 I_4 \pmod{p}$ entry by entry using $\iota \iota^{-1} \equiv 1$ and $\iota^2 \equiv -1$, confirming that forward and inverse twiddle diagonals annihilate stage by stage. "
            r"For general lengths $N \nmid (p - 1)$, reducing the padded linear polynomial product modulo $x^N - 1$ immediately produces the $O(N)$ wrap-around folding rule."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Using the quarter-turn identities $\iota \iota^{-1} \equiv 1$ and $\iota^2 \equiv -1 \pmod{p}$, multiplying row $r$ of $B_{\mathrm{DIT}}$ by column $r$ of $B_{\mathrm{DIF}}$ sums four $+1$ terms for every $r \in \{1, 2, 3, 4\}$. "
                    r"Thus every diagonal entry of $B_{\mathrm{DIT}} B_{\mathrm{DIF}}$ equals $4 \pmod{p}$."
                ),
                "why_needed": (
                    r"Confirming all four diagonal entries equal the uniform scalar $4$ proves the butterfly scales every component identically without distortion."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Every matching row-and-column pair lines up four plus-ones and totals exactly four?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yep! Each clockwise quarter-turn meets a counterclockwise quarter-turn and snaps right back to plus one.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For any two distinct indices $r \neq s$, the dot product of row $r$ of $B_{\mathrm{DIT}}$ with column $s$ of $B_{\mathrm{DIF}}$ pairs opposing signs and quarter-turns (such as $1 - 1 + \iota - \iota = 0$ or $1 + 1 - 1 - 1 = 0$), vanishing identically modulo $p$. "
                    r"Together with Step 1, this establishes $B_{\mathrm{DIT}} B_{\mathrm{DIF}} \equiv 4 I_4 \pmod{p}$."
                ),
                "why_needed": (
                    r"Zero off-diagonal entries prove there is no cross-leakage between the four sub-channels when inverting a radix-4 butterfly."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Every mismatched pair cancels out to a clean zero — zero bleed between the four lanes!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "So the four-by-four inverse core is exact up to that clean factor of four.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Between consecutive stages, the DIF post-multiplication twiddle diagonal $\mathrm{diag}(1, w_2^j, w_1^j, w_3^j)$ meets the matching DIT pre-multiplication twiddle diagonal $\mathrm{diag}(1, w_2^{-j}, w_1^{-j}, w_3^{-j})$, cancelling directly to $I_4$. "
                    r"Across $\lfloor k/2 \rfloor$ radix-4 stages (and an optional radix-2 stage if $k$ is odd), the accumulated scalar is $4^{\lfloor k/2 \rfloor} \cdot 2^{k \bmod 2} = 2^k = N$, removed in one pass by multiplying by $N^{-1} \equiv N^{p-2} \pmod{p}$."
                ),
                "why_needed": (
                    r"This confirms exact stage-by-stage inversion across the whole array and verifies that a single end-of-transform normalization restores exact values."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Each spin factor from the forward pass runs right into its exact un-spin factor on the way back, leaving only the overall size factor to divide out at the finish.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "And Fermat's little clock trick hands us that single inverse multiplier in a heartbeat!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"When $N$ does not divide $p - 1$, zero-pad both length-$N$ inputs to $M = 2^{\lceil \log_2(2N-1) \rceil}$ and compute the linear polynomial product $\tilde{C}(x) = A(x)B(x)$ of degree $\leq 2N - 2$ via length-$M$ NTT. "
                    r"Reducing modulo $x^N - 1$ replaces every $x^{k+N}$ ($0 \leq k \leq N - 2$) by $x^k$, so folding $c_k \equiv \tilde{c}_k + \tilde{c}_{k+N} \pmod{p}$ yields the exact circular convolution in $O(N \log N)$ time."
                ),
                "why_needed": (
                    r"This generalizes the fast NTT engine from power-of-two lengths to arbitrary circular lengths $N$ without losing $O(N \log N)$ speed."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So even when the circle length is something weird like thirteen, we just multiply straight across and wrap the extra tail onto the front!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "One linear sweep at the end and every arbitrary circle size works at full speed!",
                    },
                ],
            },
        ],
    },
    "FH04-T1": {
        "deep_explanation": (
            r"In ordinary arithmetic, a number has a multiplicative reciprocal whenever it is nonzero; for truncated formal power series modulo $x^N$ over $\mathbb{F}_p$, Theorem 1 proves the exact same gatekeeper rule applies solely to the constant term $a_0$. "
            r"If $a_0 \equiv 0 \pmod{p}$, every multiple $A(x)B(x)$ also has constant term $0$ and can never equal $1$; if $a_0 \neq 0 \pmod{p}$, setting $b_0 = a_0^{-1} \bmod p$ unlocks a strictly triangular recurrence that nails down every higher coefficient $b_1, b_2, \ldots, b_{N-1}$ one by one. "
            r"Moreover, standard commutative-ring cancellation proves this degree-$< N$ inverse is completely unique. "
            r"This theorem forms the rock-solid foundation for fast Newton–Raphson inversion: before doubling precision, we know a unique exact inverse exists whenever $a_0 \neq 0$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "When you try to build a reverse recipe that cancels a long sequence of numbers back to a pure one followed by all zeros, how do you know whether a solution even exists?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Believe it or not, the entire gate is guarded by the very first number on the doorstep! If that opening number is zero, you are locked out — nothing you multiply it by can ever spark a one in the first slot!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And the instant that opening number is anything other than zero, the whole chain unlocks like a row of combination dials! Finding the first dial immediately forces the second dial, which forces the third, all the way down the line!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "Even better, there is zero wiggle room — no two different reverse recipes can both work, so whatever clever shortcut we use to find it is guaranteed to land on the one and only true answer.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does only the very first number decide whether a sequence is invertible?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Because the very first slot of the combined result only multiplies the two opening numbers together! Every later slot can be adjusted to cancel out to zero by dividing by that opening number, so as long as it is nonzero, nothing can ever get stuck.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "So even if fifty middle entries are zero, they do not hurt a thing as long as the doorstep number is alive!",
                    },
                ],
            },
            {
                "question": "If we can already solve each slot one by one, why do we need a faster method?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "skeptical",
                        "text": "Solving slot by slot is great for proving the answer exists, because each new slot depends cleanly on all earlier slots. The catch is that slot ten thousand has to sum ten thousand earlier products, making the whole climb painfully slow!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Knowing the answer is unique frees us to hunt for it in giant leaps instead of crawling up one stair at a time.",
                    },
                ],
            },
            {
                "question": "How do we know two completely different sequences could not both act as the inverse?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Suppose two keys both unlock the exact same padlock back to one. Multiply one key by the lock and the other key together — depending on which pair you group first, you immediately see the two keys have to be identical!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "One lock, one master key — no impostors allowed!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof equates coefficients of $A(x)B(x) \equiv 1 \pmod{x^N}$ from degree $0$ upward: degree $0$ forces $a_0 b_0 \equiv 1 \pmod{p}$ (establishing both necessity and sufficiency of $a_0 \neq 0$), while higher degrees yield a triangular recurrence that constructs $b_i$ uniquely by strong induction. "
            r"A one-line associative identity in the quotient ring $\mathbb{F}_p[x]/(x^N)$ independently confirms uniqueness."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Comparing the constant coefficient $[x^0](A(x)B(x)) = a_0 b_0$ with $[x^0](1) = 1$ gives $a_0 b_0 \equiv 1 \pmod{p}$. "
                    r"Over the field $\mathbb{F}_p$, this equation has a solution if and only if $a_0 \not\equiv 0 \pmod{p}$, in which case $b_0 = a_0^{-1} \bmod p$ is uniquely determined."
                ),
                "why_needed": (
                    r"This proves $a_0 \neq 0$ is strictly necessary for invertibility and provides the base case for determining all remaining coefficients."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "The very first slot just says the two starting numbers have to multiply to one!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right! If the starting number is zero, game over; otherwise its clock-arithmetic reciprocal locks in the first slot right away.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For each $i \in \{1, \ldots, N - 1\}$, equating $[x^i](A(x)B(x)) = 0$ gives $\sum_{j=0}^i a_j b_{i-j} \equiv 0 \pmod{p}$. "
                    r"Separating the $j = 0$ term yields $a_0 b_i + \sum_{j=1}^i a_j b_{i-j} \equiv 0 \pmod{p}$, where every $b_{i-j}$ in the sum has strictly smaller index $i - j < i$."
                ),
                "why_needed": (
                    r"Isolating $b_i$ shows the linear system for the inverse coefficients is strictly lower-triangular with $a_0$ down the entire diagonal."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Every later slot only mixes the brand-new entry we want with earlier entries we already solved!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "No circular dependencies anywhere — each equation has just one fresh unknown waiting to be isolated.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $a_0 \neq 0$, multiplying by $-a_0^{-1} \bmod p$ solves explicitly for $b_i \equiv -a_0^{-1} \sum_{j=1}^i a_j b_{i-j} \pmod{p}$. "
                    r"By strong induction on $i = 1, \ldots, N - 1$, every coefficient exists and is uniquely forced by the preceding coefficients."
                ),
                "why_needed": (
                    r"Strong induction proves $a_0 \neq 0$ is not just necessary, but completely sufficient to construct a valid inverse up to any degree $N - 1$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Once the first domino is set, every next coefficient drops right out of the ones already sitting behind it!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And since we never hit division by zero anywhere along the climb, we are guaranteed to reach the top.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"As a clean algebraic cross-check, if $B$ and $B'$ both satisfy $AB \equiv 1$ and $AB' \equiv 1$ modulo $x^N$, associativity and commutativity in $\mathbb{F}_p[x]/(x^N)$ give $B \equiv B(AB') = (BA)B' \equiv B' \pmod{x^N}$. "
                    r"Since both have degree strictly less than $N$, their coefficients must match identically: $B = B'$."
                ),
                "why_needed": (
                    r"Ring-level uniqueness guarantees that any algorithm (such as Newton–Raphson doubling) producing a solution modulo $x^N$ necessarily computes the exact same polynomial."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Even without tracing the staircase slot by slot, simple grouping proves two inverses can never disagree.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "That gives us total confidence when we swap the slow staircase for fast doubling in Theorem 2!",
                    },
                ],
            },
        ],
    },
    "FH04-T2": {
        "deep_explanation": (
            r"Instead of solving for inverse coefficients one by one, Theorem 2 lifts a $k$-term inverse $B_k$ straight to a $2k$-term inverse $B_{2k}$ in a single quadratic Newton step: $B'_{2k} \equiv B_k(2 - A B_k) \pmod{x^{2k}}$. "
            r"Because the error polynomial $(1 - A B_k)$ already starts at $x^k$, squaring it pushes the new error all the way past $x^{2k}$, doubling the number of exact digits every iteration. "
            r"Even sharper, the Sieveking–Kung middle-product rewrite $B_{2k} = B_k - x^k (B_k E_k \bmod x^k)$ avoids ever forming a full length-$4k$ product! "
            r"When $A_{2k} B_k$ is computed using a circular NTT of length only $2k$, the spillover terms of degree $2k$ through $3k - 2$ wrap exclusively into the lower half $[0, k - 2]$, leaving the upper half $[k, 2k - 1]$ — which holds the entire residual $E_k$ — completely untouched and alias-free."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Doubling our accuracy from two slots to four, eight, sixteen, all the way up feels like magic! How does one single correction leap fix twice as many terms at once?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Picture zooming in on a crisp satellite map where every single click doubles your resolution! Because your current guess already nails the first half of the sequence, the leftover error starts halfway down — and squaring that tiny error pushes the new mistake twice as far out!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "playful",
                "text": "And here is the real chef's kiss: we do not even need a giant double-sized arena to measure that leftover mistake! On a snug circular track, the spillover garbage wraps back ONLY onto the first half — which we already knew was right — leaving the fresh second half completely spotless!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "So we just read the clean mistake right off the spotless upper half, multiply it by our current guess to build the exact patch, and snap it onto the tail to double our precision.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does squaring the leftover mistake double the number of correct slots?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Suppose your current error has ten leading zeros before the first tiny flaw appears. When you multiply a sequence with ten leading zeros by itself, the product starts with twenty leading zeros! Every single step literally doubles your clean runway.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Wait — so starting from just one right slot, only fourteen doubling leaps already cover more than sixteen thousand slots!",
                    },
                ],
            },
            {
                "question": "Why does the wrap-around garbage on the smaller circular track not ruin our measurement?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "Think of a conveyor belt with twenty seats where the spillover spills past seat twenty and lands back onto seats zero through eight! Since we ONLY care about reading the fresh error sitting in seats ten through nineteen, the messy wrap-around never even reaches the seats we read!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "amused",
                        "text": "We let the garbage dump straight into the recycling bin of seats we were going to throw away anyway — saving half the transform size for free!",
                    },
                ],
            },
            {
                "question": "Why do we keep the first half of our previous guess untouched instead of recomputing it?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Remember Theorem 1 proved the inverse is completely unique! The first half was already nailed down to perfection, so our new correction strictly bolts fresh terms onto the back half without disturbing a single earlier entry.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "You never waste a breath repainting the wall that is already dry — you just extend the stripe twice as far!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof unfolds in three sharp steps: first, squaring the $x$-adic error $1 - A B_k \in x^k \mathbb{F}_p[[x]]$ proves quadratic convergence of Newton's update $B_k(2 - A B_k)$ modulo $x^{2k}$. "
            r"Second, substituting $A_{2k} B_k \equiv 1 + x^k E_k \pmod{x^{2k}}$ collapses Newton's formula into the middle-product patch $B_k - x^k (B_k E_k \bmod x^k)$. "
            r"Finally, degree counting proves that evaluating $A_{2k} B_k$ via a length-$2k$ cyclic NTT aliases only indices $[0, k-2]$, leaving the entire upper half $[k, 2k-1]$ exact."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Since $A(x) B_k(x) \equiv 1 \pmod{x^k}$, write $1 - A(x)B_k(x) = x^k U(x)$ for some power series $U(x)$. "
                    r"Checking the Newton iterate $B'_{2k} = B_k(2 - A B_k)$ yields $1 - A B'_{2k} = 1 - 2 A B_k + (A B_k)^2 = (1 - A B_k)^2 = x^{2k} U(x)^2 \equiv 0 \pmod{x^{2k}}$, proving $A B'_{2k} \equiv 1 \pmod{x^{2k}}$."
                ),
                "why_needed": (
                    r"This establishes quadratic $x$-adic convergence — the core mechanism that doubles exact precision from $k$ to $2k$ in a single algebraic step."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "That one algebraic identity literally squares the leftover error, doubling its leading streak of zeros!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "One step turns ten accurate slots into twenty, twenty into forty — explosive progress!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because only terms below $x^{2k}$ matter modulo $x^{2k}$, replace $A$ by $A_{2k}$ and write $A_{2k} B_k \equiv 1 + x^k E_k \pmod{x^{2k}}$ with $\deg E_k < k$. "
                    r"Then $B_k(2 - A_{2k} B_k) \equiv B_k(1 - x^k E_k) = B_k - x^k B_k E_k \equiv B_k - x^k (B_k E_k \bmod x^k) \pmod{x^{2k}}$, matching $B_{2k}$ identically because $\deg B_k < k$."
                ),
                "why_needed": (
                    r"Rewriting the update in middle-product form separates the untouched lower half $B_k$ from the upper correction $-B_k E_k \bmod x^k$, eliminating the need for a triple polynomial product of degree $3k$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Instead of multiplying three huge polynomials together, we just measure the upper mistake and multiply it once by our current guess!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And notice the first half stays frozen — we only ever append the new upper half.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $\deg A_{2k} \leq 2k - 1$ and $\deg B_k \leq k - 1$, their true product $C(x) = A_{2k}(x) B_k(x)$ has degree at most $(2k - 1) + (k - 1) = 3k - 2$. "
                    r"Reducing $C(x)$ modulo $x^{2k} - 1$ (a length-$2k$ cyclic NTT) wraps any high term $c_d x^d$ with $2k \leq d \leq 3k - 2$ strictly onto index $d - 2k \in [0, k - 2]$."
                ),
                "why_needed": (
                    r"Tracking the exact destination range of wrapped terms proves that half-size length-$2k$ transforms never contaminate the upper half."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Every single term that overflows past the circle wraps strictly into the front half — not one stray crumb crosses the midpoint!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Even the highest possible term stops one seat shy of the upper half!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Since no wrapped term lands in $[k, 2k - 1]$, reading $[x^r](A_{2k} B_k \bmod (x^{2k} - 1))$ for $r = k, \ldots, 2k - 1$ recovers the exact coefficients of $E_k$. "
                    r"Finally, $\deg(B_k E_k) \leq (k - 1) + (k - 1) = 2k - 2 < 2k$, so computing $B_k E_k$ via a second length-$2k$ cyclic NTT suffers zero wrap-around at all, recovering $B_k E_k \bmod x^k$ exactly."
                ),
                "why_needed": (
                    r"This certifies that both convolutions in each Newton step run at length $2k$ rather than $4k$, cutting transform work and memory in half while maintaining 100% exactness."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Both halves of the doubling step fit inside snug double-sized circles with zero corruption of the numbers we keep!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Half-sized transforms, cached spectrum reuse, and exact results — that is why middle-product Newton is the gold standard in computer algebra!",
                    },
                ],
            },
        ],
    },
    "FH04-T3": {
        "deep_explanation": (
            r"At first glance, running $\log_2 N$ rounds of Newton–Raphson doubling where each round invokes fast NTTs might look like it should cost $O(N \log^2 N)$ time. "
            r"Theorem 3 proves something far stronger: because the transform length doubles at every step ($2, 4, 8, \ldots, M$), the costs form a geometric series whose sum is completely dominated by its final term! "
            r"Adding all earlier stages together costs less than a single copy of the final stage, so total runtime stays cleanly at $O(N \log N)$ — the exact same asymptotic class as a single polynomial multiplication. "
            r"Meanwhile, reusing three fixed scratch buffers of size $M < 2N$ across all iterations keeps memory strictly linear at $O(N)$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "skeptical",
                "text": "Wait a second — if we have to run fourteen whole rounds of fast transforms to reach sixteen thousand terms, doesn't repeating the whole process fourteen times make it fourteen times slower?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "amused",
                "text": "Not even close! Picture walking half a mile, then a quarter mile, then an eighth, all the way down to tiny baby steps. Add up EVERY single smaller walk put together, and all of them combined STILL total less than your one biggest stride!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "That is the magic of doubling! The early rounds operate on tiny arrays of length two, four, eight, and sixteen — they finish in a blink before the final big round even gets rolling!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "So inverting a massive polynomial takes only a small constant multiple of multiplying two polynomials once — and reusing the same three workbenches keeps memory completely flat.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does doubling sizes avoid picking up an extra logarithmic slowdown?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "When every round runs on the full size, ten rounds cost ten times as much. Here, the previous round is half as big, the one before that is a quarter as big, and so on! One plus a half plus a quarter plus an eighth never even reaches two!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "So all thirteen warmup rounds put together cost less than repeating the last round once!",
                    },
                ],
            },
            {
                "question": "Why does each doubling step need five transforms instead of six?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Because the current guess appears in BOTH multiplications of the step — first against the input sequence to find the mistake, and second against the mistake to build the patch! Transforming our current guess once and reusing it immediately saves a whole transform every single round.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Measure once, cut twice — classic workshop thrift!",
                    },
                ],
            },
            {
                "question": "How does the solver keep memory usage linear instead of allocating fresh arrays every round?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "You allocate just three reusable scratch tables sized for the final round up front, and every smaller warmup round simply works in the front corner of those exact same tables!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Zero repeated allocations, tiny memory footprint, and blazing cache speed.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof sums the exact per-iteration NTT costs across doubling lengths $2^1, 2^2, \ldots, M$ where $M = 2^{\lceil \log_2 N \rceil} < 2N$. "
            r"Factoring out the largest logarithmic multiplier $\log_2(2M)$ reduces the remaining sum to a standard geometric progression bounded by $2M$, establishing $O(N \log N)$ time and $O(N)$ auxiliary space."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Round $N$ up to the smallest power of two $M = 2^{\lceil \log_2 N \rceil}$, which strictly satisfies $N \leq M < 2N$. "
                    r"Starting from $B_1 = a_0^{-1}$, the doubling loop sets $k = 2^j$ for $j = 0, 1, \ldots, \log_2 M - 1$, reaching precision $M \geq N$ at termination."
                ),
                "why_needed": (
                    r"Bounding $M < 2N$ guarantees that rounding up to a power of two at most doubles the problem size and never affects asymptotic complexity."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Even if the requested length is awkward, stepping up to the next doubling milestone never overshoots by even a factor of two!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "And once we pass the target length, we simply slice off the extra tail at the end.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"At iteration $j$, the transform length is $2k = 2^{j+1}$. "
                    r"Computing $\widehat{A}_{2k}$ and $\widehat{B}_k$, running one INTT to extract $E_k$, transforming $E_k$, and running one INTT on $\widehat{B}_k \odot \widehat{E}_k$ uses exactly five length-$2^{j+1}$ NTTs, costing $c(j + 1) 2^{j+1}$ field operations for a fixed constant $c > 0$."
                ),
                "why_needed": (
                    r"Expressing each stage's cost cleanly as a function of $j$ sets up the exact summation across all stages."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Reusing the transformed guess means every doubling round takes just five fast sweeps at that round's current size!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Notice how small those sweeps are when the round index is near the bottom.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Summing across all rounds gives $T(N) \leq c \sum_{j=0}^{\log_2 M - 1} (j + 1) 2^{j+1}$. "
                    r"Replacing each $(j + 1)$ by its upper bound $\log_2(2M)$ pulls the log outside, leaving the geometric sum $\sum_{j=0}^{\log_2 M - 1} 2^{j+1} = 2(2^{\log_2 M} - 1) < 2M$, so $T(N) < 4 c M \log_2(2M)$."
                ),
                "why_needed": (
                    r"The geometric series bound collapses the sum of all $\log_2 M$ stages into a single constant multiple of the last stage."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Adding two plus four plus eight all the way up to the final size always stays strictly below twice that final size!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "That is why all the earlier iterations practically disappear into the rounding error!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Substituting $M < 2N$ into $T(N) < 4 c M \log_2(2M)$ immediately yields $T(N) = O(N \log N)$. "
                    r"Because each doubling pass overwrites the same three pre-allocated length-$M$ buffers, peak memory stays $O(M) = O(N)$."
                ),
                "why_needed": (
                    r"This completes both the time and space complexity proof, showing series inversion matches the speed of fast multiplication up to a small constant factor."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "At sixteen thousand terms, naive climbing needs over a hundred thirty million multiplications, while this geometric doubling finishes in under twenty milliseconds!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Same speed class as a single fast product, with flat linear memory!",
                    },
                ],
            },
        ],
    },
    "FH09-T1": {
        "deep_explanation": (
            r"Finding the best circular alignment between two length-$N$ DNA genomes $S$ and $T$ naively checks all $N$ rotations one by one in $O(N^2)$ time — over a billion base comparisons at $N = 32{,}768$. "
            r"Theorem 1 breaks equality down by nucleotide letter: two bases match if and only if both are `A`, or both are `C`, or both are `G`, or both are `T`, turning total matches at every rotation $d$ into the sum of four binary cross-correlations. "
            r"Reversing each indicator of $S$ and wrapping $T$ periodically turns all four cross-correlations into standard linear convolutions evaluated simultaneously across every shift $d \in \{0, \ldots, N - 1\}$. "
            r"Even cleaner, whenever $N$ is already a power of two, a length-$N$ cyclic convolution wraps $T$ automatically without doubling $T$'s array length at all."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Imagine holding two circular charm bracelets covered in thirty thousand colored beads — red, blue, green, and yellow — and trying to spin one until the most beads match. How do you score every single twist without spinning it thirty thousand times?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Play four quick solo games — one color at a time! First ignore everything except red beads and score how many reds line up at every twist simultaneously using a wave blend. Then do blue, green, and yellow, and add the four scorecards together!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Because a single spot on the bracelet can only hold one bead color at a time, those four color scorecards never double-count a match — their sum gives the exact total score for every possible rotation in one shot!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "And if the bracelet length happens to be a neat doubling number like eight or thirty-two thousand, you do not even have to unroll the second bracelet twice — the circular transform spins it around automatically!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does splitting DNA into four separate one-or-zero strips work without double counting?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Every position on a strand holds exactly one of the four letters — never two at once! So if both strands have a G at that spot, the G strip scores one while the A, C, and T strips all score zero. If they disagree, all four strips score zero!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "Clean one-or-zero switches! Adding all four channels literally counts every exact bead match.",
                    },
                ],
            },
            {
                "question": "Why do we reverse the first strand and double the second strand?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Fast wave blending naturally slides one ribbon backwards over the other, so flipping the first strand end-to-end cancels that flip! And repeating the second bracelet end-to-end lets the first strand slide smoothly across the seam where the circle closes.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "amused",
                        "text": "Except on power-of-two bracelets, where circular blending already sews the seam together for free!",
                    },
                ],
            },
            {
                "question": "Does this idea only work for four-letter DNA, or for bigger alphabets too?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "The exact same splitting identity works for any finite alphabet — proteins with twenty amino acids, binary signals, you name it! DNA is an especially sweet spot because four letters means only four indicator channels total.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Four tiny channels instead of a billion pairwise checks — no wonder circular plasmid alignment runs in milliseconds!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof partitions character equality at each aligned position into a sum of four disjoint indicator products over $\Sigma = \{\mathrm{A}, \mathrm{C}, \mathrm{G}, \mathrm{T}\}$ and interchanges the finite sums over position and symbol. "
            r"Re-indexing with $r = N - 1 - i$ then identifies each symbol's circular cross-correlation with a linear convolution against the doubled periodic target (or directly with a length-$N$ cyclic convolution when $N = 2^m$)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because each site of $S$ and $T$ holds a unique symbol from $\Sigma$, the equality indicator $\mathbf{1}[S_i = T_{(i+d)\bmod N}]$ equals $1$ if and only if $S_i = \sigma$ and $T_{(i+d)\bmod N} = \sigma$ for a unique $\sigma \in \Sigma$. "
                    r"Hence $\mathbf{1}[S_i = T_{(i+d)\bmod N}] = \sum_{\sigma \in \Sigma} I_\sigma(S)_i I_\sigma(T)_{(i+d)\bmod N}$ identically."
                ),
                "why_needed": (
                    r"Converting non-arithmetic symbol equality into a sum of binary products makes the alignment count linear and separable by letter."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Two beads match if and only if they are both red, or both blue, or both green, or both yellow — never more than one at once!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yep! Turning letter matching into pure ones and zeros unlocks our entire fast-convolution toolbox.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Summing Step 1 over $i = 0, \ldots, N - 1$ and swapping the order of the two finite sums yields "
                    r"$\mathrm{Matches}(d) = \sum_{\sigma \in \Sigma} \sum_{i=0}^{N-1} I_\sigma(S)_i I_\sigma(T)_{(i+d)\bmod N} = \sum_{\sigma \in \Sigma} (I_\sigma(S) \star I_\sigma(T))[d]$."
                ),
                "why_needed": (
                    r"Pulling the symbol sum outside turns total match scoring into four independent circular cross-correlations."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Swapping the two totals lets us score all rotations for A, all rotations for C, all for G, and all for T completely separately!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And adding the four curves together at the end gives the exact combined score at every single rotation.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"With $a_r^{(\sigma)} = \mathbf{1}[S_{N-1-r} = \sigma]$, substituting $r = N - 1 - i$ rewrites the convolution index $N - 1 + d - r$ as $i + d$. "
                    r"Thus $(a^{(\sigma)} * b^{(\sigma)})[N - 1 + d] = \sum_{r=0}^{N-1} a_r^{(\sigma)} b_{N-1+d-r}^{(\sigma)} = \sum_{i=0}^{N-1} \mathbf{1}[S_i = \sigma] b_{i+d}^{(\sigma)}$."
                ),
                "why_needed": (
                    r"This index reversal converts the forward difference index $i + d$ of cross-correlation into the standard convolution sum $r + j = N - 1 + d$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Reversing the first bracelet's strip turns sliding-forward correlation straight into standard polynomial convolution!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Every rotation score just sits neatly at a fixed offset in the output array.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For $0 \leq i < N$ and $0 \leq d < N$, $i + d$ stays inside $[0, 2N - 2]$, where the periodic copy $b_{i+d}^{(\sigma)}$ equals $I_\sigma(T)_{(i+d)\bmod N}$ exactly, confirming the linear convolution identity. "
                    r"When $N = 2^m$, the length-$N$ cyclic convolution pairs $a_r^{(\sigma)}$ directly with $I_\sigma(T)_{(N-1+d-r)\bmod N} = I_\sigma(T)_{(i+d)\bmod N}$ at index $(N - 1 + d)\bmod N$, eliminating array doubling altogether."
                ),
                "why_needed": (
                    r"This verifies exact wrap-around alignment for all $N$ and unlocks a $2\times$ memory and speed optimization whenever $N$ is a power of two."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Doubling the second strip handles the wrap-around seam for any length, and on power-of-two lengths the circular transform handles the seam natively with zero doubling!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Exact alignment scores at every single shift, ready for fast wave evaluation!",
                    },
                ],
            },
        ],
    },
    "FH09-L1": {
        "deep_explanation": (
            r"Evaluating four separate real convolutions via FFT naively requires eight forward transforms and four inverse transforms — twelve FFTs in total. "
            r"Lemma 1 slices that workload by more than half down to just five FFTs using conjugate complex-pair packing! "
            r"By placing `A` on the real axis and `C` on the imaginary axis of $P_1 = a^{(\mathrm{A})} + i a^{(\mathrm{C})}$, while placing `A` on the real axis and **negated** `C` on the imaginary axis of $Q_1 = b^{(\mathrm{A})} - i b^{(\mathrm{C})}$, multiplying them puts the sum of exact `A`-matches and `C`-matches cleanly into the real part while segregating all unwanted `A`-against-`C` cross-terms into the imaginary part! "
            r"Summing the `(A, C)` and `(G, T)` products directly in the frequency domain before one shared inverse FFT runs in 4 forward FFTs plus 1 IFFT, and IEEE-754 double-precision error stays around $10^{-10} \ll 0.5$ at $N = 32{,}768$, guaranteeing 100% exact integer rounding."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "We have four separate DNA colors to match — how on earth do you cram all four matching jobs into just five fast wave transforms instead of twelve?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Give each wave transform two perpendicular lanes — call them East-West and North-South! Load A beads onto East-West and C beads onto North-South, except flip C backwards to South on the second bracelet!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "playful",
                "text": "When you multiply those two compass directions together, East times East lands East, and North times South flips right onto East too — so A-with-A and C-with-C automatically add up in the East-West lane, while messy A-with-C mismatches get banished to North-South where we just toss them away!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Then do the same pairing for G and T, add the two frequency blends together, run ONE single shared reverse transform, and round to the nearest whole number — because floating-point dust stays ten billion times smaller than half a bead!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why did we have to flip the sign of C on the second bracelet?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Normally, multiplying two North-South quantities together gives a MINUS sign on the East-West lane, which would subtract C matches from A matches! Flipping the second bracelet's C negative turns that minus into a plus so A matches and C matches ADD together!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "A minus times a minus gives a plus — one tiny sign flip makes two colors ride piggyback in the exact same lane!",
                    },
                ],
            },
            {
                "question": "How do we share just ONE reverse transform across both color pairs?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Because the wave transform is completely additive! Transforming wave one back and transforming wave two back and adding them gives the exact same result as adding them together first in the frequency domain and running ONE reverse transform!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "excited",
                        "text": "Four forward sweeps plus one shared reverse sweep — five transforms instead of twelve for the exact same answer!",
                    },
                ],
            },
            {
                "question": "Are decimal computers really safe from rounding errors when counting exact bead matches?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "We checked the worst-case drift mathematically! Standard double-precision decimals hold over fifteen digits of accuracy, while our strand lengths top out around thirty-two thousand. Even in the absolute worst pileup, the decimal dust sits around one ten-billionth — billions of times too small to ever tip a whole number by half!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "So rounding to the nearest whole number lands dead-center on the true integer every single time!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof expands the complex convolution $(a^{(\mathrm{A})} + i a^{(\mathrm{C})}) * (b^{(\mathrm{A})} - i b^{(\mathrm{C})})$ to verify that its real part equals the exact sum of the `A` and `C` convolutions while cross-symbol products sit solely in the imaginary part. "
            r"Linearity of the DFT merges both complex pairs into a single shared inverse FFT, and a standard radix-2 floating-point norm bound proves the rounding error stays $\approx 10^{-10} \ll 0.5$ under IEEE-754 double precision."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because $i \cdot (-i) = -i^2 = +1$, expanding $P_1 * Q_1 = (a^{(\mathrm{A})} + i a^{(\mathrm{C})}) * (b^{(\mathrm{A})} - i b^{(\mathrm{C})})$ separates cleanly into "
                    r"$(a^{(\mathrm{A})} * b^{(\mathrm{A})} + a^{(\mathrm{C})} * b^{(\mathrm{C})}) + i(a^{(\mathrm{C})} * b^{(\mathrm{A})} - a^{(\mathrm{A})} * b^{(\mathrm{C})})$."
                ),
                "why_needed": (
                    r"This algebraic identity shows why conjugate pairing (using $-i$ on $Q_1$) turns $i^2 = -1$ into $+1$ so the two same-base correlations add rather than subtract."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Multiplying out the two-lane numbers lands A-with-A and C-with-C together with a plus sign right in the real part!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "And every unwanted mismatch like A-with-C gets shoved neatly into the imaginary bin.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Discarding the imaginary part via $\mathrm{Re}(\cdot)$ annihilates the cross-symbol terms $a^{(\mathrm{C})} * b^{(\mathrm{A})} - a^{(\mathrm{A})} * b^{(\mathrm{C})}$, leaving exactly $a^{(\mathrm{A})} * b^{(\mathrm{A})} + a^{(\mathrm{C})} * b^{(\mathrm{C})}$. "
                    r"Repeating identically for the $(\mathrm{G}, \mathrm{T})$ pair and adding gives $\mathrm{Re}((P_1 * Q_1)[k] + (P_2 * Q_2)[k]) = \sum_{\sigma \in \Sigma} (a^{(\sigma)} * b^{(\sigma)})[k]$."
                ),
                "why_needed": (
                    r"This proves complex-pair packing loses zero information about the true four-channel match count."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Taking the real part throws away every cross-color ghost in one wipe and hands us the exact four-letter sum!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Zero extra bookkeeping needed to separate the channels afterward.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"By linearity of the inverse DFT, $\mathrm{IFFT}(\widehat{P}_1 \odot \widehat{Q}_1) + \mathrm{IFFT}(\widehat{P}_2 \odot \widehat{Q}_2) = \mathrm{IFFT}(\widehat{P}_1 \odot \widehat{Q}_1 + \widehat{P}_2 \odot \widehat{Q}_2)$. "
                    r"Thus computing all four nucleotide convolutions requires only $4$ forward FFTs ($\widehat{P}_1, \widehat{Q}_1, \widehat{P}_2, \widehat{Q}_2$) and $1$ shared IFFT — $5$ transforms total."
                ),
                "why_needed": (
                    r"Collapsing the two inverse transforms into one cuts total FFT operations from $12$ (four real pairs) or $6$ (two separate complex pairs) down to $5$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Add the two blended spectra together while they are still in wave form, then ride one single return bus home!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Five transforms total for all four DNA letters — that is seriously slick!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Since each position holds at most one of `A`/`C` (or `G`/`T`), every entry of $P_m$ and $Q_m$ has magnitude at most $1$, giving $\|P_m\|_2 \leq \sqrt{N}$ and $\|Q_m\|_2 \leq \sqrt{2N}$. "
                    r"Under IEEE-754 double precision ($\epsilon_{\mathrm{mach}} = 2^{-52} \approx 2.22 \times 10^{-16}$) and $M \leq 65{,}536$, standard radix-2 error analysis bounds $|\hat{c}_k - c_k| = O(\epsilon_{\mathrm{mach}} N \log M) \approx 10^{-10} \ll 0.5$, guaranteeing $\mathrm{round}(\mathrm{Re}(\hat{c}_k)) = c_k$ exactly."
                ),
                "why_needed": (
                    r"Floating-point FFTs are fast, so proving the error stays orders of magnitude below $0.5$ certifies exact integer outputs across the full constraint $N \leq 32{,}768$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "With errors down around ten to the minus ten, we are nine orders of magnitude away from ever mis-rounding an integer!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "You get full floating-point wave speed with ironclad exact whole-number accuracy!",
                    },
                ],
            },
        ],
    },
    "FH09-T2": {
        "deep_explanation": (
            r"Theorem 2 assembles Theorem 1 and Lemma 1 into a complete end-to-end resource bound for optimal circular DNA alignment over any finite alphabet $\Sigma$. "
            r"Choosing the transform length $M = N$ when $N$ is a power of two (and $M = 2^{\lceil \log_2(2N-1) \rceil} < 4N$ otherwise) guarantees $M = \Theta(N)$ across every possible genome size. "
            r"Building the binary indicators takes $O(|\Sigma| N)$ time, running the complex-packed radix-2 FFTs takes $O(|\Sigma| M \log M) = O(|\Sigma| N \log N)$ time, and scanning all $N$ candidate rotations in ascending order finds the maximum match count $M^*$ and earliest tie-breaking shift $d^*$ in $O(N)$ time. "
            r"With $|\Sigma| = 4$ for DNA, total runtime collapses from quadratic $O(N^2)$ down to $O(N \log N)$ using only $O(N)$ workspace."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "So if we zoom out and time the entire bracelet-matching machine from reading the two DNA strings to picking the winning twist, how fast does the whole thing actually run?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Think of the difference between checking a billion bead pairs by hand versus five lightning-quick wave sweeps! Preparing the strips takes one quick stroll, the five transforms do the heavy lifting in a fraction of a blink, and scanning for the highest score takes one more quick stroll!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "focused",
                "text": "And because we walk through the rotations in strict order from zero upward — only replacing our champion when a score strictly beats the old record — we automatically pick the smallest winning twist in case of a tie!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "At thirty-two thousand bases, checking every shift directly means over a billion comparisons, while our packed solver finishes in about twenty milliseconds using plain linear memory.",
            },
        ],
        "interactive_qa": [
            {
                "question": "What happens if the genome length is NOT a neat power of two?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "We simply round double the length up to the next power of two! That ceiling is always strictly less than four times the original length, so it never blows up memory or runtime — it stays in the exact same speed class.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "At worst a tiny bit of extra room on the workbench, never a slowdown surprise!",
                    },
                ],
            },
            {
                "question": "How do we guarantee picking the smallest rotation when two twists tie for first place?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "Start scanning at twist zero, then one, two, three, all the way around, and only crown a new winner when its score is STRICTLY higher than your current best! That way any later tie politely steps aside and the earliest champion keeps the trophy.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Simple, clean, and impossible to mess up!",
                    },
                ],
            },
            {
                "question": "Which step dominates the runtime in practice?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "focused",
                        "text": "The five fast wave transforms do almost all the work, because building the strips and picking the winning rotation only walk through the data once! That is why packing pairs of colors to cut the transform count from twelve down to five gave such a huge real-world boost.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Every single piece fits together — the theory directly drives the twenty-millisecond finish!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof sums the time and memory of each pipeline phase: transform-length selection ($M < 4N$), indicator construction ($O(|\Sigma| N)$), complex-packed radix-2 FFT evaluation ($O(|\Sigma| M \log M)$), and ascending linear scan for $(M^*, d^*)$ ($O(N)$). "
            r"Because $M = \Theta(N)$, the transform phase dominates, yielding $O(|\Sigma| N \log N)$ total time and $O(N)$ auxiliary space."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Choose $M = N$ whenever $N$ is already a power of two (exploiting Theorem 1's cyclic shortcut), and $M = 2^{\lceil \log_2(2N-1) \rceil}$ otherwise. "
                    r"Since $2N - 1 < 2N$, rounding up to the next power of two strictly satisfies $2N - 1 \leq M < 4N$, ensuring $M = \Theta(N)$ for every input length."
                ),
                "why_needed": (
                    r"Bounding $M < 4N$ guarantees that padding to a radix-2 transform length multiplies time and space by at most a small constant."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So our workspace never balloons — even for the worst awkward length, it stays under four times the string size!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "And on power-of-two lengths, it does not grow at all!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Scanning $S$ and $T$ once populates the $|\Sigma|$ binary indicator arrays (or directly fills the $\lceil |\Sigma|/2 \rceil$ complex buffers $P_m, Q_m$) in $O(|\Sigma| N)$ time."
                ),
                "why_needed": (
                    r"Confirming indicator construction is linear ensures input encoding never becomes a bottleneck."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "One quick walk across both DNA strings fills all four color maps immediately.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Simple straight-line work, completely overshadowed by the transforms.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Evaluating $\lceil |\Sigma|/2 \rceil$ complex pairs runs $2\lceil |\Sigma|/2 \rceil$ forward radix-2 FFTs plus $1$ shared inverse FFT of length $M$ (exactly $5$ FFTs for $|\Sigma| = 4$). "
                    r"Each length-$M$ Cooley–Tukey FFT takes $O(M \log M)$ operations, giving $O(|\Sigma| M \log M) = O(|\Sigma| N \log N)$ total time."
                ),
                "why_needed": (
                    r"This accounts for the dominant computational phase and connects Lemma 1's packing directly to the asymptotic bound."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Five fast sweeps over the padded strips handle all four DNA channels together!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Way faster than comparing every single pair of bases across all thirty-two thousand rotations!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Iterating $d = 0, 1, \ldots, N - 1$ in increasing order, rounding each match score, and updating $(M^*, d^*)$ only on a strict improvement takes $O(N)$ time and automatically finds the smallest maximizing rotation $d^*$. "
                    r"Storing the working FFT buffers requires $O(M) = O(N)$ auxiliary space."
                ),
                "why_needed": (
                    r"This verifies exact tie-breaking for $d^*$ and confirms both the $O(|\Sigma| N \log N)$ time and $O(N)$ memory bounds."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "One final pass from rotation zero upward hands back the highest match count and the earliest tie-breaking shift in linear time.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Down from over a billion comparisons to twenty milliseconds in Rust — mission accomplished!",
                    },
                ],
            },
        ],
    },
    "FH14-L1": {
        "deep_explanation": (
            r"Ordinary OR-convolution combines pairs of subsets whose union is $S$ ($A \cup B = S$), which is fast via Zeta transforms ($O(n 2^n)$), but it illegally counts overlapping pairs where $A \cap B \neq \emptyset$. "
            r"Lemma 1 supplies the tiny, decisive algebraic bridge that turns fast OR-convolution into exact disjoint subset convolution: given $A \cup B = S$, the sets $A$ and $B$ are disjoint if and only if their sizes add up to $|S|$ ($|A| + |B| = |S|$). "
            r"Because subset size is an integer rank between $0$ and $n$, this lets us replace the messy set-intersection check $A \cap B = \emptyset$ with a clean arithmetic size constraint that interacts seamlessly with polynomial convolution in the rank dimension."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Suppose we split a twelve-person project team into a morning crew and an afternoon crew that together cover everyone. How can we tell instantly if nobody accidentally got double-booked onto both shifts?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Don't even read the names — just count the headcounts! If everyone is covered AND the morning crew plus the afternoon crew add up to twelve people total, nobody could possibly be wearing two hats!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Because the moment even ONE person signs up for both shifts, adding the two crew headcounts jumps to thirteen or higher! Exact headcount equals zero overlap!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "That tiny observation is what unlocks fast subset convolution — instead of checking every pair for overlapping names, we simply sort teams by headcount and match pairs whose sizes sum right on target.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Wait — is checking the headcounts enough on its own without knowing they cover the whole group?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "skeptical",
                        "text": "Good catch — definitely not! If Alice is in both crews and Bob is left out completely, the two headcounts still add up to the group size even though Alice is double-booked! You NEED both facts together: their union equals the whole group, AND their sizes add up.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "Aha! Once you already know nobody was left out, any double-booking has to push the combined headcount strictly above the roster size.",
                    },
                ],
            },
            {
                "question": "Why is tracking headcounts easier than checking for overlap directly?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Checking whether two teams overlap forces you to inspect them face-to-face, which breaks our fast transform tricks. Sorting teams by a small number like headcount — only zero through fifteen — lets fast transforms handle the union part while plain number addition enforces zero overlap!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "excited",
                        "text": "You trade a tangled set-overlap check for adding two tiny numbers together!",
                    },
                ],
            },
            {
                "question": "Does this rule still work if one of the two teams is completely empty?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Absolutely! If the morning crew has zero people and the afternoon crew has all twelve, zero plus twelve equals twelve and they share zero people — completely valid and totally disjoint!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Zero overlap is even easier when one shift gets the whole day off!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"This three-line proof applies the two-set inclusion–exclusion principle $|A \cup B| = |A| + |B| - |A \cap B|$ under the assumption $A \cup B = S$. "
            r"Rearranging isolates $|A \cap B| = |A| + |B| - |S|$, showing immediately that $A \cap B = \emptyset$ holds if and only if $|A| + |B| = |S|$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"For any two finite subsets $A, B \subseteq U$, counting elements of $A$ and $B$ separately counts every element in $A \cap B$ twice, so subtracting the overlap once gives the inclusion–exclusion identity $|A \cup B| = |A| + |B| - |A \cap B|$."
                ),
                "why_needed": (
                    r"Inclusion–exclusion is the exact numerical equation linking union size, individual sizes, and intersection size."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Adding the two team rosters counts everyone once, except double-booked folks who get counted twice!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "So subtracting the overlap once gives the exact count of unique people across both shifts.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Substituting the hypothesis $A \cup B = S$ (so $|A \cup B| = |S|$) and solving for $|A \cap B|$ gives $|A \cap B| = |A| + |B| - |S| \geq 0$."
                ),
                "why_needed": (
                    r"Expressing $|A \cap B|$ purely in terms of $|A|$, $|B|$, and $|S|$ removes any explicit mention of individual elements."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Once we know the union matches the whole roster, the number of double-booked people is literally the excess headcount!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Every extra head beyond the roster size represents one exact overlap.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because the intersection $A \cap B$ is a finite set, it is empty if and only if its cardinality is $0$. "
                    r"Therefore $A \cap B = \emptyset \Leftrightarrow |A \cap B| = 0 \Leftrightarrow |A| + |B| = |S|$, completing the equivalence."
                ),
                "why_needed": (
                    r"This equivalence lets Theorem 1 enforce disjointness purely by filtering the ranked union convolution at rank $k = |S|$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Zero excess headcount means zero double-booked volunteers — simple as that!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "What a clean little three-step gem — now let's see how Theorem 1 uses it to speed everything up!",
                    },
                ],
            },
        ],
    },
    "FH14-T1": {
        "deep_explanation": (
            r"Theorem 1 turns Lemma 1's headcount criterion into a full algebraic transform algorithm for disjoint subset convolution! "
            r"First, it proves Möbius inversion on the Boolean lattice: summing over all submasks ($\mathcal{Z}$) and alternating signs by omitted elements ($\mathcal{M}$) are exact inverses of each other because $(1 - 1)^d = 0$ for every $d > 0$. "
            r"Next, it stratifies $f$ and $g$ into $n + 1$ ranked layers $\tilde{f}_i, \tilde{g}_j$ sorted by subset cardinality, applies the Zeta transform to every layer, and convolves the transformed layers pointwise across ranks: $\widehat{h}_k(S) = \sum_{i=0}^k (\mathcal{Z}\tilde{f}_i)(S)(\mathcal{Z}\tilde{g}_{k-i})(S)$. "
            r"Because the Zeta transform turns union-convolution into pointwise multiplication, inverting $\widehat{h}_k$ via $\mathcal{M}$ recovers all pairs with $A \cup B = S$ and $|A| + |B| = k$ — so reading rank $k = |S|$ selects exclusively disjoint partitions of $S$!"
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Okay, I buy that checking team headcounts detects double-booking. But how do you multiply teams together using that rule without checking every pair of subsets one by one?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "File every team into shelves labeled by team size — shelf zero, shelf one, shelf two, all the way up! On each shelf, accumulate cumulative sub-team totals so every roster knows the sum of all smaller crews living inside it!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "playful",
                "text": "Now for any target combined headcount — say five — just multiply shelf zero with shelf five, shelf one with shelf four, shelf two with shelf three, right inside each roster slot! Then peel off the overcounted smaller sub-rosters with an alternating-sign cleanup sweep!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "When you finally read off shelf five for every five-person roster, the alternating sweep guarantees the two teams cover everyone, and shelf five guarantees their sizes add to five — so every single overlap vanishes automatically!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the alternating-sign cleanup sweep undo the cumulative sub-team totals so cleanly?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "It is inclusion-exclusion in action! Any smaller sub-team missing even one person gets added and subtracted an equal number of times depending on how many leftover people you include, so every stray sub-team cancels to zero and ONLY the exact target roster survives!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Even counts plus, odd counts minus — every sub-roster except the exact match wipes itself off the board!",
                    },
                ],
            },
            {
                "question": "What happens to pairs that overlap during the middle calculation?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "They actually DO get computed — they just end up sitting on the WRONG shelf! Say two three-person teams overlap on one person to cover a five-person group: their product lands on shelf six instead of shelf five, so when we read shelf five for that five-person group, we walk right past them!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "amused",
                        "text": "Haha, we don't even bother fighting the overlaps — we just let them pile up on higher shelves and ignore those shelves at checkout!",
                    },
                ],
            },
            {
                "question": "How does boundary-rank pruning make the inner loop even faster?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Teams of size zero, size one, and full size are trivial to compute directly in a blink! Handling those three boundary sizes separately trims the main shelf-mixing loop down to at most thirteen multiplications per slot, so we can even add them all up in wide unsigned integers and take the prime remainder just once at the end!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Less shelf work AND one single remainder instead of thirteen — talk about clever engineering!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof first proves Möbius inversion ($\mathcal{M}\mathcal{Z} = \mathrm{id}$) by exchanging sums and collapsing the inner alternating sum via the binomial identity $(1 - 1)^d = \mathbf{1}[d = 0]$. "
            r"It then expands the rank-convolved product $\widehat{h}_k(S)$ to show it equals the Zeta transform of $c_k(R) = \sum_{A \cup B = R,\, |A|+|B|=k} f(A)g(B)$, so applying $\mathcal{M}$ and evaluating at $k = |S|$ invokes Lemma 1 to recover the exact disjoint subset convolution."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Substituting the definition of $\mathcal{Z}\phi$ into $\mathcal{M}(\mathcal{Z}\phi)(S)$ produces the double sum $\sum_{R \subseteq S} (-1)^{|S \setminus R|} \sum_{T \subseteq R} \phi(T)$. "
                    r"Reversing the order of summation over the chain $T \subseteq R \subseteq S$ gathers the coefficient of each $\phi(T)$ into $\sum_{T \subseteq R \subseteq S} (-1)^{|S \setminus R|}$."
                ),
                "why_needed": (
                    r"Exchanging the two sums isolates the exact net weight multiplying every submask value $\phi(T)$ after applying Zeta followed by Möbius."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "We want to see how many times each smaller sub-team gets added or subtracted after both sweeps, right?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! Grouping by each sub-team lets us tally its pluses and minuses cleanly.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Let $d = |S \setminus T|$ and write every intermediate set $R$ between $T$ and $S$ uniquely as $R = T \cup W$ for a subset $W \subseteq S \setminus T$. "
                    r"Grouping by $j = |W|$ turns the inner weight into $\sum_{j=0}^d \frac{d!}{j!(d-j)!} (-1)^{d-j} = (1 - 1)^d$, which equals $1$ when $d = 0$ ($T = S$) and $0$ whenever $d \geq 1$, proving $\mathcal{M}(\mathcal{Z}\phi) = \phi$."
                ),
                "why_needed": (
                    r"Proving $\mathcal{M} = \mathcal{Z}^{-1}$ guarantees that any function encoded via submask sums can be recovered losslessly."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "If a sub-team is missing even one person from the target group, its pluses and minuses balance out to zero like one minus one!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Only the exact target group itself has zero missing people and survives with weight one.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Expanding $\widehat{h}_k(S) = \sum_{i=0}^k (\sum_{A \subseteq S} \tilde{f}_i(A))(\sum_{B \subseteq S} \tilde{g}_{k-i}(B))$ sums $f(A)g(B)$ over all pairs $A, B \subseteq S$ with $|A| = i$ and $|B| = k - i$, i.e., $|A| + |B| = k$. "
                    r"Because $A \subseteq S$ and $B \subseteq S$ holds if and only if $A \cup B \subseteq S$, grouping pairs by their union $R = A \cup B \subseteq S$ yields $\widehat{h}_k(S) = \sum_{R \subseteq S} \sum_{A \cup B = R,\, |A|+|B|=k} f(A)g(B)$."
                ),
                "why_needed": (
                    r"Grouping by $R = A \cup B$ reveals that multiplying Zeta-transformed ranked layers secretly computes the Zeta transform of the exact rank-$k$ union convolution."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Multiplying complementary size shelves automatically bundles every pair whose union fits inside our group and whose headcounts hit the target size!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Oh! So the product is already the cumulative total of the exact union-and-size buckets we wanted!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Defining $c_k(R) = \sum_{A \cup B = R,\, |A|+|B|=k} f(A)g(B)$, Step 3 says $\widehat{h}_k = \mathcal{Z} c_k$. "
                    r"Applying $\mathcal{M} = \mathcal{Z}^{-1}$ from Step 2 gives $(\mathcal{M}\widehat{h}_k)(S) = c_k(S)$, and selecting $k = |S|$ applies Lemma 1 ($A \cup B = S \wedge |A| + |B| = |S| \Leftrightarrow A \cup B = S \wedge A \cap B = \emptyset$) to yield $(\mathcal{M}\widehat{h}_{|S|})(S) = (f *_{\mathrm{sub}} g)(S)$."
                ),
                "why_needed": (
                    r"This completes the proof of correctness for ranked subset convolution, connecting Möbius inversion and Lemma 1 into an exact algorithm."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Run the alternating cleanup sweep to unwrap the union buckets, pick the shelf matching the group's true size, and Lemma 1 guarantees zero overlap!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Every single overlapping pair gets left harmlessly on the wrong shelf!",
                    },
                ],
            },
        ],
    },
    "FH14-T2": {
        "deep_explanation": (
            r"Evaluating the Zeta and Möbius transforms naively by looping over all submasks of every mask would still take $O(3^n)$ time — gaining nothing over brute-force disjoint subset convolution! "
            r"Theorem 2 shows that the $n$-pass Yates Sum-over-Subsets (SOS) butterfly evaluates both $\mathcal{Z}\phi$ and $\mathcal{M}\phi$ in just $O(n 2^n)$ operations by relaxing one bit dimension at a time. "
            r"After pass $b$, each slot $a^{(b)}(S)$ already accumulates every subset matching $S$ on the remaining bits $\{b, \ldots, n - 1\}$; switching $+$ to $-$ multiplies every omitted bit by $-1$ and turns the exact same loop into the Möbius inverse! "
            r"Across all $n + 1$ ranks, both the $3(n + 1)$ Yates transforms and the pointwise rank convolutions run in $O(n^2 2^n)$ total time and $O(n 2^n)$ space — beating $O(3^n)$ dramatically as $n$ grows."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Hold on — adding up every smaller sub-team inside every possible roster still sounds like a mountain of work! How does the Yates sweep do all thirty-two thousand rosters in a flash?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Handle just one volunteer at a time! On round one, every roster that includes Alice grabs the running total from its exact twin roster without Alice! On round two, every roster with Bob grabs from its twin without Bob!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Because Bob's round rides right on top of Alice's updated totals, after just fifteen tiny sweeps every single roster automatically holds the exact sum of ALL its sub-rosters — without ever looping over sub-rosters one by one!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "And to run the cleanup sweep in reverse, you literally change one plus sign to a minus sign in that exact same loop! At fifteen elements, that crushes brute-force checking nearly fivefold down to thirty-two milliseconds.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does handling one person at a time cover EVERY sub-team combination without missing any?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Each round gives every roster a two-way fork for that one person: keep them in, or leave them out! After handling Alice, every slot already sums both Alice-in and Alice-out. Then Bob's round combines both Bob-in and Bob-out of those sums, immediately covering all four combinations — and fifteen rounds cover every subset!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "It is like folding paper in half fifteen times — each single fold doubles how many sub-teams are packed inside every slot!",
                    },
                ],
            },
            {
                "question": "Why does simply changing plus to minus produce the exact alternating-sign inverse?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Whenever a sub-team drops a volunteer, it passes through the subtraction branch on that volunteer's round and picks up a factor of minus one! Drop two people and you pick up two minus signs, which flips back to plus; drop three people and you pick up minus one — matching the exact alternating pattern automatically!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "amused",
                        "text": "One character flipped from plus to minus in the code, and the entire inverse transform builds itself!",
                    },
                ],
            },
            {
                "question": "When does this ranked method pull far ahead of brute-force submask checking?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "dramatic",
                        "text": "Brute force triples every time you add one more element, while ranked convolution barely more than doubles! By fifteen elements, brute force does over fourteen million pairings whereas pruned ranked convolution finishes in under three million — and by twenty elements, the gap explodes past a hundredfold!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Tripling versus doubling is no contest at all once the team size climbs!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof verifies the $n$-pass Yates butterfly by induction on the processed bit index $b \in \{0, \ldots, n\}$, showing that each pass doubles the submask coverage per slot with $+$ yielding $\mathcal{Z}\phi$ and $-$ yielding $\mathcal{M}\phi$. "
            r"Counting operations across the $3(n + 1)$ transforms and the triangular rank-product loop then establishes the $O(n^2 2^n)$ time and $O(n 2^n)$ memory bounds."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Initialize $a^{(0)} = \phi$. For each bit dimension $b = 0, 1, \ldots, n - 1$, define $a^{(b+1)}(S) = a^{(b)}(S) + a^{(b)}(S \setminus \{b\})$ whenever $b \in S$, and $a^{(b+1)}(S) = a^{(b)}(S)$ whenever $b \notin S$. "
                    r"Updating in place requires visiting each of the $2^{n-1}$ masks containing bit $b$ once per pass."
                ),
                "why_needed": (
                    r"Defining the bit-by-bit transition explicitly sets up the inductive invariant across the $n$ hypercube dimensions."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So in each pass we only touch rosters that contain that volunteer, and add the matching roster that leaves them out?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Spot on! Half the slots just copy themselves forward, and the other half add one neighbor.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"By induction on $b$, $a^{(b)}(S) = \sum_{T \subseteq S,\; T \cap \{b,\ldots,n-1\} = S \cap \{b,\ldots,n-1\}} \phi(T)$: at $b = 0$ only $T = S$ matches, and step $b$ splits subsets agreeing above bit $b$ into those keeping bit $b$ ($a^{(b)}(S)$) and those dropping bit $b$ ($a^{(b)}(S \setminus \{b\})$). "
                    r"At $b = n$ no bits remain fixed, giving $\mathcal{Z}\phi$; replacing $+$ with $-$ multiplies each dropped bit by $-1$, accumulating $(-1)^{|S \setminus T|}$ and giving $\mathcal{M}\phi$."
                ),
                "why_needed": (
                    r"This proves both the forward Zeta butterfly and the sign-flipped Möbius butterfly compute the exact definitions from Theorem 1."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Each round unlocks one more person's yes-or-no choice, and by the final round every single sub-team inside the roster has been folded in!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And flipping the addition to subtraction tags every dropped person with a negative sign automatically.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Each Yates pass updates $2^{n-1}$ entries, so one full $n$-pass transform costs $n 2^{n-1}$ additions or subtractions ($O(n 2^n)$). "
                    r"Running $\mathcal{Z}$ on $n + 1$ ranks of $f$, $\mathcal{Z}$ on $n + 1$ ranks of $g$, and $\mathcal{M}$ on $n + 1$ ranks of $\widehat{h}$ executes $3(n + 1)$ transforms, totaling $O(n^2 2^n)$ additions."
                ),
                "why_needed": (
                    r"Accounting for all $O(n)$ ranked transform layers ensures the Zeta and Möbius sweeps stay within the $O(n^2 2^n)$ budget."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "One fast sweep per shelf across all sixteen shelves stays super light — just pure additions and subtractions!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Not even a single multiplication inside the entire Yates stage!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"At each of the $2^n$ masks, computing $\widehat{h}_k(S) = \sum_{i=0}^k (\mathcal{Z}\tilde{f}_i)(S)(\mathcal{Z}\tilde{g}_{k-i})(S)$ for $k = 0, \ldots, n$ performs $\sum_{k=0}^n (k + 1) = \frac{(n+1)(n+2)}{2}$ multiplications, totaling $\frac{(n+1)(n+2)}{2} 2^n = O(n^2 2^n)$ (trimmed to $\frac{(n-2)(n-1)}{2} 2^n$ when boundary ranks $0, 1, n$ are handled directly). "
                    r"Storing the ranked tables requires $O(n 2^n)$ memory."
                ),
                "why_needed": (
                    r"Confirming the pointwise rank-convolution cost matches the transform cost completes the $O(n^2 2^n)$ time and $O(n 2^n)$ space proof."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Add up both halves — the ranked sweeps and the shelf multiplications — and the whole algorithm grows way slower than brute-force tripling, barely more than doubling per extra volunteer!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "With boundary pruning at fifteen elements, that is under three million products and thirty-two milliseconds in Rust!",
                    },
                ],
            },
        ],
    },
    "FH17-T1": {
        "deep_explanation": (
            r"Multiplying two $40{,}000$-digit integers digit by digit takes $1.6 \times 10^9$ elementary products, whereas viewing each integer as a base-$B$ polynomial reduces multiplication to one fast convolution followed by carry propagation. "
            r"Choosing the right base $B = 10^w$ is a delicate balancing act: packing more digits per limb shortens the NTT, but squares the per-limb product ceiling $(B - 1)^2$. "
            r"Theorem 1 proves that base $B = 100$ ($w = 2$ digits per limb) hits the exact sweet spot for $D_A, D_B \leq 40{,}000$ and prime $p = 998{,}244{,}353$: the transform length stays $M \leq 65{,}536 \mid (p - 1)$ with zero circular wrap-around, and every exact integer convolution coefficient satisfies $0 \leq c_k \leq 196{,}020{,}000 < p$ — a comfortable $5.09\times$ safety margin! "
            r"By contrast, base $B = 1000$ would push $c_k$ past $1.33 \times 10^{10} > p$ and destroy exactness under a single 30-bit prime."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "If we want to multiply two colossal forty-thousand-digit numbers using our fast prime-clock blender, why pack them two digits per bundle instead of one digit or three digits?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Think of wrapping stacks of coins into paper rolls before weighing them! Putting just one digit in each roll wastes twice as many rolls as needed. Yet stuffing three digits per roll makes the uncarried piles grow past thirteen billion — spilling right over our one-billion clock ceiling!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Two digits per roll — counting in little bundles from zero up to ninety-nine — lands right in the Goldilocks zone! Even if both giant numbers were forty thousand nines in a row, the tallest pile stays under two hundred million, more than five times below our prime limit!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "And cutting the strip length in half keeps the fast transform right at sixty-five thousand slots, so a single exact prime transform delivers every uncarried column sum with zero rounding and zero wrap-around.",
            },
        ],
        "interactive_qa": [
            {
                "question": "What goes wrong if we get greedy and pack three digits into each bundle?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "urgent",
                        "text": "Three digits means each bundle can reach nine hundred ninety-nine, and multiplying two bundles hits almost a million! Stacking thirteen thousand of those in the middle column shoots past thirteen billion — way past our prime clock ceiling, so the clock wraps around and scrambles the true sum!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Then you would need multiple clocks and extra glue math just to repair the overflow — two digits per bundle avoids that entire headache!",
                    },
                ],
            },
            {
                "question": "Why does the transform size stay small enough for our prime clock?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Packing two digits per bundle shrinks forty thousand digits down to twenty thousand bundles per number. Their uncarried product needs just under forty thousand slots, which fits snugly inside sixty-five thousand five hundred thirty-six — well inside the millions of power-of-two slices our prime supports.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Plenty of room so the two ends never collide or wrap onto each other.",
                    },
                ],
            },
            {
                "question": "Is a five-times safety margin really enough for every possible pair of giant numbers?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "More than enough, because we checked the absolute mathematical worst case — every single digit in both numbers set to nine! No real input can ever climb a single point higher than all nines.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "If forty thousand nines times forty thousand nines fits with fivefold room to spare, every single input is completely safe!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof checks the two prerequisites for exact single-prime NTT polynomial multiplication: transform capacity and coefficient range. "
            r"First, bounding the base-100 limb lengths shows $L = L_A + L_B - 1 \leq 39{,}999 < M \leq 65{,}536 \mid (p - 1)$ for wrap-free roots of unity; second, bounding every term by $99^2$ across at most $20{,}000$ terms proves $0 \leq c_k \leq 196{,}020{,}000 < p$, certifying $\tilde{c}_k = c_k$ identically over $\mathbb{Z}$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Grouping $w = 2$ decimal digits per limb gives $L_A = \lceil D_A / 2 \rceil \leq 20{,}000$ and $L_B = \lceil D_B / 2 \rceil \leq 20{,}000$. "
                    r"The product polynomial $P_A(x) P_B(x)$ therefore has $L = L_A + L_B - 1 \leq 39{,}999$ coefficients, so rounding up to a power of two gives $M = 2^{\lceil \log_2 L \rceil} \leq 2^{16} = 65{,}536$."
                ),
                "why_needed": (
                    r"Verifying $L \leq M \leq 65{,}536$ guarantees the polynomial product fits inside a length-$M$ transform with zero cyclic aliasing."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Halving forty thousand digits into twenty thousand pairs means the full product needs under forty thousand slots!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Which slips comfortably inside sixty-five thousand five hundred thirty-six with room to spare.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $p - 1 = 998{,}244{,}352 = 119 \cdot 2^{23}$ and $M \leq 2^{16}$, $M$ divides $p - 1$ exactly. "
                    r"Therefore $\omega_M = 3^{(p-1)/M} \bmod p$ is a primitive $M$-th root of unity in $\mathbb{F}_p^\times$, making the length-$M$ NTT invertible and exact for linear products up to length $L \leq M$."
                ),
                "why_needed": (
                    r"An NTT of length $M$ over $\mathbb{F}_p$ only exists when $M \mid (p - 1)$; checking this certifies exact modular polynomial multiplication."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Our prime clock supports power-of-two slices all the way up to eight million, so sixty-five thousand is a walk in the park!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That guarantees our roots of unity exist and invert cleanly without wrap-around.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"In $c_k = \sum_{i+j=k} a_i b_j$, every valid pair $(i, j)$ satisfies $0 \leq i < L_A$ and $0 \leq j < L_B$, so at most $\min(L_A, L_B) \leq 20{,}000$ terms contribute to any single coefficient $c_k$. "
                    r"Since each base-100 limb lies in $\{0, \ldots, 99\}$, every individual product obeys $0 \leq a_i b_j \leq 99^2 = 9{,}801$."
                ),
                "why_needed": (
                    r"Bounding both the number of summands and the maximum size of each summand pins down the exact worst-case height of any column sum."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Even at the thickest middle column, at most twenty thousand roll pairs stack up, and no pair can beat ninety-nine times ninety-nine!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Now we just multiply those two ceilings together to find the tallest stack possible.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Multiplying the two bounds gives $0 \leq c_k \leq 20{,}000 \times 9{,}801 = 196{,}020{,}000 < 998{,}244{,}353 = p$ (over a $5.09\times$ margin). "
                    r"Because every true integer $c_k$ already lies strictly inside $[0, p - 1]$, reducing modulo $p$ leaves it untouched: $\tilde{c}_k = c_k \bmod p = c_k$ over $\mathbb{Z}$."
                ),
                "why_needed": (
                    r"This proves no modular wrap-around can occur, so the NTT outputs are exact integers ready for base-100 carry normalization."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "One hundred ninety-six million sits less than a fifth of the way to our prime limit — zero chance of wrap-around!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Every single uncarried column comes straight out of the clock transform as the exact whole number!",
                    },
                ],
            },
        ],
    },
    "FH17-T2": {
        "deep_explanation": (
            r"After Theorem 1 delivers the exact uncarried polynomial coefficients $c_k$ — which can reach nearly $200{,}000{,}000$ — we still need to turn them back into a valid base-100 integer where every limb sits cleanly inside $\{0, \ldots, 99\}$. "
            r"Theorem 2 proves via a crisp loop invariant that sweeping from least-significant limb upward — keeping $d_k = (c_k + \kappa_k) \bmod B$ and forwarding the carry $\kappa_{k+1} = \lfloor (c_k + \kappa_k) / B \rfloor$ — preserves the exact represented integer value at every single step! "
            r"Once the sweep passes the last polynomial limb $L - 1$, each leftover carry drops by a factor of $100$ per step and drains to zero in at most four extra limbs. "
            r"Stripping any trailing zero limbs then leaves the unique canonical base-100 expansion of $A \cdot B$, whose two-digit blocks spell out the exact decimal answer."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Okay, the fast transform just handed us a row of giant uncarried column totals — some nearly two hundred million high! How do we know our simple right-to-left broom sweep settles every last penny into the right decimal digit?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Picture trading coins at a bank counter! Every time a jar holds more than ninety-nine cents, you keep the loose change under a dollar in that jar and pass whole dollar bills straight to the jar on your left — the total money on the table never changes by a single cent!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And once you sweep past the end of the original piles, the leftover carry shrinks a hundredfold every step! Even a two-million carry drains completely dry in at most four extra jars!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "When the carry hits zero and every jar holds a clean two-digit bundle from zero to ninety-nine, reading those pairs side by side spells out the one and only exact decimal product.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does sweeping carries left-to-right never lose or invent value?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "At each jar, you split the pile into the remainder under one hundred plus exact multiples of one hundred. Moving each group of one hundred one slot to the left is worth the exact same amount because the neighboring slot has a hundred times the face value!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "Just like trading ten dimes for one dollar bill — the containers look tidier, and the grand total stays locked solid!",
                    },
                ],
            },
            {
                "question": "How can we be sure the carry loop finishes in at most four extra slots?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "Because even the tallest uncarried pile is under two hundred million, dividing by one hundred caps every carry below two million! Once no new piles come in, dividing two million by one hundred drops it to twenty thousand, then two hundred, then two, then zero — four steps flat!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "amused",
                        "text": "Four tiny extra jars and the spillover is completely gone!",
                    },
                ],
            },
            {
                "question": "Why do we have to be careful with leading zeros when printing the two-digit bundles?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "urgent",
                        "text": "Watch out for the middle jars! If an interior jar holds the number five, you MUST print it as zero-five so you do not swallow a decimal place — while the very leftmost jar prints cleanly without extra leading zeros!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Right! Two digits for every inner roll, and clean trimmed digits for the leading roll — no missing zeros!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof uses mathematical induction on the sweep index $t$ to show that the invariant $\sum_{k=0}^{t-1} d_k B^k + \kappa_t B^t = \sum_{k=0}^{t-1} c_k B^k$ holds throughout carry propagation. "
            r"After $t = L$, zero inputs force the carry to divide by $B = 100$ at each step and terminate within $4$ extra limbs, leaving a valid canonical base-$B$ expansion equal to $P_A(B)P_B(B) = A \cdot B$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Formulate the exact value-conservation invariant after $t$ steps: $\sum_{k=0}^{t-1} d_k B^k + \kappa_t B^t = \sum_{k=0}^{t-1} c_k B^k$ (treating $c_k = 0$ for all $k \geq L$). "
                    r"This states that the already-normalized digits plus the pending carry represent the exact same integer as the original uncarried limbs up through index $t - 1$."
                ),
                "why_needed": (
                    r"Stating a loop invariant gives an airtight inductive bridge connecting the polynomial coefficients $c_k$ to the final decimal limbs $d_k$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So at every single pause during the sweep, the tidy jars behind us plus the carry in our hand equal the exact original total so far?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Every single pause! Not a penny gained, not a penny lost.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"At the start $t = 0$, both sums are empty ($0$) and the initial carry is $\kappa_0 = 0$, so both sides of the invariant equal $0$ trivially."
                ),
                "why_needed": (
                    r"Verifying the $t = 0$ base case anchors the induction before the first carry step executes."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Before touching the first jar, nothing has been processed and the carry is zero — zero equals zero!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Clean starting line; now let's prove each step keeps the balance exact.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"At step $t$, Euclidean division of $s_t = c_t + \kappa_t$ by $B$ satisfies $c_t + \kappa_t = d_t + B \kappa_{t+1}$ with $0 \leq d_t < B$. "
                    r"Multiplying both sides by $B^t$ and adding the inductive hypothesis $\sum_{k=0}^{t-1} d_k B^k = \sum_{k=0}^{t-1} c_k B^k - \kappa_t B^t$ cancels $\kappa_t B^t$ cleanly to yield $\sum_{k=0}^t d_k B^k + \kappa_{t+1} B^{t+1} = \sum_{k=0}^t c_k B^k$."
                ),
                "why_needed": (
                    r"This inductive step proves every single carry transfer conserves the exact numerical value while guaranteeing $0 \leq d_t < B$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Handing off whole hundreds to the next jar cancels the incoming carry cleanly and leaves the exact new balance!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And every jar we finish is guaranteed to hold a neat value under a hundred.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For $k \geq L$, $c_k = 0$ so $\kappa_{k+1} = \lfloor \kappa_k / 100 \rfloor$; since every carry satisfies $\kappa_k < 2 \times 10^6 < 100^4$ (and stays far below $2^{64}$), $\kappa_K = 0$ is reached within at most $4$ extra limbs. "
                    r"Evaluating the invariant at $t = K \geq L$ gives $\sum_{k=0}^{K-1} d_k B^k = \sum_{k=0}^{L-1} c_k B^k = P_A(B) P_B(B) = A \cdot B$, and stripping trailing zeros leaves the unique canonical base-$100$ expansion."
                ),
                "why_needed": (
                    r"This guarantees termination in $O(1)$ extra limbs, certifies zero 64-bit carry overflow, and proves uniqueness of the final decimal output."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Once the carry drains to zero within four extra slots, the invariant collapses directly into the exact product of the two giant numbers!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Trim any trailing zero rolls and print each roll cleanly — exact to all eighty thousand digits!",
                    },
                ],
            },
        ],
    },
    "FH17-C1": {
        "deep_explanation": (
            r"Corollary 1 tallies every phase of the base-100 NTT big-integer multiplier to establish an $O(D \log D)$ word-operation bound and $O(D)$ memory bound for multiplying two $D$-digit integers. "
            r"Converting decimal strings to base-100 limbs, propagating carries, and formatting the decimal output all perform a single linear sweep costing $O(D)$ time. "
            r"The sole super-linear stage is the length-$M$ NTT ($M < 2D$) executing two forward transforms, $M$ pointwise modular products, and one inverse transform in $O(M \log M) = O(D \log D)$ 64-bit word operations. "
            r"At $D = 40{,}000$, this drops $1.6 \times 10^9$ grade-school digit products down to a sub-20-millisecond Rust execution."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Grade-school multiplication on two forty-thousand-digit numbers means a staggering one point six billion little digit products! How fast does the whole base-hundred clock pipeline run end to end?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Packing the digits into two-digit rolls takes one quick stroll, sweeping the carries takes one quick stroll, and printing the final digits takes one more quick stroll! Almost the whole race comes down to three fast wave sweeps!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "triumphant",
                "text": "And because every single number inside those wave sweeps fits comfortably in native sixty-four-bit machine words, the processor blazes through sixty-five thousand slots in under twenty milliseconds!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "Notice how evenly balanced the memory stays too — just a handful of flat arrays whose size grows strictly in proportion to the number of digits.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the transform length stay below twice the digit count instead of four times?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Packing two digits per bundle cuts each input length in half! So two forty-thousand-digit numbers become two twenty-thousand-bundle strips, whose product has length forty thousand — and rounding forty thousand up to the next power of two is always strictly under twice the original digit count!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "So base-hundred packing literally saves a full doubling step on the transform size!",
                    },
                ],
            },
            {
                "question": "Could converting the giant decimal strings back and forth ever slow the solver down?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Not at all! Reading two digits at a time into a bundle and formatting each bundle back into two characters touches every digit strictly once — pure straight-line work that finishes far faster than the transforms.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Like zipping and unzipping a jacket — effortless compared to the sprint in between.",
                    },
                ],
            },
            {
                "question": "How does this compare to Python's built-in giant-integer multiplier?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "excited",
                        "text": "Python's built-in engine is already heavily tuned in C, yet a clean base-hundred bit-reversal-free transform in Rust still finishes almost three times faster on forty-thousand-digit numbers!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Twenty milliseconds for an eighty-thousand-digit exact answer — try doing THAT on scratch paper!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof sums the work and storage of all four pipeline phases: $O(D)$ base-100 packing and decimal formatting, $O(D \log D)$ length-$M$ NTT convolution ($M < 2D$), and $O(D)$ carry propagation, showing the NTT dominates at $O(D \log D)$ 64-bit word operations and $O(D)$ memory."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Parsing $D_A, D_B \leq D$ decimal characters from right to left into pairs $(10 d_{\mathrm{hi}} + d_{\mathrm{lo}})$ and converting final base-100 limbs back into decimal digits touch each digit once in $O(D)$ operations."
                ),
                "why_needed": (
                    r"Confirming that decimal I/O conversion is linear ensures base conversion never degrades the $O(D \log D)$ bound."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Packing pairs of decimal digits going in and unpacking them coming out only reads each character once!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Clean linear bookkeeping on both ends of the tunnel.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Since $L = L_A + L_B - 1 \leq D$, the power-of-two transform size satisfies $M = 2^{\lceil \log_2 L \rceil} < 2D$. "
                    r"Running two forward DIF-NTTs, $M$ modular multiplications, and one inverse DIT-INTT over $\mathbb{F}_p$ executes $O(M \log M) = O(D \log D)$ native 64-bit word operations."
                ),
                "why_needed": (
                    r"This bounds the dominant computational stage and explicitly counts word operations rather than abstract field operations."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Two forward sweeps, one straight-line product pass, and one reverse sweep do all the heavy lifting using fast native machine words!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That single transform phase sets the overall speed of the entire multiplier.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"By Theorem 2, carry normalization visits $L$ limbs plus at most $4$ tail limbs ($L + O(1) = O(D)$), doing one addition, one modulo-100, and one integer division by $100$ per limb in $O(D)$ time."
                ),
                "why_needed": (
                    r"Verifying carry propagation stays strictly linear confirms it adds negligible overhead after the NTT."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "One single broom sweep across the bundles — plus at most four tail jars — finishes all the carrying in linear time!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No backtracking, no second pass needed.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Allocating the two length-$M$ NTT buffers and the output limb array uses $O(M) = O(D)$ 64-bit words of memory, completing both the $O(D \log D)$ time and $O(D)$ space bounds."
                ),
                "why_needed": (
                    r"Confirming $O(D)$ space verifies the solver stays well within tight memory limits even at $D = 40{,}000$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Linear memory and nearly linear speed — a massive leap over grade-school quadratic multiplication.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "From over a billion digit products down to under twenty milliseconds in Rust!",
                    },
                ],
            },
        ],
    },
    "FH19-L1": {
        "deep_explanation": (
            r"In causal online self-convolution, every index $i$ must absorb the contribution $f_k g_{i-k}$ from every strictly earlier index $k < i$ — yet $f_k$ itself is not known until all indices before $k$ finish! "
            r"CDQ divide-and-conquer resolves this chicken-and-egg dependency by splitting $[0, N)$ recursively into a binary tree of intervals $[\ell, r)$ with midpoints $m = \lfloor (\ell + r)/2 \rfloor$ and transferring contributions strictly from left halves $[\ell, m)$ to right halves $[m, r)$. "
            r"Lemma 1 guarantees the structural perfection of this decomposition: every causal pair $(k, i)$ with $0 \leq k < i < N$ crosses the midpoint of **exactly one** internal tree node! "
            r"That uniqueness guarantees that running one left-to-right batch convolution at every internal node counts every dependency $f_k g_{i-k}$ once — never missed and never double-counted."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Picture building a row of dominoes left to right where every new domino gets pushed by ALL the dominoes placed before it! If we split the table in half over and over and only pass pushes from left halves to right halves, how do we know no push gets skipped or counted twice?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Think of a tournament bracket where every domino starts in the same giant room at the top! Follow two dominoes — an earlier one and a later one — down the splitting tree: there is ONE exact doorway where they finally separate, the earlier one turning left and the later one turning right!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Above that doorway, they were still packed in the same room together! Below that doorway, they live in totally separate wings of the building and never share a room again!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "That single parting doorway is the whole structural anchor of divide-and-conquer convolution: every earlier-to-later link gets fired across that exact dividing line once and only once.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why can two dominoes NEVER separate across two different midpoints in the tree?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Because the bracket splits into completely separate, non-overlapping rooms! The instant dominoes split into left and right rooms at one level, every smaller room underneath stays strictly inside either the left wing or the right wing — so no smaller room can ever contain both of them again!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Once they walk through different doors, their sub-rooms never touch again!",
                    },
                ],
            },
            {
                "question": "How do we know every earlier-and-later pair eventually DOES split somewhere?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because the splitting keeps going all the way down until every single room holds just ONE domino! Two different dominoes start together in the big lobby and end up in separate solo rooms, so they HAD to part ways at some deepest shared room along the journey!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "And since the earlier one always has the smaller seat number, at the moment they part it MUST go left while the later one goes right!",
                    },
                ],
            },
            {
                "question": "Does this still work cleanly when the table length is not a neat power of two?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Completely! Whether a room splits evenly into four and four or unevenly into three and four, the two halves are still strictly disjoint and cover every seat — so every pair still has one unique parting doorway!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "No padding required for the tree itself — any interval length works seamlessly!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof locates the deepest internal node $[\ell, r)$ in the binary recursion tree $\mathcal{T}$ containing both $k$ and $i$ to establish existence (since $k < i$ forces $k$ into the left child and $i$ into the right child). "
            r"Uniqueness follows immediately from the laminar (nested-or-disjoint) geometry of recursion-tree intervals: any second interval containing both indices would strictly nest inside one child of the other, contradicting that both split $k$ and $i$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because $0 \leq k < i < N$, the root $[0, N)$ contains both $k$ and $i$, whereas every leaf of $\mathcal{T}$ has length $1$ and contains at most one index. "
                    r"Hence the finite set of tree nodes containing $\{k, i\}$ has a unique deepest (minimum-length) member $[\ell, r)$, which must be an internal node with $r - \ell \geq 2$."
                ),
                "why_needed": (
                    r"Finding the deepest common ancestor containing both indices pinpoints the exact candidate splitting node."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Both dominoes start in the big main room, and at the bottom every solo room holds only one — so there has to be a smallest shared room!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right — the last room where they are still together before splitting apart.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"The internal node $[\ell, r)$ partitions into two disjoint children $[\ell, m)$ and $[m, r)$ where $m = \lfloor (\ell + r)/2 \rfloor$. "
                    r"By minimality of $[\ell, r)$, neither child contains both $k$ and $i$; since every element of $[\ell, m)$ is strictly smaller than every element of $[m, r)$ and $k < i$, we must have $\ell \leq k < m \leq i < r$, proving existence."
                ),
                "why_needed": (
                    r"This proves $k$ lands strictly on the left side and $i$ strictly on the right side of the midpoint $m$, matching the causal transfer direction."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Because neither half holds both of them and the earlier index is smaller, it HAS to take the left branch while the later index takes the right branch!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Existence is locked in — every causal dependency gets bridged at least once.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Suppose another node $[\ell', r') \in \mathcal{T}$ also satisfies $\ell' \leq k < m' \leq i < r'$. "
                    r"In a binary partition tree, any two intervals are either disjoint or nested; since both contain $\{k, i\}$, they overlap and must be nested — either equal, or one strictly contained inside the other."
                ),
                "why_needed": (
                    r"Using the nested-or-disjoint property of recursion-tree intervals sets up an immediate contradiction if two distinct splitting nodes existed."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Two rooms in a splitting tree can never partly overlap — if both contain our pair, one room has to sit completely inside the other!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Unless they are literally the exact same room!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Without loss of generality, suppose $[\ell', r') \subsetneq [\ell, r)$ strictly. "
                    r"Then $[\ell', r')$ lies wholly inside one child of $[\ell, r)$ — either $[\ell', r') \subseteq [\ell, m)$ or $[\ell', r') \subseteq [m, r)$ — which contradicts $\ell \leq k < m \leq i < r$ since $\{k, i\} \subseteq [\ell', r')$. "
                    r"Therefore $[\ell', r') = [\ell, r)$, proving uniqueness."
                ),
                "why_needed": (
                    r"Proving uniqueness ensures no causal product $f_k g_{i-k}$ can ever be double-counted across multiple levels of the recursion tree."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "A smaller nested room would trap both indices inside just one side of the bigger room — impossible when the bigger room splits them apart!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "So every earlier-to-later link belongs to ONE unique splitting node — zero misses, zero duplicates!",
                    },
                ],
            },
        ],
    },
    "FH19-T1": {
        "deep_explanation": (
            r"Knowing from Lemma 1 that every causal dependency $(k, i)$ crosses a unique midpoint is only half the battle — we also must guarantee **causal timing**, meaning $f_k$ is already 100% finalized before its batch convolution pushes $f_k g_{i-k}$ forward into $f_i$! "
            r"Theorem 1 proves that an **in-order** (Left, Mid, Right) traversal of the CDQ recursion tree satisfies both exactness and strict causal ordering simultaneously. "
            r"First, recursing on the left half $[\ell, m)$ finalizes every $f_k$ for $k \in [\ell, m)$; second, a single fast NTT convolves that finalized left block against $g[0..r-\ell)$ and adds the exact midpoint-crossing sums into the right half $[m, r)$; finally, recursing on $[m, r)$ resolves all internal dependencies inside the right half. "
            r"By structural induction on interval length $r - \ell$, every single entry $f_i$ exits with its exact recurrence value."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "In normal divide-and-conquer, you usually solve the left side and right side first, then merge them at the end. Why does this solver pause RIGHT IN THE MIDDLE between the left half and the right half?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Because the right half CANNOT even get started until it hears from the left half! Think of building a bridge span by span: finish the entire left bank first, ship all of its combined weight onto the right piers in one fast wave, and ONLY THEN start finishing the right bank!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "focused",
                "text": "That left-then-bridge-then-right order is pure brilliance! By the time we ever visit a single slot on its own at the bottom of the tree, every single earlier slot to its left has already delivered its exact finished contribution!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Every domino finishes before it ever pushes a single later domino, and the fast wave transfer bundles thousands of individual pushes into one quick sweep.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the left-to-right bridge pass NOT need to touch anything inside the left half again?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Because time only flows forward here! Earlier dominoes push later dominoes, never the other way around. So the instant the left recursive call returns, every single value in the left half is completely carved in stone.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "No backward echoes — once the left half finishes, it is ready to broadcast to the right half!",
                    },
                ],
            },
            {
                "question": "Why is this middle-transfer trick useful even when the recurrence has nonlinear twists?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Because when you finally hit a solo leaf at the bottom of the tree, that value has received EVERY past sum — so right at that leaf you can divide by its index, square it, apply a messy nonlinear rule, whatever you want, before it ever gets used to push future entries!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "awe",
                        "text": "That is why this divide-and-conquer bridge works on wild nonlinear recurrences where simple power-series formulas get completely stuck!",
                    },
                ],
            },
            {
                "question": "What happens to the leftover terms outside the right half after the middle wave convolution?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "We simply ignore them! Only the slice corresponding to seats inside the right half matches valid left-to-right jumps — the front and back margins of the product are harmless leftovers we never add into the table.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "Just scoop out the exact middle window that bridges left to right and toss the scraps!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof proceeds by structural induction on interval length $r - \ell$ with a clean pre/post-condition invariant: if every $i \in [\ell, r)$ enters holding all contributions from indices $k < \ell$, it exits holding its finalized exact value $f_i$. "
            r"Phase 1 finalizes the left half, Phase 2 adds $\sum_{k=\ell}^{m-1} f_k g_{i-k}$ via NTT to prepare the exact entry invariant for the right half, and Phase 3 finalizes the right half."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"State the inductive contract for $\mathrm{Cdq}(\ell, r)$ on interval length $r - \ell$: if upon entry every $i \in [\ell, r)$ stores $f_i^{\mathrm{ext}} = \mathbf{1}[i=0] + \sum_{k=0}^{\ell-1} f_k g_{i-k} \pmod{p}$, then upon exit every $i \in [\ell, r)$ stores its exact final value $f_i = \mathbf{1}[i=0] + \sum_{k=0}^{i-1} f_k g_{i-k} \pmod{p}$."
                ),
                "why_needed": (
                    r"Formulating an explicit entry-to-exit contract turns recursive correctness across nested subintervals into a crisp induction on $r - \ell$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So every sub-room promises: hand me seats that already heard from everyone to my left, and I will return every seat inside completely finished?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exact contract! At the very top room nobody sits to the left, so our initial setup already obeys the promise.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Base case $r - \ell = 1$: for the single index $i = \ell$, the entry value $f_\ell^{\mathrm{ext}} = \mathbf{1}[\ell=0] + \sum_{k=0}^{\ell-1} f_k g_{\ell-k}$ is already the exact final value $f_\ell$. "
                    r"For $r - \ell > 1$, the left child $[\ell, m)$ shares the exact same left boundary $\ell$, so it immediately inherits the entry invariant and Phase 1 ($\mathrm{Cdq}(\ell, m)$) finalizes all $f_k$ for $k \in [\ell, m)$ by induction."
                ),
                "why_needed": (
                    r"This proves the base case and verifies that every left-half value $f_k$ is completely finalized before Phase 2 reads it."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "At a solo room there is nothing left to do — it is already done! And for any bigger room, the left half starts with the exact same left neighbors, so recursing left finishes every left seat cleanly!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Now the left half is frozen and ready to send its batch transfer.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"In Phase 2, form $A(x) = \sum_{u=0}^{m-\ell-1} f_{\ell+u} x^u$ and $B(x) = \sum_{v=0}^{r-\ell-1} g_v x^v$ and multiply via NTT. "
                    r"For every $i \in [m, r)$, extracting $[x^{i-\ell}](A(x)B(x))$ yields $\sum_{u=0}^{m-\ell-1} f_{\ell+u} g_{i-\ell-u} = \sum_{k=\ell}^{m-1} f_k g_{i-k}$ (since $k = \ell + u$ satisfies $1 \leq i - k \leq r - \ell - 1$, covering every valid jump from $[\ell, m)$ into $[m, r)$)."
                ),
                "why_needed": (
                    r"Checking the exact coefficient index $i - \ell$ verifies that the polynomial product transfers every left-to-right pair $(k, i)$ with the exact shift $g_{i-k}$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Multiplying the finished left block against the jump weights drops the exact sum of every left-to-right push right into the matching right-hand slots!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "One fast wave multiply replaces an entire rectangle of individual additions!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Adding Phase 2's sum $\sum_{k=\ell}^{m-1} f_k g_{i-k}$ onto the entry value $\sum_{k=0}^{\ell-1} f_k g_{i-k}$ updates every $i \in [m, r)$ to $\sum_{k=0}^{m-1} f_k g_{i-k} \pmod{p}$. "
                    r"This satisfies the exact entry invariant for the right child $[m, r)$, so Phase 3 ($\mathrm{Cdq}(m, r)$) finalizes $f[m..r)$ by induction — and by Lemma 1, every causal pair $(k, i)$ is accumulated once in strict causal order."
                ),
                "why_needed": (
                    r"Confirming the right child receives its exact entry invariant closes the induction and proves $\mathrm{Cdq}(0, N)$ outputs the exact sequence $f_0, \ldots, f_{N-1}$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Now every seat in the right half has heard from everyone to its left — both from before the room and from the left half — so recursing right finishes the whole room!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Inductive proof complete: every causal push lands right on time, once and only once!",
                    },
                ],
            },
        ],
    },
    "FH19-T2": {
        "deep_explanation": (
            r"While direct causal DP multiplies $\Theta(N^2)$ pairs, Theorem 2 pins down the exact asymptotic runtime of general in-order CDQ + NTT: $\Theta(N \log^2 N)$ field operations and $O(N)$ memory. "
            r"At any recursion node of length $L$, Phase 2 multiplies a left block of length $\lfloor L/2 \rfloor$ by a kernel block of length $L$ using a single NTT of size $\Theta(L)$, costing $\Theta(L \log L)$. "
            r"Summing across all intervals at any single depth of the recursion tree adds up to $\Theta(N \log N)$ work per level, and because there are $\Theta(\log N)$ levels in the binary tree, the total satisfies $T(N) = 2 T(N/2) + \Theta(N \log N) = \Theta(N \log^2 N)$ by extended Case 2 of the Master Theorem. "
            r"Meanwhile, reusing shared scratch NTT buffers across recursive calls keeps memory strictly linear at $O(N)$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Earlier, Newton doubling barely cost more than a single fast wave blend because the rounds shrank so quickly. Why does this divide-and-conquer tree take an extra round of work for every floor of the bracket?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Look at every floor of the tournament bracket! On the top floor you run one giant wave blend across the whole table. On the second floor you run TWO half-sized wave blends! On the third floor you run FOUR quarter-sized wave blends — every single floor does roughly the same total work!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "focused",
                "text": "Exactly! Instead of the smaller floors fading away like Newton doubling, splitting into BOTH halves means all fourteen floors pull their full weight — so you pay fourteen floors times one fast wave sweep per floor!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "Even with that second small logarithmic factor, it still demolishes brute-force checking on huge inputs — and because we finish the left side before touching the right side, we only need one modest set of reusable scratch tables.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does every level of the splitting tree cost roughly the same amount of work?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "When you cut the room size in half, you get TWICE as many rooms on the next floor! Two times half is still one whole row, four times a quarter is still one whole row — so all the rooms across any single floor add up to one full-width fast wave sweep!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Aha! That is the exact difference from doubling — here you visit BOTH halves, not just one!",
                    },
                ],
            },
            {
                "question": "How does memory stay linear when there are fourteen levels of recursion stacked up?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "You never need the middle-transfer scratch space while you are inside the left or right recursive calls! You borrow the scratch arrays strictly during the bridge step, add the result into the main output array, and hand the exact same scratch space straight back for the next call!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Just one shared workbench passed from room to room — zero stacked-up memory bloat!",
                    },
                ],
            },
            {
                "question": "In real code, do we really recurse all the way down to rooms of size one?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "amused",
                        "text": "Great practical point! Once a room shrinks down to thirty-two or sixty-four seats, direct nested loops in tiny processor registers actually beat firing up a tiny wave transform — so real solvers switch to a direct loop at the bottom leaves for an extra speed boost!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "Use the big machinery for big rooms and plain quick loops for tiny rooms — smart!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof evaluates the per-node NTT length $2^{\lceil \log_2(3L/2) \rceil} = \Theta(L)$ to establish the divide-and-conquer recurrence $T(N) = 2 T(N/2) + \Theta(N \log N)$. "
            r"Applying extended Case 2 of the Master Theorem yields $T(N) = \Theta(N \log^2 N)$, while non-overlapping buffer lifetimes keep auxiliary space $O(N)$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"At an internal node $[\ell, r)$ of length $L = r - \ell$, Phase 2 multiplies $A(x)$ of length $m - \ell = \lfloor L/2 \rfloor$ by $B(x)$ of length $L$. "
                    r"Their linear product has length $\lfloor L/2 \rfloor + L - 1 \leq \frac{3}{2} L$."
                ),
                "why_needed": (
                    r"Pinning down the exact input polynomial lengths determines the minimum alias-free NTT size needed at each node."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "During the bridge step, we multiply half the room's finished answers by the whole room's jump weights!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "So the product is at most one and a half times the room width.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Rounding $\frac{3}{2} L$ up to the next power of two chooses transform length $M_L = 2^{\lceil \log_2(3L/2) \rceil} < 3L = \Theta(L)$. "
                    r"Running the NTT convolution of length $M_L$ therefore executes $\Theta(L \log L)$ field operations."
                ),
                "why_needed": (
                    r"This bounds the non-recursive work $f(L)$ performed at each divide-and-conquer node."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Rounding one-and-a-half room widths up to a power of two stays snugly under triple the room width, so one fast transform handles the bridge!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That gives us the exact cost per node to plug straight into the recurrence.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $\mathrm{Cdq}(\ell, r)$ recursively invokes two balanced subproblems of size $\approx N/2$ plus $\Theta(N \log N)$ Phase-2 work at the root, total time obeys $T(N) = 2 T(N/2) + \Theta(N \log N)$."
                ),
                "why_needed": (
                    r"Expressing total cost as a standard Master-Theorem recurrence isolates the exact interplay between branching factor $2$ and per-level NTT work."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Two half-sized sub-problems plus one full-width wave blend right in the middle!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Now we just solve that classic splitting formula.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"In the extended Master Theorem with $a = 2, b = 2$, the critical exponent is $N^{\log_2 2} = N$ and the driving cost is $f(N) = \Theta(N \log^1 N)$ ($k = 1$). "
                    r"Extended Case 2 immediately gives $T(N) = \Theta(N \log^{k+1} N) = \Theta(N \log^2 N)$, and reusing shared length-$O(N)$ scratch buffers (since Phase 2 never overlaps with child calls) keeps memory $O(N)$."
                ),
                "why_needed": (
                    r"This delivers the tight $\Theta(N \log^2 N)$ time and $O(N)$ space bounds for general causal CDQ + NTT."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Because the splitting count balances the shrinking room size exactly, each level matches the last and multiplies the cost by the tree height!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Still lightning-fast for general nonlinear causal recurrences — and linear memory to boot!",
                    },
                ],
            },
        ],
    },
    "FH19-C1": {
        "deep_explanation": (
            r"While general nonlinear causal recurrences genuinely need Theorem 2's $\Theta(N \log^2 N)$ CDQ + NTT engine, Corollary 1 spots a dramatic algebraic shortcut for FH19's purely linear recurrence $f_0 = 1$, $f_i \equiv \sum_{j=1}^i f_{i-j} g_j \pmod{p}$. "
            r"Packaging the sequences into formal power series $F(x)$ and $G(x)$ (with $g_0 = 0$) collapses the entire causal recurrence into one crisp algebraic equation: $F(x)(1 - G(x)) \equiv 1 \pmod{x^N}$! "
            r"Because $1 - G(0) = 1 \neq 0$, FH04's Theorems 1–3 guarantee that $F(x) \equiv (1 - G(x))^{-1} \pmod{x^N}$ exists uniquely and can be computed via middle-product Newton–Raphson doubling in $O(N \log N)$ time — shaving off an entire logarithmic factor! "
            r"Exploiting this generating-function collapse lets the Rust solver crush $N = 16{,}384$ in just $17.53\ \mathrm{ms}$ ($11.50\times$ faster than Python 3)."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait a minute — we just built that gorgeous divide-and-conquer bridge for domino chains, and now you are telling me we can skip all fourteen floors of the tree and finish even faster?!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "YES! Whenever the domino rule is completely straight and linear — no sneaky squaring or dividing inside the chain — the entire forward-echoing puzzle collapses into ONE single power-series inverse!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "triumphant",
                "text": "Just put a one at the front, flip the signs of all the jump weights behind it, and hand that sequence to our fast doubling inverter! Every single echo pops out at once without paying for fourteen floors of divide-and-conquer!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "It is a classic lesson in algorithm design: the divide-and-conquer bridge handles any wild nonlinear rule cleanly, and whenever a problem turns out to be purely linear, spotting the hidden power-series inverse cuts out all those extra bracket floors overnight.",
            },
        ],
        "interactive_qa": [
            {
                "question": "How does a self-referencing chain suddenly turn into an ordinary inverse problem?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "The chain says each new number equals the blend of past numbers with the jump weights — which is literally saying our answer sequence equals one plus the answer sequence blended with the jump weights! Pull that blend to the left side, factor out our answer, and you are staring straight at an exact reciprocal equation!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Like turning a riddle that keeps referring to itself into one clean algebra line — solve for the unknown and you are done!",
                    },
                ],
            },
            {
                "question": "Why does the first jump weight being zero guarantee the inverse always exists?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "Because subtracting zero from one leaves a rock-solid one sitting on the doorstep! And remember our unit rule: as long as the doorstep number is nonzero, the unique inverse is guaranteed to exist — you do not even have to divide by anything on step one!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "amused",
                        "text": "Doorstep equals one, so the opening inverse entry is literally one right out of the gate!",
                    },
                ],
            },
            {
                "question": "When do we STILL need the divide-and-conquer tree instead of this inverse shortcut?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "thoughtful",
                        "text": "The instant a puzzle tweaks each finished entry along the way — like squaring a value, taking a maximum, or applying a custom weight that depends on the index — the tidy algebraic factorization breaks, and the divide-and-conquer tree rides straight back to the rescue!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "So both tools earn their keep: doubling inverse for linear chains, divide-and-conquer bridge for nonlinear ones!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof checks every coefficient $[x^i](F(x)(1 - G(x)))$ for $0 \leq i < N$: degree $0$ forces $f_0 = 1$, while degrees $1 \leq i < N$ match the exact causal recurrence $f_i - \sum_{j=1}^i f_{i-j} g_j \equiv 0 \pmod{p}$. "
            r"Since $1 - G(0) = 1 \neq 0$, invoking FH04's Newton–Raphson inversion computes $F(x) \equiv (1 - G(x))^{-1} \pmod{x^N}$ in $O(N \log N)$ time."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because $G(x) = \sum_{j=1}^{N-1} g_j x^j$ has constant term $g_0 = 0$, the polynomial $1 - G(x)$ has constant term $1$. "
                    r"Extracting degree $0$ of $F(x)(1 - G(x))$ therefore gives $[x^0](F(x)(1 - G(x))) = f_0 \cdot 1 = f_0$, which equals $1$ if and only if $f_0 = 1$."
                ),
                "why_needed": (
                    r"Matching the constant term verifies that the polynomial identity enforces the exact base condition $f_0 = 1$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "The very first slot just multiplies our starting answer by one and sets it equal to one!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Base case locked in automatically — zero special handling needed.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For every $1 \leq i < N$, expanding $[x^i](F(x)(1 - G(x))) = [x^i]F(x) - [x^i](F(x)G(x))$ yields $f_i - \sum_{j=1}^i f_{i-j} g_j$ (since $g_0 = 0$ omits $j = 0$). "
                    r"Setting this congruent to $0 \pmod{p}$ is therefore algebraically identical to the causal recurrence $f_i \equiv \sum_{j=1}^i f_{i-j} g_j \pmod{p}$."
                ),
                "why_needed": (
                    r"Showing coefficient-by-coefficient equivalence proves that solving $F(x)(1 - G(x)) \equiv 1 \pmod{x^N}$ reproduces the exact same sequence as CDQ."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Every single later coefficient says: take the new entry, subtract the sum of all earlier pushes, and require zero!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Literally the exact causal domino rule rewritten on one single line.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Since $(1 - G)(0) = 1 \not\equiv 0 \pmod{p}$, FH04 Theorem 1 guarantees that $1 - G(x)$ is a unit in $\mathbb{F}_p[[x]]/(x^N)$ with a unique degree-$< N$ multiplicative inverse $(1 - G(x))^{-1} \bmod x^N$."
                ),
                "why_needed": (
                    r"Confirming invertibility guarantees we can legally divide by $1 - G(x)$ modulo $x^N$ and recover the unique solution $F(x)$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Because the opening constant is a crisp one, our unit theorem guarantees one unique inverse exists!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No edge cases, no division-by-zero traps!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Applying FH04 Theorems 2 and 3 computes $F(x) \equiv (1 - G(x))^{-1} \pmod{x^N}$ via middle-product Newton–Raphson doubling and DIF/DIT NTT in $O(N \log N)$ time and $O(N)$ memory, eliminating the second $\log N$ factor of general CDQ."
                ),
                "why_needed": (
                    r"This delivers the $O(N \log N)$ speedup and explains why the verified Rust solver peaks at $17.53\ \mathrm{ms}$ for $N = 16{,}384$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Hand that flipped sequence straight to Newton doubling, and the entire recurrence solves in geometric-series time!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Eleven and a half times faster than Python and under eighteen milliseconds at sixteen thousand terms!",
                    },
                ],
            },
        ],
    },
    "XH18-T1": {
        "deep_explanation": (
            r"Textbook polynomial long division subtracts shifted multiples of the divisor $B(x)$ from the highest degree downward one coefficient at a time, taking $O(NM)$ operations — tens of millions of steps when $N, M \approx 16{,}000$. "
            r"Why can't we just invert $B(x)$ modulo $x^L$ directly? Because in $A(x) = Q(x)B(x) + R(x)$, the unknown remainder $R(x)$ sits right down in the low degrees $0, \ldots, m - 1$ where it contaminates every low-order coefficient! "
            r"Theorem 1 performs a breathtaking mirror trick: reverse the coefficient lists of $A, B, Q, R$ using the reciprocal map $P_d^R(x) = x^d P(x^{-1})$. "
            r"Flipping high and low degrees pushes the unknown remainder $R_{m-1}^R(x)$ up into multiples of $x^{n - m + 1} = x^L$, so reducing modulo $x^L$ annihilates the remainder completely and isolates $Q_{n-m}^R(x) \equiv A_n^R(x)(B_m^R(x))^{-1} \pmod{x^L}$!"
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Grade-school long division chips off one digit at a time from the big end because that annoying leftover remainder sits down at the small end cluttering everything up! How do you ever compute the whole quotient all at once?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Flip the entire equation backwards like reading a grocery receipt from the bottom line up! Suddenly the big leading terms sit at the very front, and that pesky unknown remainder gets shoved all the way to the far tail past the cliff!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "triumphant",
                "text": "Once the remainder is shoved past the cliff, chopping the tail off cleanly erases the unknown remainder completely! What stays behind is a pure clean product, so multiplying by the fast power-series inverse of the flipped divisor hands back the flipped quotient in one shot!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "Then just flip those quotient entries back around right-side up — zero one-by-one long-division subtraction loops anywhere!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does flipping the divisor guarantee its inverse ALWAYS exists?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "When you flip a polynomial backwards, its highest leading number moves straight into the opening doorstep slot! Because a valid divisor cannot have a zero leading term, the flipped doorstep is guaranteed nonzero — unlocking our power-series inverse automatically!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Oh! Leading term nonzero becomes doorstep nonzero — everything clicks together like puzzle pieces!",
                    },
                ],
            },
            {
                "question": "What if the dividend or quotient happens to have some trailing zeros at the top?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "The reversal trick still works without a hiccup! Using the fixed formal lengths keeps every single term aligned at the exact right offset — any missing top terms simply turn into harmless leading zeros after flipping!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Think of keeping the receipt paper the exact same length even if the bottom line happens to be blank — nothing slips out of alignment!",
                    },
                ],
            },
            {
                "question": "Why doesn't chopping off the tail lose any part of the quotient?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because the quotient has an exact known length — just the gap between the two input sizes plus one! The cutoff cliff sits right AFTER the very last quotient entry and right BEFORE the very first remainder entry — surgical precision!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Like slicing a cake right on the seam between the frosting and the plate — you keep every crumb of the quotient and leave the whole remainder behind!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof substitutes $x \mapsto x^{-1}$ into $A = QB + R$ inside the Laurent ring $\mathbb{F}_p[x, x^{-1}]$ and multiplies by $x^n$ to rewrite the identity in terms of reciprocal polynomials. "
            r"Because the reversed remainder carries a factor of $x^{n - m + 1} = x^L$, reducing modulo $x^L$ kills it identically, and since $B_m^R(0) = b_m \neq 0$, multiplying by $(B_m^R)^{-1} \bmod x^L$ recovers $Q_{n-m}^R$ and hence $Q$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Replacing $x$ by $x^{-1}$ in $A(x) = Q(x)B(x) + R(x)$ within $\mathbb{F}_p[x, x^{-1}]$ and multiplying both sides by $x^n$ gives "
                    r"$x^n A(x^{-1}) = (x^{n-m} Q(x^{-1}))(x^m B(x^{-1})) + x^{n-m+1}(x^{m-1} R(x^{-1}))$, grouping powers cleanly to match each polynomial's formal degree bound."
                ),
                "why_needed": (
                    r"Splitting $x^n = x^{n-m} \cdot x^m$ on the product and $x^n = x^{n-m+1} \cdot x^{m-1}$ on the remainder exposes the exact shift factor $x^{n-m+1}$ in front of the reversed remainder."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Substituting the reciprocal and multiplying through flips every polynomial's order from back to front!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "And look at the leftover power sitting in front of the remainder — it pushes the whole remainder way past the quotient's length!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"By Definition 2, $x^d P(x^{-1}) = P_d^R(x)$ holds for every polynomial with $\deg P \leq d$ (even if $p_d = 0$, since leading zeros simply become constant-end zeros). "
                    r"Thus Step 1 becomes the exact polynomial equation $A_n^R(x) = Q_{n-m}^R(x) B_m^R(x) + x^{n-m+1} R_{m-1}^R(x)$ in $\mathbb{F}_p[x]$."
                ),
                "why_needed": (
                    r"Translating into formal $d$-reversals confirms the identity stays valid across all degree-bounded inputs without special-casing leading zeros."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Notice we don't even have to worry about negative powers anymore — everything is back to crisp regular polynomials!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And the reversed remainder sits locked behind that high power shift.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Let $L = n - m + 1$. Reducing Step 2 modulo $x^L$ kills the entire term $x^L R_{m-1}^R(x) \equiv 0 \pmod{x^L}$, leaving $A_n^R(x) \equiv Q_{n-m}^R(x) B_m^R(x) \pmod{x^L}$ — completely free of the unknown remainder $R$."
                ),
                "why_needed": (
                    r"Eliminating $R$ decouples quotient computation from remainder computation, reducing division to a single power-series congruence."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Chop right at the quotient's length and POOF — the unknown remainder evaporates into thin air!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Now only the known flipped dividend, known flipped divisor, and our mystery flipped quotient remain!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because the divisor has exact degree $m$, $B_m^R(0) = b_m \neq 0 \pmod{p}$, so $(B_m^R(x))^{-1} \bmod x^L$ exists uniquely by FH04 Theorem 1. "
                    r"Multiplying gives $Q_{n-m}^R(x) \equiv A_n^R(x) (B_m^R(x))^{-1} \pmod{x^L}$; since $\deg Q_{n-m}^R \leq n - m = L - 1$, all $L$ coefficients are preserved without truncation, and reversing them recovers $Q(x)$ identically."
                ),
                "why_needed": (
                    r"This delivers the explicit $O(L \log L)$ quotient formula via reciprocal inversion and NTT multiplication."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Invert the flipped divisor, multiply by the flipped dividend, keep the quotient's exact number of entries, and flip them back — exact quotient delivered!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Zero long-division loops, pure fast power-series machinery!",
                    },
                ],
            },
        ],
    },
    "XH18-T2": {
        "deep_explanation": (
            r"Once Theorem 1 produces the exact quotient $Q(x)$, the obvious way to find the remainder $R(x) = A(x) - Q(x)B(x)$ multiplies the full degree-$(n-m)$ polynomial $Q(x)$ by the full degree-$m$ polynomial $B(x)$ using an NTT of length $\geq N$ — even when the divisor is small! "
            r"Theorem 2 proves a huge structural bonus: because $Q$ came from the reciprocal congruence modulo $x^{n-m+1}$, every single coefficient of $A(x) - Q(x)B(x)$ at degree $m$ and above **automatically cancels to zero**! "
            r"Consequently, you never need to compute the upper degrees of $Q(x)B(x)$ at all! Truncating both $Q$ and $B$ to their bottom $m$ coefficients and running a single smaller NTT strictly modulo $x^m$ recovers every coefficient of $R(x)$ identically. "
            r"When $M \ll N$, this truncated remainder formula shrinks the final multiplication dramatically while preserving exact Euclidean uniqueness."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Now that we have the exact quotient in hand, don't we still have to multiply the entire quotient by the entire divisor and subtract from the dividend just to read off the small leftover remainder?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Why waste time recalculating the top half of the giant receipt when we ALREADY KNOW every single top line cancels straight to zero?! Throw away everything above the divisor's size and ONLY multiply the tiny bottom ends!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "That saves massive work whenever the divisor is small compared to the dividend! You don't even have to compute a single big upper entry — they are mathematically guaranteed to wipe each other out!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Subtract that compact bottom product from the bottom end of the dividend, and the one and only true remainder drops right into your lap.",
            },
        ],
        "interactive_qa": [
            {
                "question": "How do we know for sure that all the upper terms really cancel out to zero without checking them?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Because in Theorem 1, we literally chose the flipped quotient so that the flipped difference started with a long streak of zeros at the front! When you flip a polynomial with a long streak of zeros at the front back around, all those zeros move straight to the TOP end — leaving strictly low-degree terms below the divisor!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Front zeros flipped backwards become top zeros! That is why every single high term vanishes automatically!",
                    },
                ],
            },
            {
                "question": "Wait — if we throw away the higher parts of the quotient before multiplying, won't they affect the small end of the product?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Never! Multiplying any term past the divisor's size by anything else can only land past the divisor's size! Since we only ever read the tiny slots below the divisor's size, trimming everything higher changes NOTHING in the small end!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "amused",
                        "text": "High powers only ever push upward, never downward — so the small end is 100% blind to what we trimmed!",
                    },
                ],
            },
            {
                "question": "Could there ever be a second valid quotient-and-remainder pair for the same division?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Impossible! If two pairs both worked, subtracting them would say the difference of the two remainders is a multiple of the divisor — yet the remainder difference is strictly shorter than the divisor, so the ONLY multiple that small is zero!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Zero difference in remainders forces zero difference in quotients — one unique pair, guaranteed!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof reverses the modular congruence $A_n^R - Q_{n-m}^R B_m^R \equiv 0 \pmod{x^{n-m+1}}$ back into standard degree order to prove $\deg(A - QB) \leq m - 1 < m$ automatically. "
            r"Because all coefficients at degree $\geq m$ vanish identically, $R(x) = R(x) \bmod x^m$ can be computed strictly modulo $x^m$, and standard degree comparison establishes Euclidean uniqueness in $\mathbb{F}_p[x]$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"By Theorem 1's construction, $Q_{n-m}^R(x) B_m^R(x) \equiv A_n^R(x) \pmod{x^{n-m+1}}$, so their difference $D(x) = A_n^R(x) - Q_{n-m}^R(x) B_m^R(x)$ has all coefficients of $x^0, \ldots, x^{n-m}$ equal to $0$ and satisfies $\deg D \leq n$."
                ),
                "why_needed": (
                    r"Identifying that $D(x)$ is divisible by $x^{n-m+1}$ captures the exact vanishing condition from Theorem 1 before reversing back."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "In the flipped world, the whole front chunk of the difference already equals zero by design!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly — every single slot up through the quotient's length vanished cleanly.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Factoring out $x^{n-m+1}$ writes $D(x) = x^{n-m+1} S(x)$ for a polynomial $S(x) \in \mathbb{F}_p[x]$ whose degree satisfies $\deg S = \deg D - (n - m + 1) \leq n - (n - m + 1) = m - 1$."
                ),
                "why_needed": (
                    r"Pulling out $x^{n-m+1}$ reveals that the leftover polynomial $S(x)$ has degree strictly less than $m$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Strip away that long run of front zeros and what is left fits strictly under the divisor's size!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Now watch what happens when we flip that equation back right-side up.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Applying the inverse reversal $x^n (\cdot)(x^{-1})$ to $D(x) = A_n^R(x) - Q_{n-m}^R(x) B_m^R(x) = x^{n-m+1} S(x)$ recovers "
                    r"$R(x) = A(x) - Q(x)B(x) = x^n (x^{-(n-m+1)} S(x^{-1})) = x^{m-1} S(x^{-1})$. "
                    r"Since $\deg S \leq m - 1$, $x^{m-1} S(x^{-1})$ is a polynomial of degree at most $m - 1 < m$ automatically."
                ),
                "why_needed": (
                    r"This proves $R(x) = A(x) - Q(x)B(x)$ automatically obeys the Euclidean remainder degree condition $\deg R < \deg B$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Flip it back right-side up and EVERY term from the divisor's degree upward vanishes without a trace!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "We didn't have to force the top terms to zero — reversing Theorem 1 made it happen automatically!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Since $[x^k]R(x) = 0$ for every $k \geq m$, $R(x)$ equals its own truncation modulo $x^m$: $R(x) = (A(x) - (Q(x)B(x) \bmod x^m)) \bmod x^m$. "
                    r"Finally, if $QB + R = Q'B + R'$ with $\deg R, \deg R' < m$, then $(Q - Q')B = R' - R$; if $Q \neq Q'$, the left side has degree $\geq m$ while the right has degree $< m$, contradiction — so $Q = Q'$ and $R = R'$ uniquely."
                ),
                "why_needed": (
                    r"This justifies computing only the small length-$m$ truncated product $Q B \bmod x^m$ and certifies uniqueness of $(Q, R)$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Because everything past the divisor's size disappears on its own, multiplying only the short low ends gives the one and only exact remainder!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Half the work saved on the remainder step, with rock-solid mathematical uniqueness!",
                    },
                ],
            },
        ],
    },
    "XH18-T3": {
        "deep_explanation": (
            r"Theorem 3 combines the reciprocal quotient solver of Theorem 1 with the truncated remainder shortcut of Theorem 2 to deliver the sharp split complexity $O(L \log L + M \log M) \subseteq O(N \log N)$ and $O(N)$ memory. "
            r"Crucially, notice how the work cleanly splits between the quotient size $L = N - M + 1$ and the divisor size $M$: computing $Q$ costs only $O(L \log L)$ (super fast when $M$ is close to $N$, making $L$ tiny!), while computing $R$ via the truncated modulo-$x^m$ product costs only $O(M \log M)$ (super fast when $M$ is tiny compared to $N$!). "
            r"Because $L + M = N + 1$, the two halves always balance out strictly within $O(N \log N)$ across every possible $(N, M)$ aspect ratio. "
            r"Pairing this split truncation with bit-reversal-free radix-4 NTTs cuts verified Rust runtime at $N = 16{,}384, M = 8{,}192$ to an astonishing $10.75\ \mathrm{ms}$ ($13.65\times$ faster than Python 3)."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Okay, suppose I divide a sixteen-thousand-term polynomial by a tiny five-term divisor — or by a giant fifteen-thousand-term divisor! Does this solver stay fast in BOTH extreme shapes?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "YES — it adapts like a champ in both directions! When the divisor is almost as big as the dividend, the quotient is tiny so the inversion finishes in a snap! When the divisor is tiny, the truncated remainder product is tiny so THAT half finishes in a snap!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "triumphant",
                "text": "Because the quotient length plus the divisor length ALWAYS equals the dividend length plus one, you never pay full double price on both halves at once! Together they always sit snugly inside one single fast-transform budget!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "Textbook division on sixteen thousand over eight thousand takes sixty-seven million multiplications, while our split reciprocal solver with radix-four transforms breezes through in under eleven milliseconds.",
            },
        ],
        "interactive_qa": [
            {
                "question": "What happens in the extreme case where the divisor is nearly the exact same size as the dividend?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "Say you divide a sixteen-thousand-term polynomial by a fifteen-thousand-nine-hundred-term divisor! The quotient only has a hundred terms, so the Newton inversion runs on tiny length-one-hundred arrays in microseconds, and one clean remainder multiply wraps everything up!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Why invert sixteen thousand terms when you only need a hundred terms of the quotient?!",
                    },
                ],
            },
            {
                "question": "And what if the divisor is tiny, like length ten, inside a massive dividend?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Then the quotient takes almost the full length, while Theorem 2's remainder shortcut shrinks the final product down to tiny length-ten arrays! You never run an oversized full-length multiply for a tiny ten-term remainder.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Every phase only ever sizes itself to the exact output it actually needs!",
                    },
                ],
            },
            {
                "question": "Why did the Rust solver pull more than thirteen times ahead of Python here?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "excited",
                        "text": "Polynomial division chains together Newton doubling, reciprocal multiplication, and truncated remainder multiplication — tons of tight modular butterfly loops! Compiled native sixty-four-bit machine code with radix-four butterflies flies through those loops with zero interpreter overhead!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "Ten point seven five milliseconds for full exact polynomial division at sixteen thousand terms — pure speed!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof accounts for each stage independently: $O(N)$ coefficient reversal, $O(L \log L)$ Newton inversion and product for $Q$, and $O(M \log M)$ truncated NTT product for $R$. "
            r"Since $L + M = N + 1$, combining both bounds immediately gives $O(L \log L + M \log M) \subseteq O(N \log N)$ time and $O(N)$ auxiliary memory."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Reversing the input arrays $A[0..N-1]$ and $B[0..M-1]$ (and later reversing the length-$L$ quotient $Q_{n-m}^R$ back to $Q$) performs one linear pass costing $O(N + M + L) = O(N)$ operations."
                ),
                "why_needed": (
                    r"Confirming array reversal is linear ensures the reciprocal coordinate transform adds negligible overhead."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Flipping the lists backwards at the start and flipping the quotient right-side up at the end just walks straight down the arrays once!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Virtually free compared to the transforms.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"By FH04 Theorem 3, computing $(B_m^R)^{-1} \bmod x^L$ via middle-product Newton–Raphson doubling takes $O(L \log L)$ operations. "
                    r"Multiplying $A_n^R \bmod x^L$ by $(B_m^R)^{-1} \bmod x^L$ via one length-$2^{\lceil \log_2(2L) \rceil}$ NTT takes another $O(L \log L)$ operations, delivering $Q(x)$ in $O(L \log L)$ total time."
                ),
                "why_needed": (
                    r"This bounds the entire quotient pipeline strictly in terms of the quotient length $L = N - M + 1$, independent of how large $M$ may be."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Both the Newton inverse and the quotient multiply scale purely with the quotient's length!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That means a short quotient finishes almost instantaneously even on huge inputs.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"By Theorem 2, computing $R(x)$ only requires $Q(x)B(x) \bmod x^m$ where $m = M - 1$. "
                    r"Truncating both $Q$ and $B$ to their first $m$ coefficients uses a single NTT of length $2^{\lceil \log_2(2m) \rceil} < 4M$, running in $O(M \log M)$ time plus $O(M)$ subtraction from $A \bmod x^m$."
                ),
                "why_needed": (
                    r"This shows the remainder phase scales strictly with the divisor length $M$ rather than the full dividend length $N$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "And the remainder step scales purely with the divisor's length thanks to our modulo truncation!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Each half only pays for the exact piece it builds!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $L = N - M + 1$ implies $L + M = N + 1$ and $\log L, \log M \leq \log N$, summing Steps 1–3 gives $O(N + L \log L + M \log M) = O(L \log L + M \log M) \subseteq O(N \log N)$ field operations, while reusing length-$O(N)$ transform buffers keeps memory $O(N)$."
                ),
                "why_needed": (
                    r"Combining the split bounds proves worst-case $O(N \log N)$ time and $O(N)$ space across every valid pair $(N, M)$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Add quotient length plus divisor length and you always get the dividend length plus one — so the combined cost stays tightly bounded inside one clean fast-transform budget!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Sixty-seven million grade-school products crushed down to ten point seven five milliseconds in Rust!",
                    },
                ],
            },
        ],
    },
}
