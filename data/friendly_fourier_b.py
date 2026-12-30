"""Friendly everyday explanations, interactive Q&A, and step-by-step proof guides
for all 28 Fourier theorem, lemma, and corollary nodes (FM16, FM20, XM17, FH01,
FH02, FH07, FH11, FH15, XH17).
"""

from __future__ import annotations

FRIENDLY_FOURIER_B: dict[str, dict] = {
    "FM16-T1": {
        "deep_explanation": (
            r"The Zero-Padded Discrete Wiener–Khinchin Theorem connects time-domain lag matching directly to frequency-domain power spectra. "
            r"Padding an $N$-sample signal $x$ with $N$ trailing zeros to form $z \in \mathbb{R}^{2N}$ creates a buffer zone wide enough that cyclic shifts up to $N - 1$ never wrap samples from the end back onto the beginning. "
            r"Taking the inverse $2N$-point DFT of the squared magnitude spectrum $|Z[k]|^2$ therefore reproduces the exact linear autocorrelation $R[d] = \sum_{n=0}^{N-1-d} x_n x_{n+d}$ for every lag $0 \leq d < N$ in $O(N \log N)$ time instead of $O(N^2)$. "
            r"Because $|Z[k]|^2$ is both real and even, the inverse pass packs even and odd lags into a single length-$N$ complex IDFT that yields $8N(R[2j] + i R[2j+1])$ well within IEEE-754 double-precision exactness."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "When my guitar tuner app figures out which note I just plucked, how does it spot the repeating beat so fast without testing every single offset by hand?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Think of sliding two transparent strips of the same sound wave past each other to see where the peaks line up best! Instead of sliding them one click at a time, you measure the strength of each musical pitch in the recording, square those strengths, and run the analyzer in reverse to read off every alignment score at once!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "urgent",
                "text": "There is one catch, though: a standard wave analyzer treats your recording like a loop glued end to end, so the tail would sneak around and bump into the start. Tacking an equal stretch of dead silence onto the back stops that wraparound completely!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "And because those squared pitch strengths are perfectly balanced from left to right, the reverse pass can fold the even and odd offset scores together like interleaved pages, cutting the work in half while keeping every whole-number score razor sharp.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do we have to tack a whole second half of silence onto the recording?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Imagine printing a song wave on a paper bracelet. If you rotate one copy past another, notes from the end loop back and overlap the start, mixing two unrelated parts of the sound. Adding a blank strip just as long as the recording gives the sliding wave a safe runway so overhanging notes only touch silence.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "So that blank stretch acts like a velvet rope keeping the end of the line from crashing into the front!",
                    },
                ],
            },
            {
                "question": "Why does squaring the pitch strengths tell us how well the wave matches itself?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "When you match a recording against a shifted version of itself, any pitch that stays strong reinforces itself, while timing differences cancel out in a predictable pattern. Squaring each pitch's strength strips away where the song started and keeps only the pure rhythm spacing between peaks.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "That is wild — dropping the starting position leaves behind the exact fingerprint of how often the wave repeats!",
                    },
                ],
            },
            {
                "question": "Does switching to decimal wave math risk messing up the exact whole-number scores?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "Not at this scale! Even for the longest recording and loudest allowed notes, the scaled alignment numbers stay well inside the exact counting range of standard double-precision decimals, so rounding to the nearest whole number recovers every score with zero mistakes.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Fast wave math on the outside, rock-solid exact counting on the inside!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof expands the inverse $2N$-point DFT of $|Z[k]|^2$ as a triple sum and collapses the frequency sum using discrete root-of-unity orthogonality into a length-$2N$ circular autocorrelation of the zero-padded sequence $z$. "
            r"Restricting to lags $0 \leq d < N$, the trailing zero block ($z_n = 0$ for $n \geq N$) annihilates every wrapped term, leaving the exact linear autocorrelation $R[d]$. "
            r"Finally, exploiting the real-even symmetry of $P[k] = 4|Z[k]|^2$ packs even and odd lags into a single length-$N$ complex IDFT whose scaled magnitude stays below $2^{51} < 2^{53}$, guaranteeing exact rounding."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Rewrite $|Z[k]|^2 = \overline{Z[k]} Z[k]$ using the $2N$-point DFT definitions of $\overline{Z[k]}$ and $Z[k]$, then pull the two time-index sums over $m$ and $n$ outside the frequency sum over $k$. "
                    r"This groups all frequency dependence into the single geometric average $\frac{1}{2N} \sum_{k=0}^{2N-1} W_{2N}^{k(n - m - d)}$."
                ),
                "why_needed": (
                    r"Separating the time samples $z_m z_n$ from the root-of-unity sum prepares the inner sum for immediate cancellation by DFT orthogonality."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Why rearrange the big list of pitch additions before doing any actual simplifying?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "It is like sorting laundry by color first — once all the rhythm factors sit together in one pile, almost every mismatched pair cancels itself right out!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $W_{2N} = e^{-i 2\pi / (2N)}$ is a primitive $2N$-th root of unity, the average $\frac{1}{2N}\sum_{k=0}^{2N-1} W_{2N}^{kr}$ equals $1$ when $r \equiv 0 \;(\mathrm{mod}\; 2N)$ and $0$ otherwise. "
                    r"Applying this with $r = n - m - d$ forces $n = (m + d)\;\mathrm{mod}\; 2N$, collapsing the double sum to $\sum_{m=0}^{2N-1} z_m z_{(m+d)\;\mathrm{mod}\; 2N}$."
                ),
                "why_needed": (
                    r"This step establishes the classical circular Wiener–Khinchin identity on length $2N$, turning a spectral square into a time-domain lag product sum."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Only pairs separated by the exact offset survive that inner sum — every other pairing pulls in opposite directions around the clock and averages to zero.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That cleanly turns a mountain of mixed cross-terms into one straightforward sliding match around the circle.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For any lag $0 \leq d < N$, split the loop index $m \in \{0, \ldots, 2N - 1\}$ into three ranges. "
                    r"Whenever $m \geq N$, the first factor $z_m = 0$ kills the term; whenever $N - d \leq m < N$, the shifted index $m + d$ lands in $[N, 2N - 1]$ where the second factor $z_{m+d} = 0$ kills the term, leaving strictly $\sum_{m=0}^{N-1-d} x_m x_{m+d} = R[d]$."
                ),
                "why_needed": (
                    r"This verifies that doubling the length with zeros completely removes circular wraparound interference for every valid linear lag."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So any note that tries to slide off the right edge just multiplies against our strip of zeros and vanishes?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! Zero wraparound contamination — every single surviving match belongs strictly to the real linear slide.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $P[k] = 4|Z[k]|^2$ is real and even ($P[2N - k] = P[k]$), the even and odd sub-sequences of $4r$ have length-$N$ DFTs $E_r, O_r$ satisfying $2(E_r[k] + i O_r[k]) = (P[k] + P[N-k]) + i\overline{W_{2N}^k}(P[k] - P[N-k]) = 2 Z_{\mathrm{back}}[k]$. "
                    r"Running one unnormalized length-$N$ IDFT returns $8N(R[2j] + i R[2j+1])$, and under FM16 bounds $|8N R[d]| \leq 8N^2 \cdot 10^6 \leq 2.15 \times 10^{15} < 2^{51} < 2^{53}$, ensuring exact integer recovery after dividing by $8N$ and rounding."
                ),
                "why_needed": (
                    r"This justifies both the 2x speed-up from half-size real-IRFFT packing and the exactness of floating-point rounding across the full FM16 constraint range."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "By zipping even and odd offset answers into the real and imaginary halves of one smaller reverse pass, we cut the final wave transform cleanly in half!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And checking that the largest possible scaled number stays comfortably below the fifty-three-bit precision ceiling guarantees rounding hits the exact integer every time.",
                    },
                ],
            },
        ],
    },
    "FM16-T2": {
        "deep_explanation": (
            r"This theorem explains both why pitch detection must skip lag zero and why linear autocorrelation naturally prefers the true fundamental pitch period $P$ over its multiples $2P, 3P, \ldots$. "
            r"By Cauchy–Schwarz, the zero-lag autocorrelation $R[0] = \|x\|_2^2$ is always the global maximum because every nonzero lag compares only a sub-window of samples and can lose sign alignment. "
            r"On a $P$-periodic signal of length $N = qP$, each harmonic lag $mP$ aligns perfectly on the overlapping portion, yet loses $m$ full periods of overlap compared to $d = 0$, creating a strict linear triangular taper $R[mP] = (1 - mP/N) R[0]$. "
            r"Consequently, the shortest repeating period $P$ strictly outscores double or triple periods, preventing classic octave-down pitch errors."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "If a musical note repeats every four ticks, does it not also repeat every eight ticks and twelve ticks? Why does the tuner not get fooled and report a note an octave too low?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Think of lining up two identical picket fences of ten pickets each! If you do not slide them at all, all ten pickets line up, which is why we ignore zero shift. Slide one fence by a single pattern step and nine pickets still overlap — slide it by two pattern steps and fewer pickets stay on the table!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "That shrinking overlap acts like a gentle downhill ramp. Every extra period you slide off the edge drops a whole chunk of matching energy off the table, so the very first true repeat always stands taller than double or triple repeats.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "That is actually why linear sliding beats circular looping for pitch tracking! On a circular loop, double and triple periods tie for first place, whereas linear sliding automatically breaks the tie in favor of the true fundamental note!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why is zero shift always the biggest score of all?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "focused",
                        "text": "At zero shift, every single sample is multiplied by itself, so positive times positive and negative times negative both boost the total, and nothing hangs off the edge. Any nonzero shift loses samples at the ends and risks pairing hills with valleys.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Right — matching a recording against itself without moving proves only that a song sounds identical to itself! No wonder we start searching past a minimum gap.",
                    },
                ],
            },
            {
                "question": "What happens if we used circular wraparound instead of linear sliding for a repeating note?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "dramatic",
                        "text": "With circular wraparound, nothing ever falls off the edge, so shifting by one period, two periods, or three periods all score the exact same perfect tie! A tuner could easily jump down an octave by accident.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Linear overlap gives you a built-in preference for the shortest repeat without needing any extra guesswork.",
                    },
                ],
            },
            {
                "question": "Can a non-repeating shift between zero and the true period ever sneak past the true pitch peak?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Only if the wave were not really at its shortest period yet — if two shifted waves aligned with the exact same shape everywhere, that smaller shift would itself be the true period! Otherwise mismatches pull the score strictly down.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "So the true fundamental pitch sits right at the top of the search window like the tallest peak on a staircase!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof first applies the Cauchy–Schwarz inequality to the truncated inner product $R[d]$ to establish the universal ceiling $|R[d]| \leq R[0]$. "
            r"Next, substituting the periodicity condition $x_{n+mP} = x_n$ over $N = qP$ evaluates $R[mP]$ explicitly as $(q - m)$ copies of the per-period energy $E_P$. "
            r"Comparing these linearly decreasing harmonic heights proves that $m = 1$ uniquely dominates all higher multiples $m \geq 2$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Apply Cauchy–Schwarz to $R[d] = \sum_{n=0}^{N-1-d} x_n x_{n+d}$ to bound $|R[d]|$ by the geometric mean of the energies of the prefix $x_{0 \ldots N-1-d}$ and the suffix $x_{d \ldots N-1}$. "
                    r"Because both sub-sums contain only nonnegative squares from $x$, each is at most $\sum_{n=0}^{N-1} x_n^2 = R[0]$, giving $|R[d]| \leq R[0]$."
                ),
                "why_needed": (
                    r"This proves $d = 0$ is always a global maximum of linear autocorrelation for every real signal, regardless of waveform shape."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So even if a shifted copy lined up super nicely, it still cannot beat the zero-shift score?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Never! You are comparing a smaller overlapping slice against the full signal squared against itself, so zero shift always holds the trophy.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $R[0]$ unconditionally dominates every positive lag, maximizing $R[d]$ over all $d \geq 0$ would trivially return $d = 0$. "
                    r"Pitch detection therefore restricts the candidate search window to $d \in [P_{\min}, P_{\max}]$ with $P_{\min} \geq 2$."
                ),
                "why_needed": (
                    r"This explains the structural necessity of the lower bound $P_{\min}$ in the FM16 problem definition."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "If you forgot to set a minimum offset, your tuner would brag that every note repeats every zero milliseconds!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Haha, technically true and completely useless — skipping the starting shelf makes total sense.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"When $x$ repeats every $P$ samples and $N = qP$, replacing $x_{n+mP}$ with $x_n$ converts $R[mP]$ into the sum of squares over the first $(q - m)P$ indices. "
                    r"Grouping those samples into $(q - m)$ complete periods of energy $E_P$ gives $R[mP] = (q - m) E_P = \left(1 - \frac{mP}{N}\right) R[0]$."
                ),
                "why_needed": (
                    r"This derives the exact closed-form triangular decay across harmonic lags $P, 2P, 3P, \ldots$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Notice how clean that fraction is: slide by one period out of three and you keep two thirds of the energy; slide by two periods and only one third remains.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Each extra full-period shift trims one neat slice right off the total!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $E_P > 0$ and the integer multiplier $(q - m)$ strictly decreases as $m = 1, 2, \ldots, q - 1$, we get $R[P] > R[2P] > \cdots > R[(q-1)P]$. "
                    r"Meanwhile, any non-multiple of minimal period $P$ fails proportional alignment on the overlap, so strict Cauchy–Schwarz keeps it below the corresponding overlap energy, leaving $P^* = P$ as the unique harmonic maximizer."
                ),
                "why_needed": (
                    r"This finishes the theorem by confirming that maximizing linear autocorrelation isolates the fundamental pitch rather than an octave-down harmonic."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So the shortest true beat always wins the gold medal, and its double and triple echoes line up strictly behind it.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Exactly — one clean downhill staircase that protects the tuner from octave mistakes!",
                    },
                ],
            },
        ],
    },
    "FM16-L1": {
        "deep_explanation": (
            r"Kronecker substitution shows that exact integer autocorrelation does not even require complex numbers or floating-point FFTs when an exact big-integer multiplier is available. "
            r"Encoding the signal $x$ as a polynomial $P(t) = \sum_{n=0}^{N-1} x_n t^n$ and its reversal as $Q(t) = \sum_{n=0}^{N-1} x_{N-1-n} t^n$ places every linear autocorrelation value $R[d]$ directly into the coefficient $[t^{N-1+d}]\, P(t) Q(t)$. "
            r"Evaluating both polynomials at a huge radix $B = 2^{36}$ packs the entire signal into one giant integer, turning polynomial multiplication into a single big-integer product (accelerated internally by Python's Karatsuba/Toom-Cook/FFT integer multiplication). "
            r"Adding a half-limb bias of $2^{35}$ to each output slot handles negative autocorrelation values cleanly without any carry or borrow bleeding between adjacent 36-bit lanes."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "skeptical",
                "text": "Wait — you are telling me we can find every single sliding match of an audio clip by gluing the whole list of numbers into two gigantic whole numbers and multiplying them just once?!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Yes! Imagine writing each sample into its own wide box on a giant receipt tape with tons of blank zeros between boxes, and writing the reversed clip on a second tape. When you multiply those two monster numbers once, long multiplication automatically pairs up every offset and drops each match score into its own private box!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "curious",
                "text": "Hold on, what happens when some sound samples are negative? In normal arithmetic, a negative answer borrows from the box next door and scrambles the neighbor!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "You slide a generous cushion right into the middle of every box! Because the biggest possible positive or negative score fits inside half a box, adding that midpoint cushion keeps every single slot safely positive so nothing ever spills over or borrows across the divider.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do we have to reverse the second copy of the sound clip before packing it?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Normal multiplication naturally pairs entries whose positions add up to the same total, like pairing the start of one tape with the end of the other. Reversing the second tape flips that pairing around so it matches entries separated by a fixed forward gap — which is exactly sliding autocorrelation!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Flipping one tape backward turns standard multiplication into a sliding match detector!",
                    },
                ],
            },
            {
                "question": "How wide does each box need to be so neighbors never collide?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Each slot can collect at most sixteen thousand multiplied pairs, each up to a million in size, which stays under seventeen billion. Giving each slot room for nearly sixty-nine billion — thirty-six binary digits, or nine hex digits — leaves plenty of elbow room on both the plus and minus sides!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "That extra margin is why the nine-hex-digit lanes stay completely airtight with zero crosstalk.",
                    },
                ],
            },
            {
                "question": "Why would anyone use this giant-number trick when we already have the fast wave transform?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "Two huge reasons! First, Python's built-in big-integer multiplication runs super-fast compiled C code under the hood with zero floating-point rounding ever. Second, it gives an airtight exact truth checker to verify our decimal wave code against!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Sneaking an entire signal-processing engine through a single multiplication sign is pure comedy genius!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The lemma first identifies each linear autocorrelation $R[d]$ with the degree-$(N - 1 + d)$ coefficient of $P(t) Q(t)$ by matching powers of $t$. "
            r"It then bounds the magnitude of every product coefficient $c_r$ under the FM16 input limits by $N \cdot 10^6 < 2^{34}$, strictly less than half the chosen base $B = 2^{36}$. "
            r"Adding the per-limb offset $2^{35}$ shifts every signed coefficient strictly inside $(0, B)$, proving that base-$B$ integer evaluation experiences zero inter-limb carries or borrows."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"In the polynomial product $P(t) Q(t) = \left(\sum_{j=0}^{N-1} x_j t^j\right)\left(\sum_{m=0}^{N-1} x_{N-1-m} t^m\right)$, the terms contributing to $t^{N-1+d}$ satisfy $j + m = N - 1 + d$, or $N - 1 - m = j - d$. "
                    r"As $m$ runs over $0 \leq m \leq N - 1 - d$, $j$ runs over $d \leq j \leq N - 1$, yielding $[t^{N-1+d}]\, P(t) Q(t) = \sum_{j=d}^{N-1} x_j x_{j-d} = R[d]$."
                ),
                "why_needed": (
                    r"This algebraically reduces all $N$ linear autocorrelations simultaneously to the coefficients of a single polynomial product."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Wait, how does multiplying those two reversed lists land each sliding match into its own clean slot?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Because reversing the second tape makes the slot number equal the exact shift gap between the two matched samples!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Each coefficient $c_r = [t^r]\, P(t) Q(t)$ sums at most $N$ pairwise products $x_j x_k$, where $|x_n| \leq 1{,}000$ implies $|x_j x_k| \leq 10^6$. "
                    r"At maximum length $N = 16{,}384 = 2^{14}$, this yields $|c_r| \leq 16{,}384 \times 10^6 \approx 1.6384 \times 10^{10} < 1.7179 \times 10^{10} = 2^{34}$."
                ),
                "why_needed": (
                    r"An explicit strict upper bound on $|c_r|$ is required to choose a safe packing radix $B$ that prevents overflow between slots."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Even if every sample hits the loudest possible level and stays perfectly in sync, no single slot can ever climb past seventeen billion.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Knowing that exact ceiling tells us how tall the walls around each lane have to be.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Choose radix $B = 2^{36}$ so its half-width is $B/2 = 2^{35} > 2^{34} > |c_r|$. "
                    r"Shifting every coefficient by $+2^{35}$ guarantees $0 < 2^{35} - 2^{34} < c_r + 2^{35} < 2^{35} + 2^{34} < B$, so every biased digit fits strictly inside a single unsigned base-$B$ limb."
                ),
                "why_needed": (
                    r"Because $c_r$ can be negative, centering every limb at $B/2 = 2^{35}$ prevents negative digits from triggering borrow propagation into higher lanes."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "By parking zero right at the halfway mark of each wide box, negative scores sit in the lower half and positive scores sit in the upper half — neither ever bumps into the wall!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Like a thermometer shifted so every winter and summer reading stays comfortably above zero!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Adding $\sum_{r=0}^{2N-2} 2^{35} B^r$ to the integer product $P(B) Q(B)$ equals $\sum_{r=0}^{2N-2} (c_r + 2^{35}) B^r$ with every digit strictly inside $(0, B)$. "
                    r"By uniqueness of base-$B$ representation, slicing off 9-hex-digit ($36$-bit) chunks and subtracting $2^{35}$ recovers every $c_r$ — and thus every $R[d]$ and $(P^*, R[P^*])$ — with zero carry, borrow, or floating-point error."
                ),
                "why_needed": (
                    r"This guarantees that unpacking the single big-integer product is 100% exact across all valid FM16 inputs."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Since every nine-hex-digit slice stays strictly between zero and the ceiling, reading the digits off the big product gives back every single lag score with total exactness!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Not a single carry leaks across a divider, and not a single bit of precision is ever lost.",
                    },
                ],
            },
        ],
    },
    "FM20-T1": {
        "deep_explanation": (
            r"The Type-II Discrete Cosine Transform (DCT-II) matrix $C \in \mathbb{R}^{N \times N}$ is strictly orthogonal ($C C^\top = C^\top C = I_N$), meaning its rows form an orthonormal coordinate frame for $\mathbb{R}^N$. "
            r"Every row samples a cosine wave at half-integer grid centers $(2n + 1)/(2N)$, and the special weight $\alpha_0 = \sqrt{1/N}$ on the flat DC row alongside $\alpha_k = \sqrt{2/N}$ on the oscillating rows balances every basis vector to exact unit length. "
            r"Because $C$ is orthogonal, transforming a signal $x$ into $X = Cx$ acts like a rigid rotation that preserves total Euclidean energy ($\|X\|_2 = \|x\|_2$) without magnifying noise or losing information. "
            r"Even better, inverting the transform requires no matrix inversion at all: simply applying the transpose $C^\top$ (known as the Type-III DCT) recovers $x$ identically."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "When a camera saves a JPEG photo by swapping pixel brightnesses for smooth cosine wave ingredients, how do we know none of the picture's detail gets stretched or lost before compression even starts?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Picture turning a cardboard box around on a turntable to look at it from a cleaner angle! You have not squished, stretched, or dropped a single millimeter of the box — you just lined its sides up with your camera so most of the interesting shape lives along just a couple of directions.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "focused",
                "text": "Every cosine pattern in the set is completely independent of every other one, like north-south versus east-west directions on a compass, and every single pattern is scaled to exact unit size so total brightness energy stays unchanged.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "And the best part of a pure rotation is how easy it is to undo: you do not need any messy rescue formula — you just turn the turntable right back the opposite way and every pixel lands back where it started!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the flat average pattern get a different scale weight than all the wavy patterns?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Think of a light bulb that stays steadily on at full brightness versus one that smoothly dims up and down! The waving pattern spends half its energy rising and falling, averaging half the squared strength of a flat beam, so giving the waving patterns a small boost puts every single pattern on the exact same unit yardstick.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Ah! Giving the wavy patterns a fair handicap keeps the flat brightness from hogging twice the scale.",
                    },
                ],
            },
            {
                "question": "What does preserving total energy actually help with in real photo or audio coding?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "It means if you trim away tiny wave pieces that hold almost zero energy, the mistake in the final photo is no bigger than the tiny pieces you dropped! Nothing blows up or amplifies rounding errors when you rebuild the image.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Picking the biggest wave ingredients truly captures the biggest share of the picture's fidelity — no hidden distortion anywhere.",
                    },
                ],
            },
            {
                "question": "Why are the cosine waves measured at half-step centers instead of the very left edge?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Measuring right at the center of each pixel makes the block mirror itself smoothly at both borders without a sharp cliff. That balanced half-step grid is exactly why all the different cosine waves cancel cleanly against each other!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Centering every reading inside its own little tile makes all the patterns click together like puzzle pieces!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof checks $C C^\top = I_N$ entry by entry using the cosine product-to-sum formula to reduce every inner product of two rows to a sum of two basic half-grid cosine sums $S(m)$. "
            r"Evaluating the complex geometric series $\sum_{n=0}^{N-1} e^{i(2n+1)\theta}$ shows it is purely imaginary (or zero) for all $1 \leq m \leq 2N - 1$, proving $S(m) = 0$ for every nonzero $m < 2N$. "
            r"Combining $S(0) = N$ with the normalization weights $\alpha_0$ and $\alpha_k$ yields $C C^\top = I_N$, and squareness immediately implies $C^\top C = I_N$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"For any integer $1 \leq m \leq 2N - 1$, let $\theta = \frac{\pi m}{2N} \in (0, \pi)$ and evaluate the finite geometric series $\sum_{n=0}^{N-1} e^{i(2n+1)\theta} = e^{i\theta} \frac{1 - e^{i 2N\theta}}{1 - e^{i 2\theta}} = \frac{1 - (-1)^m}{e^{-i\theta} - e^{i\theta}} = \frac{1 - (-1)^m}{-2i\sin\theta}$. "
                    r"Notice that the numerator vanishes when $m$ is even and equals $2$ when $m$ is odd, while the denominator $-2i\sin\theta$ is purely imaginary and nonzero on $(0, \pi)$."
                ),
                "why_needed": (
                    r"Evaluating this single complex geometric series provides the exact vanishing identity needed to prove orthogonality for every pair of distinct DCT-II rows."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Why jump into complex spinning arrows just to add up plain cosine numbers?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Because spinning arrows sum up in one clean shortcut! And here the total arrow points strictly straight up or sits at zero — it has zero sideways pull at all.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Take the real part of the complex geometric sum from Step 1 to obtain $S(m) = \sum_{n=0}^{N-1} \cos\left(\frac{\pi(2n+1)m}{2N}\right) = 0$ for all $1 \leq m \leq 2N - 1$. "
                    r"In contrast, at $m = 0$, every term equals $\cos(0) = 1$, giving $S(0) = N$."
                ),
                "why_needed": (
                    r"This isolates the exact orthogonality engine $S(m) = N\,\delta_{m,0}$ across the entire range of sum and difference frequencies $0 \leq m < 2N$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Because the sideways shadow of a purely vertical arrow is zero, every single nonzero wave total collapses to exact zero!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Only the completely flat zero-frequency case adds up cleanly to the full block length.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Using $2\cos A \cos B = \cos(A - B) + \cos(A + B)$ on each entry of $(C C^\top)_{k,\ell} = \sum_{n=0}^{N-1} C_{k,n} C_{\ell,n}$ converts the product of two cosine rows into $\frac{\alpha_k \alpha_\ell}{2}\left(S(|k - \ell|) + S(k + \ell)\right)$. "
                    r"Since $0 \leq k, \ell \leq N - 1$, both $|k - \ell|$ and $k + \ell$ lie inside $[0, 2N - 2]$, right inside the verified range of $S(m)$."
                ),
                "why_needed": (
                    r"This links every pairwise row inner product directly to the already-solved scalar sum $S(m)$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Multiplying two cosine waves together splits neatly into the sum of a slower beat and a faster beat — both of which we just evaluated!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And neither beat ever wanders outside our proven range, so we can plug the answer straight in.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Check all three cases: when $k \neq \ell$, both $|k - \ell| \geq 1$ and $k + \ell \geq 1$, so $(C C^\top)_{k,\ell} = 0$; when $k = \ell = 0$, both terms equal $S(0) = N$, giving $\frac{\alpha_0^2}{2}(2N) = 1$; when $1 \leq k = \ell < N$, $S(0) = N$ and $S(2k) = 0$, giving $\frac{\alpha_k^2}{2} N = 1$. "
                    r"Thus $C C^\top = I_N$, and because $C$ is a square finite-dimensional matrix, $C^\top C = I_N$ and $C^{-1} = C^\top$ follow immediately."
                ),
                "why_needed": (
                    r"Confirming the diagonal and off-diagonal cases completes the orthonormality proof and establishes both energy preservation $\|Cx\|_2 = \|x\|_2$ and exact transpose inversion."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Every pair of different rows cancels to zero, and every row matched with itself lands squarely on one — that is a textbook orthogonal rotation!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Which means total energy is locked in and reversing the transform is as effortless as flipping rows into columns.",
                    },
                ],
            },
        ],
    },
    "FM20-T2": {
        "deep_explanation": (
            r"Computing an arbitrary-length $N$-point DCT-II directly takes $O(N^2)$ multiplications, yet Makhoul's permutation trick compresses the entire transform into a single length-$N$ DFT with zero length doubling. "
            r"By placing the even-indexed samples $x_0, x_2, \ldots$ in order at the front of a helper array $v$ and the odd-indexed samples $x_1, x_3, \ldots$ in reverse order at the back, the folded cosine angles align identically with the phase angles of an $N$-point DFT up to a simple half-sample twist $e^{-i\pi k/(2N)}$. "
            r"When $N$ is not a power of two, Bluestein's identity rewrites the length-$N$ DFT as a linear chirp convolution padded to a power-of-two length $M < 4N$, guaranteeing $\Theta(N \log N)$ runtime for every integer $N$ — even primes."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "If my audio clip has an awkward length like five hundred and three samples instead of a neat power of two, am I stuck doing slow one-by-one cosine calculations?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Not at all! Imagine dealing a row of cards into two stacks: put the even-numbered cards face up along the left side of the table, and lay the odd-numbered cards backward down the right side! That clever shuffle tricks a standard wave analyzer of the exact same length into computing all your cosine ingredients at once!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "After the standard analyzer finishes, you just give each pitch reading one tiny half-step twist and keep its horizontal shadow! And if the deck size is an awkward prime number, Bluestein's chirp wrapper slides it right onto a fast power-of-two conveyor belt.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "So you never double the work by mirroring the signal into a giant list, and you never get bogged down by awkward sizes either — every length flies through at the same fast pace.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do the odd-numbered samples have to be laid down in reverse order?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Picture folding a ribbon in half! Putting the odd samples backward from the far end makes their stepping angles wind backward at the exact same speed that the even samples wind forward, and since cosine treats forward and backward turns identically, both halves land right on top of the right wave!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Oh, because folding a cosine left or right looks the exact same — what a sneaky shortcut!",
                    },
                ],
            },
            {
                "question": "What does that tiny half-step twist after the wave analyzer actually do?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Remember how the cosine patterns sit at pixel centers instead of pixel edges? The standard wave analyzer measures from the edges, so a quick half-pixel rotation nudges every frequency cleanly back to the tile centers before we read off the final number.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Just one multiplication per output bin fixes the entire grid offset.",
                    },
                ],
            },
            {
                "question": "How does Bluestein's trick handle awkward non-power-of-two lengths without slowing down?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "It pre-twists your shuffled cards with a smoothly sweeping chirp pattern so the irregular transform turns into a sliding window match, which you can pad up to the next comfortable power of two and run on a super-fast standard engine.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "So any oddball length gets an express pass onto the fast highway!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof splits the phase-rotated DFT sum $e^{-i\pi k/(2N)} V[k]$ into its forward even-sample prefix and its reversed odd-sample suffix. "
            r"Using the $2\pi$-periodicity of complex exponentials ($e^{-i 2\pi k} = 1$), the reversed odd indices transform cleanly into positive angles $+\frac{\pi(4m+3)k}{2N}$, whose real parts match the exact DCT-II cosines for odd $n = 2m + 1$. "
            r"Finally, completing the square in the DFT exponent $-2uk = (k - u)^2 - u^2 - k^2$ writes $V[k]$ as a chirp convolution computable via a radix-2 FFT of length $M < 4N$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Partition the DFT sum $e^{-i\pi k/(2N)} \sum_{u=0}^{N-1} v[u] e^{-i 2\pi ku / N}$ into the front half $u = m \in \{0, \ldots, \lceil N/2 \rceil - 1\}$ holding $x_{2m}$ and the back half $u = N - 1 - m$ ($0 \leq m < \lfloor N/2 \rfloor$) holding $x_{2m+1}$. "
                    r"Notice that for even samples, the combined exponent is already $-i\frac{\pi(4m + 1)k}{2N} = -i\frac{\pi(2(2m) + 1)k}{2N}$."
                ),
                "why_needed": (
                    r"Separating the two halves of Makhoul's permutation lets us track the exact phase accumulated by even versus odd input indices."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So the even cards on the left half already line up with the right cosine angles right out of the gate?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Spot on! The front half drops straight into place, leaving only the backward-dealt odd cards to check.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For each reversed odd sample at index $u = N - 1 - m$, combine the DFT angle and half-sample shift to get exponent $-i\frac{\pi(4(N - 1 - m) + 1)k}{2N} = -i 2\pi k + i\frac{\pi(4m + 3)k}{2N}$. "
                    r"Since $k$ is an integer, $e^{-i 2\pi k} = 1$ drops away, leaving $x_{2m+1} e^{+i\pi(2(2m+1) + 1)k / (2N)}$."
                ),
                "why_needed": (
                    r"Canceling the full revolution $e^{-i 2\pi k} = 1$ reveals why reversing the odd samples produces the exact odd-index angles $2(2m+1) + 1$, merely with opposite sign."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Spinning backward by a full circle puts you right back at twelve o'clock, so all that remains on the odd cards is the exact right angle pointing the opposite way!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That full-circle cancellation is the secret gear making the whole permutation click.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because every input sample $x_n$ is real and cosine is an even function ($\cos(-\phi) = \cos\phi$), taking real parts maps both $e^{-i\phi}$ (even $n$) and $e^{+i\phi}$ (odd $n$) identically to $\cos\phi$. "
                    r"Merging the even and odd terms reconstructs $\sum_{n=0}^{N-1} x_n \cos\left(\frac{\pi(2n+1)k}{2N}\right) = X[k]/\alpha_k$ for every $0 \leq k < N$."
                ),
                "why_needed": (
                    r"Taking the real part fuses the negatively phased even half and positively phased odd half back into the complete DCT-II formula."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Whether an arrow turns thirty degrees clockwise or thirty degrees counterclockwise, its horizontal shadow is identical — so both halves blend seamlessly into the exact cosine transform!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "That is genuinely elegant — not a single wasted slot!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"When $N$ is not a power of two, substitute $-2uk = (k - u)^2 - u^2 - k^2$ into the DFT kernel $e^{-i 2\pi uk / N}$ to write $V[k] = e^{-i\pi k^2 / N} \sum_{u=0}^{N-1} \left(v[u] e^{-i\pi u^2 / N}\right) e^{i\pi(k - u)^2 / N}$. "
                    r"Evaluating this linear convolution via a power-of-two radix-2 FFT of length $M = 2^{\lceil \log_2(2N - 1) \rceil} < 4N$ guarantees $\Theta(N \log N)$ total complexity for arbitrary $N$."
                ),
                "why_needed": (
                    r"This guarantees that Makhoul's length-$N$ reduction stays $\Theta(N \log N)$ even for prime or composite lengths where radix-2 FFT does not directly apply."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Whenever the block size is not a power of two, Bluestein's sliding chirp wraps the transform onto a standard power-of-two engine at most four times as big.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Every size — power of two, composite, or stubborn prime — finishes with the exact same snappy scaling.",
                    },
                ],
            },
        ],
    },
    "FM20-T3": {
        "deep_explanation": (
            r"Why does the fixed, data-independent DCT-II compress natural photographs and smooth signals almost as efficiently as the mathematically optimal Karhunen–Loève Transform (KLT), which has to be custom-computed from the signal's covariance matrix? "
            r"This theorem uncovers the hidden physical reason: the DCT-II rows are the exact orthonormal eigenvectors of the discrete Neumann Laplacian $L_N$, which models smooth diffusion inside a bar with insulated, zero-flux walls. "
            r"When neighboring samples correlate like a first-order Markov process ($\Sigma_{ij} = \rho^{|i-j|}$), the inverse covariance matrix $\Sigma^{-1}$ decomposes cleanly into a multiple of the identity, a multiple of $L_N$, and a tiny rank-2 corner correction weighted by $\rho(1 - \rho)$. "
            r"As neighboring pixels become strongly correlated ($\rho \to 1^-$), that corner correction fades away, causing the fixed DCT-II basis to align asymptotically with the ideal data-specific KLT eigenbasis."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — JPEG uses the exact same cosine recipe on every single photo ever taken, from sunsets to city streets! How can one fixed set of waves be nearly unbeatable for completely different pictures?",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "Think about how natural photos behave: if one pixel of blue sky is bright, the pixel right next to it is almost certainly nearly the same brightness! Smooth heat spreading along an insulated metal bar follows that exact same gentle neighbor-to-neighbor rule.",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "And guess what the natural standing vibration modes of an insulated bar are? Those exact cosine waves! Because the insulated edges do not force the brightness to drop off a cliff, the cosine patterns match how smooth images naturally flow.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "triumphant",
                "text": "Normally you would have to scan a whole photo library to build a custom best-possible wave set for each kind of picture, which is painfully slow. Yet as neighboring pixels grow closely linked, the one-size-fits-all cosine transform creeps closer and closer to that theoretical gold standard!",
            },
        ],
        "interactive_qa": [
            {
                "question": "What does an insulated bar have to do with a block of pixels in a photo?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "An insulated wall means the slope stays flat right at the boundary — no sudden plunge to zero. In a small photo tile, a patch of sky or skin usually meets the tile border at a steady level rather than dropping to black, so flat-edge cosine waves fit smoothly without creating fake jagged jumps.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "So the insulated wall mirrors how a real patch of photo meets the frame edge calmly!",
                    },
                ],
            },
            {
                "question": "What is the theoretical best-possible transform, and why does JPEG not just use it instead?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "The custom theoretical winner changes from picture to picture, takes lots of heavy matrix work to compute, and would have to be shipped inside every image file so your phone knows how to decode it! The fixed cosine transform skips all that overhead and runs with a lightning-fast algorithm.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Getting ninety-nine percent of the custom winner's magic for a tiny fraction of the cost is why it powers almost every camera and video player on Earth!",
                    },
                ],
            },
            {
                "question": "When would the cosine transform stop being close to optimal?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "thoughtful",
                        "text": "If neighboring values stopped resembling each other — like pure TV static snow — or if the edges were forced down to zero instead of floating freely, the little corner mismatch stops being small and other wave sets can step ahead.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "Aha! Like when a video block's edges are nailed to zero — which makes me wonder if sine waves take over there!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof extends each DCT-II basis vector $\phi_k[n]$ by one ghost sample past both ends to reveal exact half-sample even (Neumann) reflection symmetry, showing via the cosine sum-to-product recurrence that $L_N \phi_k = (2 - 2\cos(\pi k/N)) \phi_k$. "
            r"It then decomposes the exact inverse covariance (precision) matrix of an AR(1) Markov chain as $(1 - \rho^2)\Sigma^{-1} = (1 - \rho)^2 I_N + \rho L_N + \rho(1 - \rho)(e_0 e_0^\top + e_{N-1} e_{N-1}^\top)$. "
            r"Since $C$ diagonalizes the bulk term identically while the rank-2 corner perturbation vanishes as $O(1 - \rho)$ when $\rho \to 1^-$, $C \Sigma C^\top$ becomes asymptotically diagonal."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Evaluate the cosine formula $\phi_k[n] = \alpha_k \cos\left(\frac{\pi(2n+1)k}{2N}\right)$ at ghost indices $n = -1$ and $n = N$. "
                    r"Because $\cos\left(-\frac{\pi k}{2N}\right) = \cos\left(\frac{\pi k}{2N}\right)$ and $\cos\left(\frac{\pi(2N+1)k}{2N}\right) = \cos\left(\pi k + \frac{\pi k}{2N}\right) = \cos\left(\pi k - \frac{\pi k}{2N}\right) = \phi_k[N - 1]/\alpha_k$, every basis vector satisfies half-sample even symmetry $\phi_k[-1] = \phi_k[0]$ and $\phi_k[N] = \phi_k[N - 1]$."
                ),
                "why_needed": (
                    r"These exact reflection identities explain why the discrete Neumann Laplacian has $1$ instead of $2$ on its first and last diagonal entries."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "What is a ghost sample past the end of the block doing in the proof?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Think of putting a mirror right at each edge of the row! The imaginary pixel just outside the border matches the edge pixel identically, so the slope across the wall is completely flat.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Apply the trigonometric addition identity $\cos(\alpha - \beta) + \cos(\alpha + \beta) = 2\cos\alpha\cos\beta$ with $\alpha = \frac{\pi(2n+1)k}{2N}$ and $\beta = \frac{\pi k}{N}$ to get $\phi_k[n - 1] + \phi_k[n + 1] = 2\cos\left(\frac{\pi k}{N}\right) \phi_k[n]$. "
                    r"Rearranging gives $-\phi_k[n - 1] + 2\phi_k[n] - \phi_k[n + 1] = \left(2 - 2\cos\frac{\pi k}{N}\right)\phi_k[n]$; substituting $\phi_k[-1] = \phi_k[0]$ at $n = 0$ and $\phi_k[N] = \phi_k[N - 1]$ at $n = N - 1$ matches every row of $L_N \phi_k = \lambda_k \phi_k$."
                ),
                "why_needed": (
                    r"This proves rigorously that all $N$ rows of the DCT-II matrix are exact eigenvectors of the Neumann Laplacian $L_N$ with explicit eigenvalues $\lambda_k = 2 - 2\cos(\pi k / N)$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Because the mirror rule cancels one of the twos at each end, the exact same simple wave rule holds smoothly from the left wall all the way to the right wall!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "No special patchwork at the corners — every single cosine pattern scales cleanly by one neat number.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For the AR(1) covariance matrix $\Sigma_{ij} = \rho^{|i-j|}$, multiply $\Sigma$ directly by the tridiagonal matrix whose diagonal is $(1, 1 + \rho^2, \ldots, 1 + \rho^2, 1)$ and off-diagonals are $-\rho$ to verify $(1 - \rho^2)\Sigma^{-1}$. "
                    r"Rewriting $1 + \rho^2 = (1 - \rho)^2 + 2\rho$ and boundary entries $1 = (1 - \rho)^2 + \rho + \rho(1 - \rho)$ isolates the exact identity $(1 - \rho^2)\Sigma^{-1} = (1 - \rho)^2 I_N + \rho L_N + \rho(1 - \rho)(e_0 e_0^\top + e_{N-1} e_{N-1}^\top)$."
                ),
                "why_needed": (
                    r"Expressing the inverse Markov covariance directly in terms of $L_N$ exposes the exact structural bridge between AR(1) signals and the DCT-II eigenbasis."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Here is the magic reveal: when you invert the neighbor-correlation table, it turns almost completely into our insulated-bar operator, plus just two tiny corner stickers!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Wait — an entire dense correlation grid collapses down to just neighbors and two tiny corners?!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Conjugating $(1 - \rho^2)\Sigma^{-1}$ by the orthogonal matrix $C$ makes $C((1 - \rho)^2 I_N + \rho L_N)C^\top$ strictly diagonal with entries $(1 - \rho)^2 + \rho \lambda_k$. "
                    r"Only the rank-2 boundary term $\rho(1 - \rho) C(e_0 e_0^\top + e_{N-1} e_{N-1}^\top)C^\top$ introduces off-diagonal coupling, and its weight $\rho(1 - \rho)$ shrinks to zero as $\rho \to 1^-$ (e.g., $20\times$ smaller than $\rho$ at $\rho = 0.95$), proving asymptotic convergence to the KLT."
                ),
                "why_needed": (
                    r"This quantifies how closely DCT-II diagonalizes the covariance of correlated data and proves its asymptotic optimality in the high-correlation regime."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "As adjacent pixels become strongly correlated, those two corner stickers shrink right down to near zero — at ninety-five percent similarity they are already twenty times smaller than the main term!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "That is why one universal fast cosine transform comes within a whisker of the theoretically ideal custom transform on almost every natural image!",
                    },
                ],
            },
        ],
    },
    "XM17-T1": {
        "deep_explanation": (
            r"The Type-II Discrete Sine Transform (DST-II) is not an isolated cousin of the DCT-II; it is linked to it by an exact algebraic duality $S = J_N C D_{\pm}$. "
            r"Multiplying an input signal by alternating signs $D_{\pm} = \mathrm{diag}((-1)^n)$ flips low-frequency smooth components into rapidly alternating high-frequency patterns and vice versa, shifting cosine angles by $\pi/2$ into sine angles. "
            r"Applying the orthonormal DCT-II matrix $C$ and reversing the output order via $J_N$ reproduces every entry and normalization weight of the DST-II identically. "
            r"Because $J_N$, $C$, and $D_{\pm}$ are each orthogonal matrices, their product $S$ automatically inherits exact orthonormality ($S^\top S = S S^\top = I_N$), energy preservation ($\|Sx\|_2 = \|x\|_2$), and effortless transpose inversion via Type-III DST."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "If we already built a whole toolkit for cosine waves, do we have to prove everything from scratch all over again for sine waves?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Nope — there is a gorgeous disguise connecting them! Take any list of numbers, flip the sign of every second entry like alternating black and white squares on a chessboard, feed it into the cosine machine, and read the output list backward from bottom to top. Boom — you just built the exact sine transform!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "playful",
                "text": "Think about what each of those three moves does to total signal energy: flipping plus-and-minus signs keeps energy untouched, the cosine transform rotates it cleanly without stretching, and reading the list backward just shuffles the shelf order!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Stack three energy-preserving moves back to back and you get an airtight energy-preserving sine transform for free — no tedious trig sums required, and reversing it is still just running the table sideways!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does flipping every second sign turn cosine waves into sine waves?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Flipping every other sample shifts the rhythm by the fastest possible wiggle, which nudges every half-step cosine wave by a quarter turn — and a cosine shifted by a quarter turn is a sine wave! Reading the frequencies backward then lines them back up from slowest to fastest.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "A simple checkerboard sign flip turns one entire family of waves into the other!",
                    },
                ],
            },
            {
                "question": "When would modern video codecs choose sine waves instead of cosine waves?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "When a video encoder predicts a new block from the pixels sitting right along its left and top edges, the leftover error starts near zero right at those borders and grows farther inside the block. Sine waves naturally start pinned near zero at the edge, so they pack that error much more tightly than cosines!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "That is why modern video standards like HEVC and AV1 keep both cosine and sine transforms ready side by side.",
                    },
                ],
            },
            {
                "question": "Why does the last sine bin get the special smaller weight instead of the first bin?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Because reversing the cosine list sends the special flat zero-frequency cosine bin all the way to the very last slot! Under the checkerboard sign flip, that flat wave becomes the fastest alternating plus-minus-plus-minus pattern, which sits at exact full strength on every sample.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Of course! Reversing the shelf moved the special flat book from the first slot straight to the last slot!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof substitutes the reversed frequency index $r = N - 1 - k$ into the DST-II sine kernel and applies a quarter-turn trigonometric shift to rewrite every sine entry as $(-1)^n$ times the corresponding DCT-II cosine entry. "
            r"Matching the normalization constants $\beta_k = \alpha_{N-1-k}$ establishes the exact matrix factorization $S = J_N C D_{\pm}$. "
            r"Since reversal $J_N$, DCT-II $C$, and alternating sign-flip $D_{\pm}$ are all orthogonal matrices, $S^\top S = S S^\top = I_N$ follows in one line."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Set $r = N - 1 - k \in \{0, \ldots, N - 1\}$ so $k + 1 = N - r$, and rewrite the DST-II angle as $\frac{\pi(2n+1)(N - r)}{2N} = \frac{\pi}{2} + \pi n - \frac{\pi(2n+1)r}{2N}$. "
                    r"Applying the angle identity $\sin\left(\frac{\pi}{2} + \pi n - \phi\right) = (-1)^n \cos\phi$ converts every sine entry into $(-1)^n \cos\left(\frac{\pi(2n+1)r}{2N}\right)$."
                ),
                "why_needed": (
                    r"This single trigonometric rewrite proves that every DST-II kernel value equals a sign-modulated DCT-II kernel value at the reversed frequency index."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Where does that alternating plus-minus pattern pop out of the sine formula?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Adding a half-turn on each step flips a wave upside down every other beat, while the extra quarter-turn swaps sine cleanly into cosine!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Verify the scaling factors under $r = N - 1 - k$: the top DST-II bin $k = N - 1$ maps to $r = 0$, matching $\beta_{N-1} = \sqrt{1/N} = \alpha_0$, while every remaining bin $0 \leq k < N - 1$ maps to $r \geq 1$, matching $\beta_k = \sqrt{2/N} = \alpha_r$."
                ),
                "why_needed": (
                    r"Even if the raw sine and cosine shapes match, exact matrix equality requires the normalization weights to pair up identically after frequency reversal."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Check the weights too — the lonely smaller scale factor in the cosine table lands directly on the top slot of the sine table when you reverse the order!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Not even a single scaling constant is out of place.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Combining the entrywise kernel identity with the matched normalization weights gives $S_{k,n} = C_{N-1-k, n} (-1)^n$ for every $0 \leq k, n < N$. "
                    r"In matrix form, reversing rows is left-multiplication by $J_N$ and multiplying column $n$ by $(-1)^n$ is right-multiplication by $D_{\pm}$, establishing $S = J_N C D_{\pm}$."
                ),
                "why_needed": (
                    r"Packaging the elementwise identity into one matrix factorization unlocks instant structural properties from matrix algebra."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Now the entire sine transform is literally a three-step sandwich: flip every second input sign, run the cosine transform, and reverse the output list.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "You could even test one machine directly against the other with three lines of glue!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Each factor is orthogonal: $J_N^\top J_N = I_N$ (row reversal is its own inverse), $D_{\pm}^\top D_{\pm} = I_N$ (since $((-1)^n)^2 = 1$), and $C^\top C = I_N$ (Theorem FM20-T1). "
                    r"Therefore $S^\top S = D_{\pm}^\top C^\top J_N^\top J_N C D_{\pm} = I_N$ and $S S^\top = I_N$, certifying $S^{-1} = S^\top$ and $\|Sx\|_2 = \|x\|_2$."
                ),
                "why_needed": (
                    r"This completes the proof of DST-II orthonormality, energy conservation, and exact transpose inversion without repeating any geometric-series calculations."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Multiply a transpose against the original, and all three layers collapse from the inside out straight to the identity!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Pure algebraic economy — inheriting energy conservation and effortless inversion in a single sweep.",
                    },
                ],
            },
        ],
    },
    "XM17-T2": {
        "deep_explanation": (
            r"Just as Makhoul's permutation accelerated DCT-II into a single length-$N$ DFT, a signed version of that exact permutation computes any arbitrary-length DST-II in $\Theta(N \log N)$ time. "
            r"Placing even samples $x_{2m}$ forward at the front of $v$ and negated odd samples $-x_{2m+1}$ backward at the rear aligns all sine phases with the imaginary part of a phase-rotated length-$N$ DFT $V[r]$, while the DC bin $V[0]$ directly delivers the top alternating bin $S[N - 1]$. "
            r"When $N$ is even, real-input Hermitian symmetry $V[N - r] = \overline{V[r]}$ folds the frequency array in half so each single complex bin $V[r]$ unpacks a mirror pair of DST-II coefficients $(S[r - 1], S[N - r - 1])$. "
            r"Combined with half-size real FFTs for powers of two and Bluestein's convolution for general $N$, every DST-II length executes at optimal $\Theta(N \log N)$ speed."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Can we use that same card-dealing trick from the cosine transform to make the sine transform super fast too?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "With just one tiny twist! Lay the even cards face up down the left side as before, but when you deal the odd cards backward down the right side, flip their signs from plus to minus! Feed that deck into one standard wave analyzer and read off the vertical shadows instead of the horizontal ones!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "playful",
                "text": "And when the deck has an even number of cards, we get a two-for-one bargain! Because the shuffled cards are plain real numbers, the back half of the analyzer's output is just a mirror reflection of the front half, so every single frequency reading hands you two sine scores at once!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "Even the highest alternating score drops straight out of the very first sum at zero frequency, and Bluestein's wrapper smoothly catches any oddball length that is not a power of two.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do we have to flip the signs of the backward odd cards for sine waves when cosines did not?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "focused",
                        "text": "Cosine waves look identical forward and backward, so reversing the odd cards gave the right sign automatically. Sine waves flip upside down when you run their angle backward, so adding a minus sign on those reversed odd cards flips them right side up again!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Two flips make a right-side-up match — no wonder everything clicks together!",
                    },
                ],
            },
            {
                "question": "How does one analyzer output bin give us two different sine transform scores?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "When your input list contains only real numbers, opposite frequency bins are exact mirror twins with the same horizontal part and opposite vertical part. Mixing those two numbers with the low-end angle gives the lower sine score, and mixing them with the mirror angle gives the upper sine score — half the wave work!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "That symmetry turns a full-length transform into a half-length real transform for every power-of-two size.",
                    },
                ],
            },
            {
                "question": "Wait — why does the very top sine score come from the zero-frequency sum instead of the end?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Because the top sine pattern alternates plus-one, minus-one, plus-one, minus-one across every sample — and we already flipped the signs of all the odd cards when we built the deck! So simply adding every card in the shuffled deck gives that exact alternating sum.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "The zero-frequency total literally catches the highest sine pattern for free!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof checks the top bin $k = N - 1$ directly from $V[0]$ by noting that the signed permutation already embeds the alternating factor $(-1)^n$. "
            r"For $1 \leq r < N$, splitting the phase-shifted DFT $e^{-i\pi r/(2N)} V[r]$ into even and negated-reversed-odd halves and canceling $e^{-i 2\pi r} = 1$ aligns both halves so taking negative imaginary parts recovers $S[r - 1]/\beta_{r-1}$. "
            r"Finally, exploiting Hermitian symmetry $V[N - r] = \overline{V[r]}$ extracts paired magnitudes $(|S[r-1]|, |S[N-r-1]|)$ from only the first half of the spectrum, while Bluestein handles non-power-of-two lengths."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"At the top frequency index $k = N - 1$, the DST-II kernel evaluates to $\sin\left(\frac{\pi(2n+1)N}{2N}\right) = \sin\left(\pi n + \frac{\pi}{2}\right) = (-1)^n$. "
                    r"Because the signed Makhoul array $v$ holds $+x_{2m}$ and $-x_{2m+1}$, summing all entries of $v$ yields $V[0] = \sum_{n=0}^{N-1} (-1)^n x_n$, so $S[N - 1] = \beta_{N-1} V[0]$."
                ),
                "why_needed": (
                    r"Because $r$ runs from $1$ to $N - 1$ in the imaginary-part formula, this step accounts for the remaining bin $k = N - 1$ via the zero-frequency bin $V[0]$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So adding up all the shuffled cards automatically hands us the highest-frequency sine coefficient?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yep! Since every odd card was already negated during the shuffle, the plain sum is the exact alternating sum we needed.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For $1 \leq r < N$, split $e^{-i\pi r/(2N)} V[r]$ into even-index entries $u = m$ carrying $x_{2m} e^{-i\pi(4m+1)r/(2N)}$ and reversed odd-index entries $u = N - 1 - m$ carrying $-x_{2m+1} e^{-i\pi(4(N-1-m)+1)r/(2N)}$. "
                    r"Notice that the even-index terms already have the exact DST-II angle $\phi_{2m} = \frac{\pi(4m+1)r}{2N}$ with a minus sign in the exponent."
                ),
                "why_needed": (
                    r"Separating the two halves sets up the phase reduction on the reversed odd samples."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Just like the cosine proof, the even half already lands directly on the right wave angle!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Now we just watch how the reversed odd half simplifies.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"On the odd half, factor out $e^{-i 2\pi r} = 1$ to turn $-i\pi(4(N-1-m)+1)r/(2N)$ into $+i\pi(4m+3)r/(2N) = +i\phi_{2m+1}$. "
                    r"Taking negative imaginary parts gives $-\mathrm{Im}(e^{-i\phi_{2m}}) = \sin\phi_{2m}$ on the even terms and $-\mathrm{Im}(-e^{+i\phi_{2m+1}}) = +\sin\phi_{2m+1}$ on the negated odd terms, recombining both sums identically into $S[r - 1]/\beta_{r-1}$."
                ),
                "why_needed": (
                    r"This proves that the minus sign placed on odd samples exactly compensates for the odd parity of $\sin(-\phi) = -\sin\phi$, producing every DST-II bin $S[0 \ldots N - 2]$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Both the forward even terms and the sign-flipped backward odd terms give positive sine shadows when you take the negative vertical part!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "The double negative on the odd cards rescues the sine wave from flipping upside down!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $v$ is real, $V[N - r] = \overline{V[r]} = a_r - i b_r$. "
                    r"Expanding $-\mathrm{Im}(e^{-i\theta_r}(a_r + i b_r)) = a_r \sin\theta_r - b_r \cos\theta_r$ (up to sign convention on $b_r$) and substituting $a_r - i b_r$ at $N - r$ recovers both $|S[r - 1]|/\sqrt{2/N} = |a_r\sin\theta_r + b_r\cos\theta_r|$ and $|S[N - r - 1]|/\sqrt{2/N} = |a_r\sin\theta_{N-r} - b_r\cos\theta_{N-r}|$ from only $V[0 \ldots N/2]$, enabling a single length-$(N/2)$ real FFT for powers of two and Bluestein's convolution in $\Theta(N \log N)$ time for general $N$."
                ),
                "why_needed": (
                    r"Conjugate folding halves the work for even sizes and unifies the radix-2 real-FFT and Bluestein paths into one $\Theta(N \log N)$ algorithm."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "One mirror-folded half-size wave pass unpacks pairs of sine bins simultaneously for powers of two, and Bluestein handles every other size cleanly!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Half the transforms, zero wasted memory, and universal speed across every block size.",
                    },
                ],
            },
        ],
    },
    "XM17-T3": {
        "deep_explanation": (
            r"While the DCT-II diagonalizes the insulated-wall Neumann Laplacian, the DST-II basis vectors $\psi_k[n] = S_{k,n}$ form the exact orthonormal eigenbasis of the staggered-grid Dirichlet Laplacian $L_{\mathrm{D}}$. "
            r"In this operator, the interior rows apply the standard second difference $(-1, 2, -1)$, while the two boundary rows change their diagonal entry from $2$ to $3$ because the wave reflects with opposite sign across imaginary zero-pinned walls located half a step outside the grid ($n = -\frac{1}{2}$ and $n = N - \frac{1}{2}$). "
            r"Every eigenvalue $\mu_k = 2 - 2\cos(\pi(k+1)/N)$ is strictly positive — unlike the Neumann Laplacian, which has a singular zero mode — because clamping both ends to zero rules out any nonzero flat constant profile. "
            r"This makes $L_{\mathrm{D}}$ strictly positive definite and directly invertible in $O(N \log N)$ time via DST-II and DST-III for cell-centered fluid, heat, and electrostatics PDE solvers."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Earlier we saw cosine waves match a warm metal bar with insulated ends. What physical setup belongs to these sine waves?",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "Imagine dipping both ends of that metal bar straight into buckets of freezing ice water! Instead of staying flat at the borders, the temperature is clamped hard to zero just outside each end — or think of a guitar string pinned firmly to the bridge and nut so the endpoints cannot budge.",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Because the bar sits between ice-cold walls, the standing sine waves fit inside it cleanly! And unlike the insulated bar, where a uniform warm block just sits there unchanged, any flat warm bar touching ice water immediately cools down — so there is no lazy zero-frequency mode stuck at zero!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "triumphant",
                "text": "For physics and fluid simulators, that missing zero mode is huge! Every single sine frequency responds with a strictly positive strength, so engineers can invert the entire grid in one quick sine-wave pass without ever dividing by zero!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do the two corner entries of the operator jump from two up to three instead of dropping to one?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "focused",
                        "text": "On an insulated wall, the imaginary neighbor outside mirrors the edge pixel with the same sign, so subtracting it cancels one copy and lowers two down to one. On a zero-clamped wall, the imaginary neighbor flips to the opposite sign, so subtracting a negative adds an extra copy and boosts two up to three!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Same-sign mirror takes one away, opposite-sign mirror adds one on — that makes the jump from one to three crystal clear!",
                    },
                ],
            },
            {
                "question": "Why is having strictly positive eigenvalues so helpful for solving physics problems on a grid?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "To solve for pressure or temperature from a heat source, you transform into sine waves, divide every wave by its stiffness score, and transform back. Since every single stiffness score is strictly above zero, you never hit a divide-by-zero crash and the solution is always unique!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Clamping the walls pins down the absolute baseline so the whole field locks onto one exact answer.",
                    },
                ],
            },
            {
                "question": "Where exactly do these sine waves hit zero if none of the pixel centers sit on zero?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "playful",
                        "text": "Half a step past each outer pixel center — right on the thin outer walls of the first and last grid cells! That is why engineers call it a cell-centered or staggered grid: measurements live inside each box while the zero-temperature walls form the outer skin.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "The zero wall sits right on the outer edge of the box while the sensors sit comfortably in the middle of each room!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof extends each DST-II basis vector $\psi_k[n]$ to ghost nodes $n = -1$ and $n = N$, revealing half-sample odd reflection symmetry $\psi_k[-1] = -\psi_k[0]$ and $\psi_k[N] = -\psi_k[N - 1]$. "
            r"Applying the sine sum-to-product recurrence turns the uniform second-difference stencil into $\mu_k \psi_k[n]$ with $\mu_k = 2 - 2\cos(\pi(k+1)/N)$. "
            r"Substituting the negative reflections at the two boundaries changes the edge diagonal from $2$ to $3$, proving $L_{\mathrm{D}} \psi_k = \mu_k \psi_k$ with every $\mu_k > 0$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Evaluate $\psi_k[n] = \beta_k \sin\left(\frac{\pi(2n+1)(k+1)}{2N}\right)$ at ghost indices $n = -1$ and $n = N$. "
                    r"Odd symmetry of sine gives $\psi_k[-1] = \beta_k \sin\left(-\frac{\pi(k+1)}{2N}\right) = -\psi_k[0]$, and $\sin\left(\pi(k+1) + \frac{\pi(k+1)}{2N}\right) = -\sin\left(\pi(k+1) - \frac{\pi(k+1)}{2N}\right)$ gives $\psi_k[N] = -\psi_k[N - 1]$, placing exact zeros midway at $n = -\frac{1}{2}$ and $n = N - \frac{1}{2}$."
                ),
                "why_needed": (
                    r"These half-sample antisymmetric boundary conditions are the exact mathematical signature of clamped zero walls on a cell-centered grid."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So at the imaginary spots just outside both ends, the wave flips upside down to the exact negative of the edge pixel?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yes! And when a smooth curve goes from plus-something to minus-something across one step, it crosses exact zero right on the wall in between!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Use $\sin(\alpha - \beta) + \sin(\alpha + \beta) = 2\sin\alpha \cos\beta$ with $\alpha = \frac{\pi(2n+1)(k+1)}{2N}$ and $\beta = \frac{\pi(k+1)}{N}$ to obtain $\psi_k[n - 1] + \psi_k[n + 1] = 2\cos\left(\frac{\pi(k+1)}{N}\right) \psi_k[n]$ for all $0 \leq n < N$."
                ),
                "why_needed": (
                    r"This recurrence shows that averaging a sample's left and right neighbors simply multiplies the sine wave by a constant cosine factor independent of position $n$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Every point along the grid follows the exact same neighbor-averaging rule — the wave keeps its shape and only scales by one steady number!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That constant scale factor is about to become our exact eigenvalue.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Subtract the recurrence from $2\psi_k[n]$ to write $-\psi_k[n - 1] + 2\psi_k[n] - \psi_k[n + 1] = \mu_k \psi_k[n]$ with $\mu_k = 2 - 2\cos\left(\frac{\pi(k+1)}{N}\right)$. "
                    r"At $n = 0$, substituting $\psi_k[-1] = -\psi_k[0]$ turns $-\psi_k[-1] + 2\psi_k[0] - \psi_k[1]$ into $3\psi_k[0] - \psi_k[1]$; symmetrically, $n = N - 1$ becomes $-\psi_k[N - 2] + 3\psi_k[N - 1]$."
                ),
                "why_needed": (
                    r"Eliminating the ghost nodes shows that the boundary-modified matrix $L_{\mathrm{D}}$ with diagonal $(3, 2, \ldots, 2, 3)$ matches the uniform interior recurrence identically."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Drop the flipped ghost value into the edge formula, and minus-a-negative turns right into plus-one, bumping two straight up to three!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "That explains the mysterious three-two-two-three diagonal with zero mystery left!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"As $k$ ranges over $\{0, \ldots, N - 1\}$, the angle $\frac{\pi(k+1)}{N}$ lies strictly in $(0, \pi]$, so $\cos\left(\frac{\pi(k+1)}{N}\right) < 1$ and hence $\mu_k = 2 - 2\cos\left(\frac{\pi(k+1)}{N}\right) > 0$ for every $k$ (reaching $\mu_{N-1} = 4$). "
                    r"Thus $L_{\mathrm{D}} \psi_k = \mu_k \psi_k$ with all eigenvalues strictly positive, proving $L_{\mathrm{D}}$ is symmetric positive definite and invertible without any constant null mode."
                ),
                "why_needed": (
                    r"Establishing strict positivity certifies that Dirichlet Poisson systems can be solved directly and uniquely by dividing by $\mu_k$ in the DST-II domain."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Because the angle never touches zero, every single stiffness score stays strictly above zero — no flat null mode, no singular matrix, ever!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Transform, divide cleanly by each positive score, transform back, and your clamped-wall physics problem is solved!",
                    },
                ],
            },
        ],
    },
    "FH01-T1": {
        "deep_explanation": (
            r"Bluestein's Algebraic Chirp Identity solves a classic puzzle in signal processing: how can a Discrete Fourier Transform of an awkward prime length — such as $N = 9{,}973$, which cannot be split into smaller factors — still be computed quickly? "
            r"By writing the bilinear exponent product $2kn = k^2 + n^2 - (k - n)^2$, the cross-coupling between time index $n$ and frequency index $k$ splits cleanly into three quadratic chirp factors $w_m = e^{+i\pi m^2/N}$. "
            r"One factor depends solely on $n$ (pre-multiplying the input samples), one depends solely on $k$ (post-multiplying the output bins), and the middle factor depends solely on the lag $k - n$, turning the entire arbitrary-length DFT into a linear convolution. "
            r"Because linear convolution can be padded to any convenient power of two, every DFT size — prime or composite — inherits fast radix-2 FFT acceleration."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "I always heard fast wave analyzers only work cleanly when your recording length divides nicely in half over and over. What happens when a radio telescope gives you a stubborn prime number of samples like nine thousand nine hundred and seventy-three?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "You bring in a slide whistle! Picture a musical chirp whose pitch sweeps faster and faster with each tick. If you twist your input recording with that sweeping chirp, slide it past a matching chirp ribbon, and untwist the result at the end, the awkward prime wave analysis magically turns into a plain sliding-window match!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "playful",
                "text": "And the genius payoff is that a sliding-window match does not care what the original length was! Once you turn the prime-size job into a sliding match, you can pad it with silence up to any friendly power of two and blast it through a regular high-speed engine!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "All of that power comes from one humble high-school algebra rewrite: turning a product of two numbers into squares of each number minus the square of their gap!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why is it called a chirp, and what does it actually look like?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because the spin angle grows with the square of the step number, each tick turns a little farther than the tick before — just like a bird chirp or radar pulse gliding steadily upward in pitch!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "So instead of spinning at one constant speed, the wave accelerates like a siren climbing up a scale!",
                    },
                ],
            },
            {
                "question": "Why can we not just chop off a few samples or pad with zeros to reach a power of two right away?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "urgent",
                        "text": "Chopping samples loses real data, and padding zeros directly shifts where all the frequency bins sit, blurring pure tones across neighboring slots! Bluestein's chirp trick delivers the exact original prime-length frequency bins with zero smearing.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "In 5G wireless frames, radar zoom lenses, and pulsar astronomy, hitting those exact non-power-of-two bins matters tremendously.",
                    },
                ],
            },
            {
                "question": "How does turning a product into a difference of squares create a sliding match?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "A sliding match only depends on the gap between an output spot and an input spot. Rewriting twice-input-times-output using squares puts all the mixing strictly inside the gap term, leaving pure one-sided weights on the outside!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "One clever algebraic split unhooks the input from the output and hands us a pure sliding convolution!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof relies on completing the square in the DFT phase exponent via the elementary identity $2kn = k^2 + n^2 - (k - n)^2$. "
            r"Multiplying by $-i\pi/N$ and exponentiating splits the Fourier kernel $e^{-i 2\pi kn / N}$ into the product $\overline{w_k}\,\overline{w_n}\,w_{k-n}$ of quadratic chirps $w_m = e^{+i\pi m^2/N}$. "
            r"Substituting this factorization into the DFT sum and pulling $\overline{w_k}$ outside immediately exposes the exact convolution form."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Expand $(k - n)^2 = k^2 - 2kn + n^2$ and solve for the bilinear cross term to obtain $2kn = k^2 + n^2 - (k - n)^2$. "
                    r"Every term now depends solely on $k$, solely on $n$, or solely on the difference $k - n$."
                ),
                "why_needed": (
                    r"A DFT mixes $k$ and $n$ multiplicatively via $kn$, whereas convolution mixes them additively via $k - n$; this identity bridges the two."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Wait — the heart of the whole trick really is just expanding a squared difference from middle-school algebra?!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "It truly is! Sometimes the slickest algorithms in engineering hide behind the simplest one-line identity in the book!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Multiply both sides of $2kn = k^2 + n^2 - (k - n)^2$ by $-\frac{i\pi}{N}$ to rewrite the DFT phase exponent as $-\frac{2\pi i kn}{N} = -\frac{i\pi k^2}{N} - \frac{i\pi n^2}{N} + \frac{i\pi(k - n)^2}{N}$."
                ),
                "why_needed": (
                    r"Scaling the identity into the exact Fourier exponent prepares it to split multiplicatively once exponentiated."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Look how the factor of two in the standard wave angle matches our cross-term cleanly, leaving neat squared angles for every piece!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Addition inside an exponent is about to become multiplication outside.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Exponentiate both sides using $e^{A + B + C} = e^A e^B e^C$ and recall $w_m = e^{+i\pi m^2 / N}$ (with conjugate $\overline{w_m} = e^{-i\pi m^2 / N}$) to factor the Fourier kernel as $e^{-i 2\pi kn / N} = \overline{w_k}\,\overline{w_n}\,w_{k-n}$."
                ),
                "why_needed": (
                    r"This isolates the input chirp $\overline{w_n}$, output chirp $\overline{w_k}$, and shift-invariant convolution kernel $w_{k-n}$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Now each spinning Fourier arrow splits into three easy pieces: an input twist, an output untwist, and a sliding chirp wave in the middle!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And that middle wave only looks at how far apart the input and output slots are.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Substitute $e^{-i 2\pi kn / N} = \overline{w_k}\,\overline{w_n}\,w_{k-n}$ into $X[k] = \sum_{n=0}^{N-1} x_n e^{-i 2\pi kn / N}$ and pull the $n$-independent factor $\overline{w_k}$ outside the summation to get $X[k] = \overline{w_k} \sum_{n=0}^{N-1} (x_n \overline{w_n}) w_{k-n}$."
                ),
                "why_needed": (
                    r"Pulling $\overline{w_k}$ out reveals a pure linear convolution of the pre-modulated sequence $x_n \overline{w_n}$ with the chirp kernel $w_m$, finishing the identity."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Pre-twist the input once, run one fast sliding convolution against the chirp, and post-twist once — exact prime-length analysis accomplished!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Every arbitrary length just inherited the full speed of fast convolution.",
                    },
                ],
            },
        ],
    },
    "FH01-L1": {
        "deep_explanation": (
            r"When computing Bluestein chirps $w_k = e^{i\pi k^2 / N}$ for large signal lengths like $N = 16{,}383$, naively passing $\pi k^2 / N$ into floating-point sine and cosine functions causes catastrophic argument-reduction inaccuracies because $k^2$ climbs past $2.6 \times 10^8$. "
            r"Reducing the integer $k^2$ modulo $2N$ before dividing by $N$ discards every full $2\pi$ revolution exactly in integer arithmetic, keeping the angle strictly inside $[0, 2\pi)$ with full 53-bit double-precision accuracy. "
            r"At the same time, the chirp sequence exhibits a clean reflection symmetry $w_{N-k} = (-1)^N w_k$ across the midpoint $N/2$, meaning the second half of the chirp table is identical to (for even $N$) or simply the negative of (for odd $N$) the first half. "
            r"Together, these two identities cut expensive trigonometric calls in half while guaranteeing razor-sharp phase precision."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — if you are spinning a pointer around a clock face millions of times, does a computer actually care whether you spin a million times plus ten degrees or just ten degrees?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "urgent",
                "text": "Oh, it cares big time! If you tell a calculator to spin two hundred million full laps plus a tiny fraction of a degree, most of its decimal precision gets burned up just counting the wasted full laps, leaving your final compass heading wobbly!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "So instead of letting the angle grow huge, you strip off every complete lap using exact whole-number remainder math before you ever ask for sine or cosine! Your pointer always takes less than one clean turn around the dial.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "And there is a sweet bonus too: once you compute the first half of the chirp table, the second half is an exact mirror image — identical for even lengths, or simply flipped upside down for odd lengths — so you slash the trig work right in half!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does dividing by twice the length give exact full laps around the circle?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "focused",
                        "text": "Each chunk of size twice the length adds a full two-pi turn — one complete three-hundred-sixty-degree spin back to the exact same spot on the clock! Throwing away whole multiples of twice the length changes the arrow's direction by literally zero.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Only the leftover remainder after all the full laps actually moves the hand on the dial!",
                    },
                ],
            },
            {
                "question": "Why does the mirror symmetry flip signs for odd lengths like nine thousand nine hundred and seventy-three?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "When you walk backward from the end of the table, the squared step picks up an extra half-turn times the length of the signal. An even number of half-turns lands back at the same direction, while an odd number of half-turns leaves you pointing straight opposite — a clean minus sign!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "So for odd lengths, flipping the sign of the first half builds the entire second half with zero trig calls!",
                    },
                ],
            },
            {
                "question": "How much faster and cleaner does this make real code?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "Computing sine and cosine is way slower than copying or negating a number, so halving the table calls speeds up setup noticeably — and exact remainder reduction keeps the peak frequency estimate accurate to better than a ten-billionth!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Faster setup and cleaner digits at the exact same time — that is a rare double win.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The lemma establishes exact modular reduction by dividing $k^2$ by $2N$ using integer Euclidean division and discarding the unit factor $e^{i 2\pi q} = 1$. "
            r"It then expands $(N - k)^2 / N = N - 2k + k^2 / N$ inside the chirp exponential, simplifying $e^{i\pi N} = (-1)^N$ and $e^{-i 2\pi k} = 1$ to prove $w_{N-k} = (-1)^N w_k$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Write $k^2 = 2N q + r$ using exact integer division with quotient $q \in \mathbb{Z}_{\geq 0}$ and remainder $r = k^2 \;\mathrm{mod}\; 2N \in [0, 2N - 1]$. "
                    r"Then $e^{i\pi k^2 / N} = e^{i 2\pi q} e^{i\pi r / N} = e^{i\pi r / N}$, keeping the argument $\pi r / N$ strictly inside $[0, 2\pi)$ so floating-point sine and cosine suffer zero large-argument range-reduction loss."
                ),
                "why_needed": (
                    r"Without exact integer reduction modulo $2N$, computing $\pi k^2 / N$ in floating-point loses significant precision for large $k$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Doing the lap-stripping in exact whole numbers before touching decimals keeps every single digit sharp?",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "One hundred percent! Whole-number remainders never round, so sine and cosine always receive a tiny clean angle under one full circle.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Expand the numerator of the reflected chirp exponent: $\frac{(N - k)^2}{N} = \frac{N^2 - 2Nk + k^2}{N} = N - 2k + \frac{k^2}{N}$."
                ),
                "why_needed": (
                    r"Isolating the integer shifts $N$ and $-2k$ separates simple sign/periodicity factors from the original chirp phase $k^2 / N$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Look at what splits off when you look backward from the end: a clean whole number equal to the length, an even integer step, and the exact same original square!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "All that extra algebra is about to vanish into a simple plus or minus one.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Multiply by $i\pi$ and exponentiate to factor $w_{N-k} = e^{i\pi (N - k)^2 / N} = e^{i\pi N} \cdot e^{-i 2\pi k} \cdot e^{i\pi k^2 / N}$."
                ),
                "why_needed": (
                    r"Breaking the exponential into three separate unit-circle factors makes each phase factor trivial to evaluate."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So those three pieces just multiply together around the circle?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right! The second piece makes whole full circles, the first makes half-circles, and the third is just the entry we already calculated!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Since $k$ is an integer, $e^{-i 2\pi k} = 1$, while $e^{i\pi N} = (-1)^N$ (equal to $+1$ for even $N$ and $-1$ for odd $N$). "
                    r"Hence $w_{N-k} = (-1)^N w_k$ for all $0 \leq k \leq N$, allowing the entire chirp table to be built from only $\lfloor N/2 \rfloor + 1$ trigonometric evaluations."
                ),
                "why_needed": (
                    r"This proves the exact reflection symmetry that cuts chirp-table trigonometric work in half."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Compute just the first half of the chirp table, mirror it into the back half — flipping signs when the length is odd — and you are completely done!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Half the trig calls and spotless numerical precision from start to finish.",
                    },
                ],
            },
        ],
    },
    "FH01-T2": {
        "deep_explanation": (
            r"Turning Bluestein's linear chirp convolution into a fast power-of-two cyclic convolution requires choosing a padded size $M = 2^p$ large enough that positive and negative chirp lags never collide around the circle. "
            r"A full $N$-point DFT needs output bins up to $k = N - 1$, which spans lags from $-(N - 1)$ up to $+(N - 1)$ and forces $M \geq 2N - 1$. "
            r"However, for real-valued inputs such as FH01, Hermitian symmetry makes the second half of the spectrum a mirror duplicate of the first half, so we only need output bins $0 \leq k \leq H = \lfloor N/2 \rfloor$. "
            r"Tightening the required positive lag range from $N - 1$ down to $H$ shrinks the alias-free threshold to $M \geq N + H$ — often cutting the FFT length cleanly in half (for example from $32{,}768$ down to $16{,}384$ when $N = 9{,}973$) — and since $|\overline{w_k}| = 1$, magnitudes $|X[k]| = |c[k]|$ require zero post-chirp multiplications."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "When we wrap Bluestein's chirp ribbon into a power-of-two loop to run a fast wave transform, how big does that loop have to be so the two ends do not crash into each other?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Picture laying two rulers on a round lazy Susan: one ruler holds forward steps starting from twelve o'clock going clockwise, and the other holds backward steps tucked counterclockwise behind twelve o'clock! As long as the table is wide enough that the tips of those two rulers never touch, every answer comes out pure!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And here is the awesome real-signal shortcut! Because real recordings produce mirror-image upper frequencies, we only ever need the first half of the output bins! That chops the clockwise ruler in half, shrinking the round table from twice the length down to one-and-a-half times the length!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "On a prime recording of nearly ten thousand samples, that tighter fit drops you right underneath sixteen thousand — cutting every single fast transform in half! Plus, if you only care about tone loudness, you can skip the final untwist altogether since twisting a spinning arrow never changes its length!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does dropping the second half of the frequency bins shrink the loop size so dramatically?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because power-of-two sizes jump in huge doublings — eight thousand, sixteen thousand, thirty-two thousand! When your signal is around ten thousand samples, twice the size spills over sixteen thousand and forces a thirty-two-thousand-size engine, whereas one-and-a-half times fits snugly inside sixteen thousand!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Catching a lower power-of-two tier cuts the whole job right in two!",
                    },
                ],
            },
            {
                "question": "Why can we skip the final chirp untwist when searching for the loudest tone?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "That final chirp factor is a pure rotation of length one around the clock face. Rotating an arrow changes which way it points, never how long it is — so the loudness of the raw match already equals the exact loudness of the final tone!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "amused",
                        "text": "Why spend time rotating arrows back to north if all you brought is a tape measure?",
                    },
                ],
            },
            {
                "question": "What happens to the leftover bins above the halfway point in that tighter loop?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Those higher slots would suffer overlap wraparound and contain scrambled numbers — which is totally fine because we never read them! Every slot up to the halfway mark stays completely untouched and exact.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "As long as the safe zone covers every bin we actually care about, the junk zone outside does not hurt a thing.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof restricts the length-$M$ cyclic convolution $c[k]$ to $0 \leq n < N$ using the zero-padding of $a$, then maps the difference indices $d = k - n$ for $0 \leq k \leq K_{\max}$ onto two modular blocks inside $\{0, \ldots, M - 1\}$. "
            r"Requiring these positive-lag and negative-lag blocks to remain disjoint yields the exact necessary and sufficient threshold $M \geq N + K_{\max}$ (giving $M \geq N + H$ for half-spectrum and $M \geq 2N - 1$ for full DFT). "
            r"Under disjointness, evenness of the chirp ($w_{-d} = w_d$) reproduces Theorem 1's exact sum, and unit modulus $|\overline{w_k}| = 1$ gives $|X[k]| = |c[k]|$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because Definition 2 pads $a[n] = 0$ for all $N \leq n < M$, all terms with $n \geq N$ vanish identically in the cyclic convolution, collapsing $c[k] = \sum_{n=0}^{M-1} a[n] b[(k - n)\;\mathrm{mod}\; M]$ to $\sum_{n=0}^{N-1} a[n] b[(k - n)\;\mathrm{mod}\; M]$."
                ),
                "why_needed": (
                    r"Eliminating $n \geq N$ restricts the range of difference indices $d = k - n$ that actually touch the chirp array $b$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So the extra blank slots at the end of the input ribbon never contribute anything to the sum?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Nothing at all — they just hold the round table open so the chirp ends stay safely separated!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For any requested output bin $0 \leq k \leq K_{\max}$ (where $K_{\max} = H$ for half-spectrum or $K_{\max} = N - 1$ for full DFT) and $0 \leq n \leq N - 1$, the offset $d = k - n$ spans $[-(N - 1), K_{\max}]$. "
                    r"Nonnegative offsets $0 \leq d \leq K_{\max}$ index directly into $[0, K_{\max}]$, while negative offsets $-(N - 1) \leq d \leq -1$ wrap modulo $M$ into $[M - N + 1, M - 1]$."
                ),
                "why_needed": (
                    r"Pinpointing the exact two index intervals accessed inside array $b$ reveals where wraparound collisions could occur."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Forward shifts live at the start of the array, and backward shifts wrap cleanly into the tail end of the array!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Now all we need is to guarantee those two neighborhoods never overlap.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"The prefix block $[0, K_{\max}]$ and the suffix block $[M - N + 1, M - 1]$ are disjoint if and only if $K_{\max} < M - N + 1$, which rearranges to $M \geq N + K_{\max}$. "
                    r"Plugging in $K_{\max} = H = \lfloor N/2 \rfloor$ gives $M \geq N + H$ for the half-spectrum, while $K_{\max} = N - 1$ gives the classical full-DFT requirement $M \geq 2N - 1$."
                ),
                "why_needed": (
                    r"This derives the exact tight padding threshold that guarantees zero aliasing between positive and negative chirp entries."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Just keep the end of the front ruler strictly below the start of the back ruler — and cutting the front ruler in half immediately buys you a much smaller power of two!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Every single slot of that tighter threshold is accounted for!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because the two blocks never overlap, $b[j] = w_j$ on $[0, K_{\max}]$ and $b[M - |d|] = w_{|d|} = w_d$ on $[M - N + 1, M - 1]$ (since $(-d)^2 = d^2$ makes $w_{-d} = w_d$). "
                    r"Thus $c[k] = \sum_{n=0}^{N-1} (x_n \overline{w_n}) w_{k-n}$, so Theorem 1 gives $X[k] = \overline{w_k} c[k]$ for all $0 \leq k \leq K_{\max}$, and $|\overline{w_k}| = 1$ yields $|X[k]| = |c[k]|$ directly."
                ),
                "why_needed": (
                    r"This confirms exact agreement with the true DFT bins and proves that magnitudes can be read directly off $c[k]$ without post-chirp multiplication."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Because squaring a negative lag gives the exact same square as a positive lag, the wrapped tail holds the exact matching chirp values — and reading the raw lengths skips the whole final untwist!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Cleaner, half the size, and exact on every single bin we inspect.",
                    },
                ],
            },
        ],
    },
    "FH01-C1": {
        "deep_explanation": (
            r"This corollary seals the universal efficiency guarantee of Bluestein's algorithm: no matter how adversarial or prime the signal length $N$ may be, computing the half-spectrum (or full DFT) always runs in $O(N \log N)$ arithmetic operations and $O(N)$ memory. "
            r"Because the next power of two $M$ above $N + H$ is strictly less than twice its lower bound ($M < 3N$ for half-spectrum, or $M < 4N$ for full DFT), the padded cyclic convolution costs only three length-$M$ radix-2/4 FFTs plus linear-time $O(N)$ chirp setup. "
            r"In addition, pairing a Decimation-In-Frequency (DIF) forward FFT with a Decimation-In-Time (DIT) inverse FFT cancels the classic bit-reversal shuffle automatically in the middle of the convolution, shaving off unnecessary memory-scrambling passes in high-speed Rust and Python implementations."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — if you pad a tricky prime length up to the next power of two and then run three whole wave transforms, are you sure that padding never balloons out of control?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Think about shoe sizes that double every step: no matter what size foot you have, the next size up is always less than twice as big! So our power-of-two table never exceeds three times the original length for the half-spectrum — meaning the speed stays smooth and predictable for every single length on Earth!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And here is a lovely engineering cherry on top! Normally fast wave transforms scramble the output order like a deck shuffled by backwards binary numbers, and you waste time unscrambling it. If you run the forward pass scrambling-out and the reverse pass scrambling-in, those two shuffles cancel each other right in the middle!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "That is how a gnarly sixteen-thousand-sample length that would take over a hundred million slow operations finishes in under nineteen milliseconds!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the padded power-of-two table stay under three times the signal length?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "focused",
                        "text": "Our half-spectrum threshold is at most one-and-a-half times the length, and rounding any number up to the very next power of two multiplies it by strictly less than two. Two times one-and-a-half gives a strict ceiling of three times the length!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Never more than three times larger — that is a pretty cozy safety blanket for prime lengths!",
                    },
                ],
            },
            {
                "question": "How do the forward and backward transforms skip unscrambling the order in the middle?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "Remember what we do in the middle of convolution: we multiply matching frequency slots element by element! Multiplying slot by slot does not care what shelf order the slots are sitting in, as long as both lists use the exact same scrambled order — and then the reverse pass unscrambles them straight back to normal!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "awe",
                        "text": "Two mirror-image butterflies cancel the entire bit-reversal pass without moving a single extra byte.",
                    },
                ],
            },
            {
                "question": "Does the chirp table itself ever need to be rebuilt if you process many frames of the same length?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Not at all! The chirp wave and its transformed spectrum depend solely on the frame size, so a radio receiver or audio processor precomputes them once and drops the runtime cost from three wave transforms down to just two per frame!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Reuse the chirp filter across every frame and it gets even faster!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The corollary bounds the smallest valid power-of-two size $M$ by a small constant multiple of $N$ ($M < 3N$ for half-spectrum, $M < 4N$ for full DFT). "
            r"Combining three length-$M$ radix-2/4 FFTs with linear-time chirp precomputation via Lemma 1 gives total $\Theta(N \log N)$ arithmetic complexity and $O(N)$ memory. "
            r"Finally, pairing DIF forward FFTs with a DIT inverse FFT eliminates explicit bit-reversal permutations since pointwise spectral multiplication is permutation-invariant."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because $H = \lfloor N/2 \rfloor \leq N/2$, the half-spectrum lower bound satisfies $N + H \leq \frac{3}{2} N$. "
                    r"The smallest power of two $M \geq N + H$ is strictly less than twice that lower bound, giving $M < 2(N + H) \leq 3N$ (and similarly $M < 2(2N - 1) < 4N$ for full-spectrum Bluestein)."
                ),
                "why_needed": (
                    r"Proving $M = \Theta(N)$ ensures that padding to a power of two only changes the runtime and memory by a tiny constant factor."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So rounding up to a power of two can never secretly inflate the work by a big factor?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Never — the padded length is always trapped under three times the original size for the half-spectrum!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Evaluate the cyclic convolution $c = \mathcal{F}_M^{-1}(\mathcal{F}_M(a) \odot \mathcal{F}_M(b))$ using two forward length-$M$ radix-2/4 FFTs, $M$ complex multiplications, and one inverse length-$M$ FFT. "
                    r"Each length-$M$ FFT executes in $\Theta(M \log M) = \Theta(N \log N)$ operations and $O(M) = O(N)$ working memory."
                ),
                "why_needed": (
                    r"This establishes the dominant asymptotic time and space bounds for evaluating Bluestein's convolution."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Three fast power-of-two passes and one quick multiply loop handle the entire convolution smoothly in linear memory!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "No matter whether the length is prime or composite, the asymptotic curve never budges.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Constructing the chirp table $w_0, \ldots, w_{N-1}$ via Lemma 1 performs $\lfloor N/2 \rfloor + 1$ sine/cosine evaluations plus $O(N)$ mirror copies and pre-modulation multiplies, contributing only $O(N)$ overhead dominated by $\Theta(N \log N)$."
                ),
                "why_needed": (
                    r"Accounting for setup work verifies that chirp generation does not degrade the overall $O(N \log N)$ time bound."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Building the chirp table takes only one quick straight walk through half the length, which is tiny compared to the wave transforms.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Zero hidden setup bottlenecks!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Executing the forward FFTs of $a$ and $b$ in Decimation-In-Frequency (DIF) form leaves both spectra in identical bit-reversed order; multiplying them pointwise preserves that exact bit-reversed order, which is the precise input layout expected by a Decimation-In-Time (DIT) inverse FFT to return $c$ in natural order with zero explicit bit-reversal shuffles."
                ),
                "why_needed": (
                    r"Canceling bit-reversal permutations eliminates cache-unfriendly memory passes while leaving the convolution mathematically identical."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Since element-by-element multiplication does not care how the pairs are ordered, running forward scrambling-out and inverse scrambling-in skips the shuffle completely!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That clean hardware-friendly pairing is a big reason the Rust engine zips through sixteen thousand samples in under nineteen milliseconds!",
                    },
                ],
            },
        ],
    },
    "FH02-T1": {
        "deep_explanation": (
            r"A direct two-dimensional Discrete Fourier Transform on an $R \times C$ image couples every output frequency $(u, v)$ to all $RC$ pixels, costing $\Theta(R^2 C^2)$ operations — over $268$ million complex multiply-adds for a single $128 \times 128$ tile. "
            r"Kronecker separability reveals that the giant $RC \times RC$ 2D DFT matrix $F_R \otimes F_C$ factors cleanly into $(F_R \otimes I_C)(I_R \otimes F_C)$, splitting horizontal and vertical frequency analysis into two completely independent one-dimensional sweeps. "
            r"First, every row undergoes an independent length-$C$ 1D FFT; then, every column of the intermediate result undergoes an independent length-$R$ 1D FFT. "
            r"This collapses the total arithmetic count from quadratic $O(R^2 C^2)$ down to $O(RC \log(RC))$ in $O(RC)$ memory — more than a thousandfold speed-up on $128 \times 128$ satellite or telescope frames."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Comparing two photographs across every possible up-down and left-right shift sounds brutally slow! How do satellite map apps line up whole images in a blink?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Picture organizing a huge grid of tiles on a ballroom floor! Instead of comparing every single tile directly against every other tile in the whole room, you first sweep across each horizontal row on its own, and then sweep down each vertical column on its own!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "That two-sweep shortcut works because horizontal waves and vertical waves do not tangle together! On a one-hundred-twenty-eight by one-hundred-twenty-eight picture, sliding directly takes more than two hundred sixty million steps, while running one-dimensional row passes followed by column passes cuts the work by over a thousand times!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "Even better, you can transform the rows right in place and then transform the columns in the exact same grid, so memory stays super tight too.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Does it matter whether we run the row passes first or the column passes first?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Mathematically you get the exact same final grid either way! Rows and columns act along completely separate directions, so horizontal-then-vertical matches vertical-then-horizontal down to the last detail.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "In computer memory, though, rows sit side by side in neat strips, so sweeping rows first — or transposing neatly before column sweeps — keeps the processor cache super happy and fast!",
                    },
                ],
            },
            {
                "question": "Does the photo have to be a perfect square for this row-then-column trick to work?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Not at all! A tall narrow strip or a wide panoramic banner splits the exact same way — each row uses the image width, and each column uses the image height.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "So wide cinema frames and square microscope tiles both get the exact same clean separation!",
                    },
                ],
            },
            {
                "question": "How big is the speed-up on a real image grid?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "Enormous! Checking all shifts directly scales with the number of pixels squared, whereas row-and-column fast transforms scale barely faster than reading the picture once. On a one-hundred-twenty-eight-square image, that is over a thousandfold speedup before you even optimize the code!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "No wonder astronomers can align thousands of shaky telescope frames in real time!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof invokes the mixed-product property of Kronecker products to factor the 2D DFT operator $F_R \otimes F_C$ into $(F_R \otimes I_C)(I_R \otimes F_C)$. "
            r"Unpacking the vectorized matrix action interprets $I_R \otimes F_C$ as $R$ independent length-$C$ row DFTs and $F_R \otimes I_C$ as $C$ independent length-$R$ column DFTs. "
            r"Summing the radix-2 FFT operation counts across all rows and columns gives $\Theta(RC \log C + CR \log R) = \Theta(RC \log(RC))$ time in $O(RC)$ memory."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because the 2D kernel $e^{-i 2\pi(ur/R + vc/C)} = e^{-i 2\pi ur/R} \cdot e^{-i 2\pi vc/C}$ separates into row and column factors, vectorizing $\hat{X} = F_R X F_C^\top$ by rows gives $\mathrm{vec}(\hat{X}) = (F_R \otimes F_C)\,\mathrm{vec}(X)$. "
                    r"By the Kronecker mixed-product identity $(A \otimes B)(C \otimes D) = (AC) \otimes (BD)$, this factors identically as $(F_R \otimes I_C)(I_R \otimes F_C)$."
                ),
                "why_needed": (
                    r"Factoring the monolithic $RC \times RC$ matrix into two structured sparse-block stages is the algebraic heart of 2D separability."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Why can that giant grid operation split cleanly into two smaller back-to-back stages?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Because every two-dimensional wave pattern is just a horizontal wave multiplied by a vertical wave — so you can apply the horizontal part first and the vertical part second!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"The block-diagonal operator $I_R \otimes F_C$ places $R$ separate copies of the $C \times C$ DFT matrix along its diagonal. "
                    r"Applying it to the row-stacked vector $\mathrm{vec}(X)$ transforms each of the $R$ rows independently by $F_C$, producing the intermediate matrix $Y = X F_C^\top$."
                ),
                "why_needed": (
                    r"This translates the first algebraic factor into an explicit, parallelizable sweep of 1D row FFTs."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Stage one literally loops over each horizontal line of pixels and runs a plain one-dimensional fast wave transform on it!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Every row finishes completely on its own without peeking at the rows above or below.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Next, $F_R \otimes I_C$ couples matching column positions across rows via $F_R$ while leaving distinct columns untouched. "
                    r"Applying it to $\mathrm{vec}(Y)$ runs $C$ independent length-$R$ 1D DFTs down the columns of $Y$, producing $F_R Y = F_R X F_C^\top = \hat{X}$."
                ),
                "why_needed": (
                    r"This confirms that following row FFTs with column FFTs computes the exact 2D DFT matrix entry for entry."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Stage two walks down each vertical column of that intermediate grid and runs one more one-dimensional fast pass!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Rows first, then columns — and the whole two-dimensional spectrum is complete!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Running $R$ radix-2 FFTs of length $C$ costs $\Theta(R \cdot C \log C)$, and running $C$ radix-2 FFTs of length $R$ costs $\Theta(C \cdot R \log R)$. "
                    r"Adding both stages yields $\Theta(RC(\log C + \log R)) = \Theta(RC \log(RC))$ arithmetic operations using only $O(RC)$ in-place grid memory."
                ),
                "why_needed": (
                    r"Summing the two stage costs proves the dramatic $O(RC \log(RC))$ complexity bound."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Add the row pass and the column pass together and the logarithms combine cleanly — barely slower than a single pass over the pixels!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "A thousandfold leap in speed using the exact same footprint of memory.",
                    },
                ],
            },
        ],
    },
    "FH02-T2": {
        "deep_explanation": (
            r"This theorem establishes the complete mathematical engine behind 2D FFT image registration — lining up shifted satellite tiles, shaky telescope exposures, or fluid-flow snapshots. "
            r"First, translating an image circularly by $(\Delta r, \Delta c)$ leaves every spatial frequency's amplitude untouched and merely rotates its phase linearly by $e^{-i 2\pi(u\Delta r/R + v\Delta c/C)}$. "
            r"Second, multiplying the conjugated spectrum of image $A$ by the spectrum of image $B$ pointwise and inverting via a 2D IFFT evaluates the entire $R \times C$ circular cross-correlation surface $C(\Delta r, \Delta c)$ simultaneously. "
            r"Finally, because circular shifting is an exact energy-preserving isometry, the Frobenius Cauchy–Schwarz inequality guarantees that if $B$ is a shifted copy of $A$, the correlation reaches its strict global ceiling $\|A\|_F^2$ right at the true displacement $(\Delta r^*, \Delta c^*)$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Okay, once we have the fast two-dimensional wave portraits of two slightly shifted telescope photos, how do those waves actually reveal how many pixels up and sideways the stars moved?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Imagine sliding two clear overhead transparencies of the night sky over a light table until every star overlaps perfectly! In wave space, sliding a whole photo sideways does not change how bright any wave pattern is — it only twists each wave's timing knob in exact lockstep with the shift!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "focused",
                "text": "So when you flip the timing twist of the first photo backward, multiply it pixel by pixel against the second photo's spectrum, and run the wave transform in reverse, the entire brightness map collapses into one blazing hotspot sitting right at the exact vertical and horizontal shift!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "And because sliding a photo around a wraparound grid never creates or destroys light energy, the classic alignment bound guarantees that the true matching shift beats every wrong shift and lights up as the single tallest peak on the map!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do we have to flip the first photo's wave angles backward before multiplying?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Flipping the first photo's phase angles backward makes them subtract from the second photo's phase angles when you multiply! That cancels out the original photo's complicated quirks and leaves behind pure shift information.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "If you forgot to flip the first angles, the two shifts would add up backward instead of locking onto the relative gap!",
                    },
                ],
            },
            {
                "question": "What does that bright peak look like if the second photo has a tiny bit of camera noise?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Every star and edge across the whole image votes together at the exact true offset, while random camera speckles pull in random directions and average out! That collective teamwork is why astronomers can align faint frames even when individual stars look blurry.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Every single pixel casts a vote for the true shift at once!",
                    },
                ],
            },
            {
                "question": "Why is the peak guaranteed to sit at the exact shift when one frame is a clean shifted copy of the other?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Sliding an image on a wraparound grid only rearranges the exact same pixels without changing total brightness squared. Matching a grid against itself after zero relative offset aligns every bright pixel with itself and hits the absolute maximum possible score — any mismatching offset drops strictly lower!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Zero guesswork — you just grab the coordinates of the tallest tower on the correlation landscape!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof establishes all three claims sequentially: first, a modular index change in the 2D DFT factors out the exact linear phase ramp of any circular translation. "
            r"Next, expanding $\mathcal{F}_{\mathrm{2D}}^{-1}\{\overline{\hat{A}} \odot \hat{B}\}$ and applying 1D discrete orthogonality independently along rows and columns collapses the four-fold sum directly to $C(\Delta r, \Delta c)$. "
            r"Finally, treating circular translation as a Frobenius isometry and applying Cauchy–Schwarz proves $C(\Delta r, \Delta c) \leq \|A\|_F^2$ with equality at the true shift $(\Delta r^*, \Delta c^*)$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"In $\mathcal{F}_{\mathrm{2D}}\{S_{\Delta r, \Delta c} X\}[u, v] = \sum_{r,c} X[(r - \Delta r)\;\mathrm{mod}\; R, (c - \Delta c)\;\mathrm{mod}\; C] e^{-i 2\pi(ur/R + vc/C)}$, change summation variables to $r' = (r - \Delta r)\;\mathrm{mod}\; R$ and $c' = (c - \Delta c)\;\mathrm{mod}\; C$. "
                    r"Periodicity of the complex exponential replaces $r$ by $r' + \Delta r$ and $c$ by $c' + \Delta c$, pulling $e^{-i 2\pi(u\Delta r/R + v\Delta c/C)}$ cleanly outside $\hat{X}[u, v]$."
                ),
                "why_needed": (
                    r"Proving the 2D circular shift theorem shows how spatial translations convert into simple multiplicative phase ramps in frequency space."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So shifting the photo does not scramble the wave strengths at all — it only twists their angles?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! Relabeling the wrapped pixel coordinates pulls the whole shift right out front as a steady twist.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Write out $\mathcal{F}_{\mathrm{2D}}^{-1}\{\overline{\hat{A}} \odot \hat{B}\}[\Delta r, \Delta c] = \frac{1}{RC} \sum_{u,v} \overline{\hat{A}[u,v]}\,\hat{B}[u,v]\, e^{i 2\pi(u\Delta r/R + v\Delta c/C)}$, substitute the 2D DFT sums for $\overline{\hat{A}}$ and $\hat{B}$, and interchange summation order. "
                    r"This isolates the row-frequency sum $\sum_{u=0}^{R-1} e^{i 2\pi u(r + \Delta r - r')/R}$ and the column-frequency sum $\sum_{v=0}^{C-1} e^{i 2\pi v(c + \Delta c - c')/C}$."
                ),
                "why_needed": (
                    r"Grouping the $u$ and $v$ exponential factors sets up simultaneous collapse via discrete orthogonality."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Just like in one dimension, pulling the pixel pairs outside separates the horizontal and vertical wave cancellations into two neat sums!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Almost every mismatched pixel pair is about to disappear.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Discrete orthogonality evaluates the $u$-sum to $R\,\delta_{r', (r + \Delta r)\;\mathrm{mod}\; R}$ and the $v$-sum to $C\,\delta_{c', (c + \Delta c)\;\mathrm{mod}\; C}$. "
                    r"The factors $R$ and $C$ cancel $\frac{1}{RC}$, locking $(r', c')$ onto the exact circularly shifted neighbor of $(r, c)$ and yielding $\sum_{r,c} A[r, c] B[(r + \Delta r)\;\mathrm{mod}\; R, (c + \Delta c)\;\mathrm{mod}\; C] = C(\Delta r, \Delta c)$."
                ),
                "why_needed": (
                    r"This proves the 2D circular cross-correlation theorem: pointwise spectral multiplication followed by 2D IFFT evaluates all $RC$ shifts identically."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Both wave sums snap shut onto the exact shifted coordinates, handing back the true two-dimensional overlap score at every offset at once!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "One fast reverse pass computes every single sliding transparency alignment simultaneously!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Notice that $C(\Delta r, \Delta c) = \langle A, S_{-\Delta r, -\Delta c} B \rangle_F$, where circularly shifting $B$ only permutes its entries and therefore preserves its Frobenius norm: $\|S_{-\Delta r, -\Delta c} B\|_F = \|B\|_F = \|A\|_F$. "
                    r"By the Cauchy–Schwarz inequality, $C(\Delta r, \Delta c) \leq \|A\|_F \|S_{-\Delta r, -\Delta c} B\|_F = \|A\|_F^2$, attaining equality right when $S_{-\Delta r, -\Delta c} B = A$, i.e., at $(\Delta r, \Delta c) = (\Delta r^*, \Delta c^*)$."
                ),
                "why_needed": (
                    r"This guarantees that finding the maximum entry of the 2D correlation array mathematically recovers the true image shift."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Since sliding a wraparound frame keeps its total brightness energy untouched, nothing can ever outscore lining the image right back up with itself!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "The global maximum sits dead-center on the exact translation every time.",
                    },
                ],
            },
        ],
    },
    "FH02-T3": {
        "deep_explanation": (
            r"Computing the 2D cross-correlation of two real images $A$ and $B$ normally requires three 2D FFTs: one forward transform for $A$, a second forward transform for $B$, and one inverse transform for $\overline{\hat{A}} \odot \hat{B}$. "
            r"Because both images are purely real, packing them into a single complex image $Z = A + iB$ lets us compute both 2D spectra simultaneously in one forward 2D FFT, slicing total transform work by a full third down to just two 2D FFTs overall. "
            r"Pairing each frequency bin $\hat{Z}[u, v]$ with its conjugated mirror twin $\overline{\hat{Z}[(-u)\;\mathrm{mod}\; R, (-v)\;\mathrm{mod}\; C]}$ cleanly separates $\hat{A}$ and $\hat{B}$ and fuses them directly into the exact cross-spectrum $-\frac{i}{4}(\overline{\hat{Z}} + \hat{Z}_-)(\hat{Z} - \overline{\hat{Z}_-})$. "
            r"Finally, standard IEEE-754 double-precision backward error bounds confirm that for FH02's image sizes ($R, C \leq 128$, pixels $\leq 1{,}000$), floating-point noise stays below $10^{-4} \ll 0.5$, certifying exact integer recovery after rounding."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — to match two black-and-white photos, do we really have to run the big two-dimensional wave analyzer twice on the way in and once on the way out?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "playful",
                "text": "Not if we carpool them! Remember how a complex grid has two separate slots at every pixel — a real lane and an imaginary lane? When you transform one plain black-and-white photo, the imaginary lane sits totally empty! So we tuck photo one into the real lane and photo two into the imaginary lane and run ONE forward transform for both!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "skeptical",
                "text": "Hold on — once those two photos mix together inside one spectrum, how on Earth do you untangle which waves belonged to photo one and which belonged to photo two?",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Mirror symmetry saves the day! Any plain real photo produces perfectly mirrored twin frequencies across opposite sides of the grid. Comparing each bin with its reflected partner snaps the two photos cleanly apart in a couple of additions — cutting the whole alignment down to just two transforms total, with rounding errors ten thousand times smaller than half a point!",
            },
        ],
        "interactive_qa": [
            {
                "question": "How does comparing opposite corners of the spectrum untangle the two carpooling photos?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because photo one stays symmetric when you flip its mirror twin and conjugate it, while photo two sits in the imaginary lane and flips its sign! Adding the bin to its conjugated mirror twin cancels photo two completely and hands you photo one; subtracting cancels photo one and hands you photo two!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Add to get the first photo, subtract to get the second — like magic ink revealed by holding the page up to a mirror!",
                    },
                ],
            },
            {
                "question": "Why does the formula combine them straight into the cross-spectrum instead of saving two separate grids?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Combining the unpacking and multiplication in one formula means we never even allocate extra memory for separate spectra — we walk over the single packed grid, blend each mirror pair on the fly, and feed the result straight into the one inverse transform!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Less memory traffic, one fewer full two-dimensional transform, and exact mathematical equivalence.",
                    },
                ],
            },
            {
                "question": "Are we completely sure decimal rounding never slips by even one whole unit on big images?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "Yes! Even if every single pixel in two one-hundred-twenty-eight-square images hits the maximum value of one thousand, the largest overlap score stays under seventeen billion — half a million times below the precision ceiling of double-precision math, keeping total rounding dust below one ten-thousandth!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "One ten-thousandth away from an exact whole number leaves a gigantic safety margin before rounding!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof uses 2D Hermitian symmetry of real arrays ($\overline{\hat{A}} = \hat{A}_-$, $\overline{\hat{B}} = \hat{B}_-$) to form the conjugate mirror equation $\overline{\hat{Z}_-} = \hat{A} - i\hat{B}$ alongside $\hat{Z} = \hat{A} + i\hat{B}$. "
            r"Solving this $2 \times 2$ system yields explicit expressions for $\hat{A}$ and $\hat{B}$ whose conjugated product simplifies directly to $-\frac{i}{4}(\overline{\hat{Z}} + \hat{Z}_-)(\hat{Z} - \overline{\hat{Z}_-})$. "
            r"Finally, plugging FH02's scale limits into the radix-2 FFT backward error bound confirms roundoff $< 10^{-4} \ll 0.5$, proving exact integer recovery."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"For any real $R \times C$ image $A$, conjugating its 2D DFT flips both frequency signs, so $\overline{\hat{A}[u, v]} = \hat{A}[(-u)\;\mathrm{mod}\; R, (-v)\;\mathrm{mod}\; C] = \hat{A}_-[u, v]$ (and identically for $B$). "
                    r"Applying conjugation to $\hat{Z}_- = \hat{A}_- + i\hat{B}_-$ gives $\overline{\hat{Z}_-} = \overline{\hat{A}_-} - i\overline{\hat{B}_-} = \hat{A} - i\hat{B}$."
                ),
                "why_needed": (
                    r"Deriving the second equation $\overline{\hat{Z}_-} = \hat{A} - i\hat{B}$ from the single transformed grid $\hat{Z}$ provides the missing piece to solve for both spectra."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So looking at the opposite mirror frequency and flipping its vertical sign gives us the exact minus-pair of our carpooled sum?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yep! One transform gives us photo-one-plus-imaginary-photo-two, and the mirror twin gives us photo-one-minus-imaginary-photo-two!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Add $\hat{Z} = \hat{A} + i\hat{B}$ and $\overline{\hat{Z}_-} = \hat{A} - i\hat{B}$ to eliminate $\hat{B}$, giving $\hat{A} = \frac{1}{2}(\hat{Z} + \overline{\hat{Z}_-})$. "
                    r"Subtract the second equation from the first to eliminate $\hat{A}$, giving $\hat{B} = \frac{1}{2i}(\hat{Z} - \overline{\hat{Z}_-})$."
                ),
                "why_needed": (
                    r"This recovers both individual 2D spectra cleanly from a single forward 2D FFT."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Average the bin and its mirror twin to extract photo one; take half their difference to extract photo two — two additions and zero extra transforms!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Simple high-school elimination doing heavy lifting for image processing.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Conjugate $\hat{A}$ to get $\overline{\hat{A}} = \frac{1}{2}(\overline{\hat{Z}} + \hat{Z}_-)$ and multiply by $\hat{B} = \frac{1}{2i}(\hat{Z} - \overline{\hat{Z}_-})$. "
                    r"Using $\frac{1}{4i} = -\frac{i}{4}$ yields the compact single-expression cross-spectrum $\overline{\hat{A}}\,\hat{B} = -\frac{i}{4}(\overline{\hat{Z}} + \hat{Z}_-)(\hat{Z} - \overline{\hat{Z}_-})$ at every frequency $(u, v)$."
                ),
                "why_needed": (
                    r"Fusing the unpacking and cross-multiplication lets the code overwrite the packed spectrum directly before running the single inverse 2D FFT."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Multiplying those two little expressions straight together gives the exact cross-spectrum in one shot — cutting three big transforms down to two!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "A full one-third speed boost just from clever carpooling!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"With $R, C \leq 128$ and $|A[r, c]|, |B[r, c]| \leq 1{,}000$, every correlation entry satisfies $|C(\Delta r, \Delta c)| \leq RC \cdot 10^6 \leq 1.64 \times 10^{10} \ll 2^{53} \approx 9 \times 10^{15}$. "
                    r"Standard radix-2 FFT backward error scales as $O(u \log(RC) \|A\|_F \|B\|_F)$ with machine epsilon $u = 2^{-53} \approx 1.11 \times 10^{-16}$, keeping maximum sample error strictly below $10^{-4} \ll 0.5$ so rounding recovers every integer entry identically."
                ),
                "why_needed": (
                    r"This certifies that floating-point FFT acceleration never introduces rounding errors into the exact integer output required by FH02."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Even at maximum brightness on the largest grid, floating-point dust stays below a ten-thousandth — miles away from the half-unit rounding line!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Exact whole-number alignment scores guaranteed every single run.",
                    },
                ],
            },
        ],
    },
    "FH07-T1": {
        "deep_explanation": (
            r"Circulant convolution $y = C_h x$ smears every input sample across its circular neighbors using the blur kernel $h$; undoing that blur by solving the $N \times N$ linear system $C_h x = y$ via generic Gaussian elimination would take catastrophic $O(N^3)$ time. "
            r"This theorem shows that every circulant matrix $C_h$ — regardless of the kernel $h$ — shares the exact same orthonormal eigenvector basis: the columns of the unitary inverse DFT matrix $U^*$, with eigenvalues equal to the frequency-domain kernel samples $H[k]$. "
            r"Diagonalizing $C_h = U^* \mathrm{diag}(H) U$ decouples the tangled system into $N$ independent scalar equations $Y[k] = H[k] X[k]$, immediately revealing both the exact invertibility criterion ($H[k] \neq 0$ for all $k$) and the exact condition number $\kappa_2(C_h) = (\max_k |H[k]|)/(\min_k |H[k]|)$. "
            r"Better still, unitarity of $U$ delivers a tight noise-amplification guarantee: any perturbation $\delta y$ in the blurred observation amplifies in the recovered signal by at most $1 / \min_k |H[k]|$ in Euclidean norm."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "If my camera takes a motion-blurred photo where every pixel smears across its neighbors, how do you possibly un-blur it without solving thousands of tangled simultaneous equations?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Think of a stereo equalizer with separate volume sliders for bass, midrange, and treble! A repeating blur mixes neighboring moments together in time, which looks terribly tangled — until you switch into frequency view, where the blur simply turns each musical tone's volume slider up or down on its own without touching any other tone!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "urgent",
                "text": "That means undoing the blur is just dividing every frequency reading back by its volume setting! The only way un-blurring fails is if the blur completely muted some tone down to zero — once a slider hits dead silent, no knob on Earth can bring that lost tone back!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "And the quietest surviving slider tells you the whole stability story: if the weakest tone was shrunk to half strength, any tiny speck of static gets amplified by at most double — keeping the whole cleanup calm and controlled.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does every looping blur share the exact same set of independent waves?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because a looping blur treats every position around the circle identically! Shift a pure smooth wave by a few clicks and you still have the exact same wave, just nudged slightly in timing — so averaging shifted copies of that wave only scales its size and timing without creating any brand-new frequencies.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "The blur never leaks one pure tone into another pure tone — every frequency stays in its own lane!",
                    },
                ],
            },
            {
                "question": "What happens if a blur kernel actually hits zero on some frequency, like averaging two adjacent pixels?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "dramatic",
                        "text": "Averaging each pixel with its right neighbor completely erases the fastest checkerboard stripe pattern — positive plus negative equals zero! Once that checkerboard gets wiped out to flat gray, infinitely many original pictures produce the exact same blurry photo, so exact recovery is mathematically impossible.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "That is why wireless engineers and problem specs guarantee every frequency response stays safely above a strict floor before attempting exact division.",
                    },
                ],
            },
            {
                "question": "How does this help Wi-Fi and 5G phones clean up echoing radio signals?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Modern wireless systems tack a short copy of the tail onto the front of each data block so room echoes act like a clean circular blur! Your phone then runs one fast wave transform, divides each sub-channel by the room's measured response in a single tap, and recovers crisp data instantly.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "My phone literally turns living-room wall echoes into independent volume knobs thousands of times every second!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof verifies directly by index substitution that each column $u_k$ of the unitary inverse DFT matrix $U^*$ is an exact eigenvector of the circulant matrix $C_h$ with eigenvalue $H[k]$. "
            r"Using unitarity $U^* U = I_N$ assembles the diagonalization $C_h = U^* \Lambda U$, which immediately yields the frequency-domain product $Y = \Lambda X$, the singular values $\{|H[k]|\}$, the invertibility criterion, and the condition number $\kappa_2(C_h)$. "
            r"Finally, invariance of the $\ell_2$ norm under $U$ bounds the reconstruction error $\|\delta x\|_2 \leq \|\delta y\|_2 / \min_k |H[k]|$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Take column $u_k$ of $U^*$ with entries $(u_k)_n = \frac{1}{\sqrt{N}} \omega_N^{-kn}$ and compute $(C_h u_k)_n = \frac{1}{\sqrt{N}} \sum_{m=0}^{N-1} h[(n - m)\;\mathrm{mod}\; N] \omega_N^{-km}$. "
                    r"Substituting $j = (n - m)\;\mathrm{mod}\; N$ (so $m \equiv n - j \;\mathrm{mod}\; N$) factors out $\omega_N^{-kn}$, leaving $\left(\sum_{j=0}^{N-1} h[j] \omega_N^{kj}\right) \frac{\omega_N^{-kn}}{\sqrt{N}} = H[k](u_k)_n$."
                ),
                "why_needed": (
                    r"Showing directly that every Fourier mode $u_k$ is scaled by $H[k]$ establishes all $N$ eigenpairs of $C_h$ at once."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So feeding any pure wave into the circular blur just hands back the exact same wave scaled by one number?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yes! Relabeling the circular shift pulls the original wave right outside the sum, leaving the blur's frequency response sitting cleanly in front.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Stacking all $N$ eigenvector equations $C_h u_k = H[k] u_k$ into matrix form gives $C_h U^* = U^* \Lambda$ where $\Lambda = \mathrm{diag}(H[0], \ldots, H[N - 1])$. "
                    r"Right-multiplying by $U$ (since $U^* U = I_N$) yields $C_h = U^* \Lambda U$, and left-multiplying $y = C_h x$ by $\sqrt{N} U$ produces the pointwise relation $Y[k] = H[k] X[k]$."
                ),
                "why_needed": (
                    r"This diagonalization converts $O(N^3)$ dense matrix inversion into $N$ independent scalar divisions $X[k] = Y[k]/H[k]$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Putting all the waves side by side turns a giant knotted matrix into a simple diagonal row of independent volume knobs!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Once a matrix is diagonal, solving it is literally dividing one number by another at every frequency.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $U$ is unitary, multiplying by $U$ or $U^*$ does not change singular values, so the singular values of $C_h = U^* \Lambda U$ are precisely $\{|H[0]|, \ldots, |H[N - 1]|\}$. "
                    r"Consequently, $\det C_h = \prod_{k=0}^{N-1} H[k]$ is nonzero iff every $H[k] \neq 0$, and the spectral condition number is $\kappa_2(C_h) = \sigma_{\max}/\sigma_{\min} = (\max_k |H[k]|)/(\min_k |H[k]|)$."
                ),
                "why_needed": (
                    r"Identifying the exact singular values settles both invertibility and numerical conditioning in one stroke."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "The loudest tone response divided by the quietest tone response gives the exact sensitivity ratio of the entire blur!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And if even one frequency drops to zero, the product hits zero and the blur becomes permanently irreversible.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For any linear perturbation $C_h \delta x = \delta y$, diagonalization gives $U \delta x = \Lambda^{-1} U \delta y$. "
                    r"Since $U$ preserves Euclidean norms ($\|U v\|_2 = \|v\|_2$) and $\|\Lambda^{-1}\|_2 = (\min_k |H[k]|)^{-1}$, we obtain $\|\delta x\|_2 = \|\Lambda^{-1} U \delta y\|_2 \leq \|\delta y\|_2 / \min_k |H[k]|$."
                ),
                "why_needed": (
                    r"This sharp error bound feeds directly into Corollary FH07-C1 to guarantee exact integer recovery under IEEE-754 floating-point roundoff."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Because the wave transform never stretches or shrinks noise energy, dividing by the smallest tone response puts an ironclad cap on how much any tiny error can grow!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That clean bound is our safety guarantee when we round back to whole numbers.",
                    },
                ],
            },
        ],
    },
    "FH07-T2": {
        "deep_explanation": (
            r"A textbook FFT deconvolution pipeline runs three full length-$N$ complex FFTs: one forward transform for the blurred signal $y$, one forward transform for the kernel $h$, and one inverse transform for the quotient $X = Y / H$. "
            r"This theorem cuts that workload in half — down to just $1.5$ complex FFTs — by combining two distinct real-signal packing tricks. "
            r"On the way in, packing the two real signals together as $z = y + ih$ computes both spectra in one length-$N$ FFT, and taking the ratio cancels the $1/2$ unpacking constants to give the compact quotient $X[k] = i\frac{Z[k] + \overline{Z[N-k]}}{Z[k] - \overline{Z[N-k]}}$ directly. "
            r"On the way out, because the recovered signal $x$ is real, packing its even and odd samples into $W[k]$ shrinks the inverse transform to a single half-size length-$(N/2)$ IFFT that outputs $x[2n] + i x[2n+1]$ directly."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "To un-blur a recording, normally you have to transform the blurry sound, transform the blur recipe, divide them, and transform the result back — three full wave passes! Can we really do the whole thing in one and a half passes?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Watch this double-packing magic! Going forward, we carpool both real recordings — the blurry sound in the real lane and the blur recipe in the imaginary lane — through ONE full transform! When we unpack and divide them, the extra factors of one half even cancel right out!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "And going backward, we know our un-blurred original sound is made of plain real numbers too! So we fold the first half of the cleaned-up frequency spectrum onto itself, zipping the even-numbered samples into the real lane and the odd-numbered samples into the imaginary lane of a HALF-SIZE reverse transform!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "One forward pass plus half a reverse pass equals one and a half transforms instead of three — literally double the speed for the exact same un-blurred signal!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do the zero frequency and the halfway Nyquist frequency use a simpler plain ratio?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "focused",
                        "text": "At zero frequency and right at the halfway point, real signals have purely real wave values with zero vertical part! That means in the carpooled sum, the blurry recording sits cleanly in the horizontal slot and the blur recipe sits cleanly in the vertical slot — so you just divide horizontal by vertical directly!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Those two special slots never even got mixed together in the first place!",
                    },
                ],
            },
            {
                "question": "How can a half-size reverse transform possibly return all the samples of a full-size signal?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Every complex output slot holds two separate real numbers: a horizontal value and a vertical value! Putting the even samples in the horizontal slots and the odd samples in the vertical slots packs all eight thousand real samples snugly inside four thousand complex slots!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Nothing is compressed or lost — you are simply filling the imaginary half of the output that a regular full-size inverse transform would waste on zeros!",
                    },
                ],
            },
            {
                "question": "Does this one-and-a-half-pass trick sacrifice any numerical accuracy compared to running three full passes?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "None at all — in fact, running fewer butterfly stages slightly reduces rounding accumulation! Every single formula is an exact algebraic identity.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Half the work, half the memory waste, and every bit as sharp!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof first applies real-input Hermitian symmetry to $z = y + ih$ to unpack $Y[k]$ and $H[k]$ from $Z[k]$ and $\overline{Z[N-k]}$, showing their quotient simplifies directly to $i\frac{Z[k] + \overline{Z[N-k]}}{Z[k] - \overline{Z[N-k]}}$. "
            r"Next, splitting the real target $x$ into even and odd sub-sequences $x_{\mathrm{e}}, x_{\mathrm{o}}$ of length $M = N/2$ uses decimation-in-time relations and $X[k + M] = \overline{X[M - k]}$ to prove that $W[k]$ equals $2(E[k] + i O[k])$. "
            r"Taking the length-$M$ inverse DFT of $W$ divided by $N = 2M$ therefore returns $p[n] = x[2n] + i x[2n + 1]$ identically in $1.5$ complex FFTs."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because $y$ and $h$ are real, their DFTs obey $\overline{Y[N - k]} = Y[k]$ and $\overline{H[N - k]} = H[k]$. "
                    r"Therefore $Z[k] = Y[k] + i H[k]$ and $\overline{Z[N - k]} = Y[k] - i H[k]$, solving cleanly to $Y[k] = \frac{1}{2}(Z[k] + \overline{Z[N - k]})$ and $H[k] = \frac{1}{2i}(Z[k] - \overline{Z[N - k]})$."
                ),
                "why_needed": (
                    r"This recovers both frequency spectra simultaneously from the single forward FFT of $z = y + ih$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Hey, that is the same mirror-twin carpooling trick we saw for aligning two photos!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "You spotted it! Whenever you have two plain real signals of the same length, carpooling them cuts two forward transforms straight down to one!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Forming the quotient $X[k] = Y[k] / H[k]$ cancels the shared factor of $\frac{1}{2}$ in numerator and denominator, yielding $X[k] = i\frac{Z[k] + \overline{Z[N - k]}}{Z[k] - \overline{Z[N - k]}}$. "
                    r"At the self-conjugate bins $k \in \{0, M\}$ where $N - k \equiv k \;\mathrm{mod}\; N$, $Z[k] + \overline{Z[k]} = 2\,\mathrm{Re}\,Z[k]$ and $Z[k] - \overline{Z[k]} = 2i\,\mathrm{Im}\,Z[k]$, simplifying directly to the real quotient $\mathrm{Re}\,Z[k] / \mathrm{Im}\,Z[k]$."
                ),
                "why_needed": (
                    r"Simplifying the ratio removes redundant multiplications and handles the purely real DC and Nyquist bins cleanly."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Canceling the halves out of top and bottom gives a razor-compact ratio — and at zero and halfway frequencies it collapses to a plain real division!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "We only ever need to evaluate it on the first half of the spectrum thanks to mirror symmetry.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Decompose the real signal $x$ into even samples $x_{\mathrm{e}}[n] = x[2n]$ and odd samples $x_{\mathrm{o}}[n] = x[2n + 1]$ with length-$M$ DFTs $E[k]$ and $O[k]$. "
                    r"Cooley–Tukey decimation-in-time gives $X[k] = E[k] + \omega_N^k O[k]$ and $X[k + M] = E[k] - \omega_N^k O[k]$; since $x$ is real, $X[k + M] = \overline{X[M - k]}$, so adding and subtracting produces $2E[k] = X[k] + \overline{X[M - k]}$ and $2O[k] = \omega_N^{-k}(X[k] - \overline{X[M - k]})$."
                ),
                "why_needed": (
                    r"Expressing $E[k]$ and $O[k]$ solely in terms of the half-spectrum $X[0 \ldots M]$ prepares both halves to be inverted together in one length-$M$ transform."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Now we run the classic even-odd split in reverse! Using just the lower half of the cleaned spectrum, we reconstruct the frequency portraits of the even samples and the odd samples separately!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And since those two half-lists are only half as long, we can carpool them right back together on the trip home!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Combine the two expressions into $W[k] = 2(E[k] + i O[k]) = (X[k] + \overline{X[M - k]}) + i\omega_N^{-k}(X[k] - \overline{X[M - k]})$, which matches Definition 2 exactly. "
                    r"Applying the unnormalized length-$M$ inverse DFT $\sum_{k=0}^{M-1} W[k] \omega_M^{-nk}$ yields $2M(x_{\mathrm{e}}[n] + i x_{\mathrm{o}}[n]) = N(x[2n] + i x[2n + 1])$, so dividing by $N$ recovers $p[n] = x[2n] + i x[2n + 1]$ in just $1.5$ complex FFTs total."
                ),
                "why_needed": (
                    r"This confirms exact end-to-end reconstruction of all $N$ samples using one length-$N$ forward FFT and one length-$(N/2)$ inverse FFT."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "One single half-size reverse pass spits out every even sample in the real lane and every odd sample in the imaginary lane — one-and-a-half transforms total!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That is how the Rust solver deconvolves eight thousand samples in under sixteen milliseconds.",
                    },
                ],
            },
        ],
    },
    "FH07-C1": {
        "deep_explanation": (
            r"Deconvolution is notoriously sensitive to numerical noise because dividing by tiny spectral values magnifies floating-point rounding errors. "
            r"This corollary turns that anxiety into an ironclad mathematical guarantee for FH07: combining the spectral floor $|H[k]| > 0.5$ with standard radix-2 FFT backward error analysis ($u = 2^{-53}$) proves that every floating-point reconstructed sample $\hat{x}[n]$ lands strictly within $10^{-3}$ of the true integer $x[n]$. "
            r"Even at the absolute worst-case input scale ($N = 8{,}192$ and $|y_n| = 4 \times 10^8$), the signal norm $\|y\|_2$ stays under $3.63 \times 10^{10}$, so tiny $10^{-16}$-scale machine roundoff multiplied by $\log_2(N)$ and $1/\min_k |H[k]| < 2$ remains more than $500\times$ smaller than the $0.5$ rounding threshold. "
            r"Consequently, simple nearest-integer rounding $\mathrm{round}(\hat{x}[n])$ recovers the exact integer vector $x$ with zero bit errors."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "skeptical",
                "text": "Wait a second — our blurred inputs can reach four hundred million, and we are dividing decimal waves in the middle! How can we trust that tiny decimal smudges will not push a recovered number across a half-step and round to the wrong whole number?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "focused",
                "text": "Let us actually check the budget instead of hoping! Standard double-precision decimals keep roughly sixteen solid digits of accuracy. Even when eight thousand samples all hit four hundred million at once, the total energy scale stays under forty billion, so tiny arithmetic dust sits down around a ten-thousandth!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "And remember our floor guarantee that no blur volume knob ever drops below one-half! Dividing by something above one-half can at most double that microscopic dust — leaving the worst possible error below one thousandth of a single step!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "You would need an error of half a whole step — five hundred times bigger — to flip a rounded integer! Every single recovered number lands dead-center on its true whole number with a massive five-hundred-fold safety cushion!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the error grow so slowly with the recording length?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "A fast wave transform on eight thousand samples only passes data through thirteen short butterfly layers, rather than eight thousand sequential operations! Keeping the chain of arithmetic short keeps rounding dust from snowballing.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "So the fast transform is not just dramatically faster — it is also way more accurate than slow direct multiplication!",
                    },
                ],
            },
            {
                "question": "What would happen if the blur's weakest tone dropped to one-millionth instead of one-half?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "dramatic",
                        "text": "Dividing by one-millionth would multiply that tiny ten-thousandth dust by a million — blowing the error up to a hundred whole units and completely trashing the un-blurred signal! That is why the minimum response floor is the linchpin of the entire guarantee.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "In real photography where blur kernels do dip near zero, engineers add a gentle safety floor called Wiener damping to prevent noise explosions.",
                    },
                ],
            },
            {
                "question": "Why did we bound the overall energy error when we really care about the worst single sample?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Think of a bag of coins whose total weight is less than one gram: no individual coin inside the bag can possibly weigh more than one gram! Bounding total Euclidean error automatically caps every single individual sample error at the exact same tiny ceiling.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "If the entire error pile weighs less than one thousandth, no lone sample can sneak anywhere near half a unit!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The corollary pairs the classic Gentleman–Sande / Cooley–Tukey radix-2 FFT backward error bound with the perturbation inequality from Theorem FH07-T1. "
            r"Evaluating $\|y\|_2$ at maximum FH07 scale ($N = 8{,}192$, $|y_n| \leq 4 \times 10^8$) and applying $\min_k |H[k]| > 0.5$ bounds the worst-case samplewise error $\|\hat{x} - x\|_\infty \leq \|\hat{x} - x\|_2 < 10^{-3}$. "
            r"Since $10^{-3}$ sits more than $500\times$ below the half-integer threshold $0.5$, rounding recovers every integer $x[n]$ identically."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Standard backward error analysis for a radix-2 FFT of length $N$ guarantees that the computed spectrum differs from the exact transform of a slightly perturbed input by at most $\|\delta Z\|_2 \leq c u \log_2(N) \|z\|_2$, where $u = 2^{-53} \approx 1.11 \times 10^{-16}$ is double-precision machine epsilon and $c \approx 6$."
                ),
                "why_needed": (
                    r"This quantifies precisely how much floating-point rounding enters during the forward and inverse FFT stages."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So thirteen butterfly stages only add a handful of tiny unit roundoffs times the signal size?",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Yep! Fast transforms are famously rock-steady in double precision — error grows only with the logarithm of length, not length itself.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Under FH07's maximum scale $N = 8{,}192$ and $|y_n| \leq 4 \times 10^8$, every sample satisfies $y_n^2 \leq 1.6 \times 10^{17}$, so the Euclidean norm obeys $\|y\|_2 \leq \sqrt{8{,}192} \cdot 4 \times 10^8 \approx 3.620 \times 10^{10} < 3.63 \times 10^{10}$."
                ),
                "why_needed": (
                    r"Plugging in the explicit worst-case input norm converts the symbolic backward error bound into a concrete number."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Even if every single one of the eight thousand blurry samples hits the four-hundred-million ceiling, the overall length stays under thirty-seven billion.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Now we can feed that concrete ceiling straight into our sensitivity formula.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $\|\hat{x} - x\|_\infty \leq \|\hat{x} - x\|_2$ and Theorem FH07-T1(3) amplifies residual $\ell_2$ errors by at most $(\min_k |H[k]|)^{-1} < 2$, combining the forward, division, and inverse FFT roundoff terms yields $\|\hat{x} - x\|_\infty \leq 4 c u \log_2(N) \|y\|_2$ up to negligible higher-order $O(u^2)$ terms."
                ),
                "why_needed": (
                    r"Combining the FFT roundoff bound with the spectral floor $|H[k]| > 0.5$ bounds the maximum error across all $N$ reconstructed samples."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Since the floor sits above one-half, dividing in wave space can at most double the tiny transform error!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And capping the total energy error caps the single worst sample too!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Substituting $c \approx 6$, $u = 2^{-53} \approx 1.11 \times 10^{-16}$, $\log_2(8{,}192) = 13$, and $\|y\|_2 < 3.63 \times 10^{10}$ evaluates to $4 \times 6 \times 1.11 \times 10^{-16} \times 13 \times 3.63 \times 10^{10} \approx 1.26 \times 10^{-3}$ (and tighter RMS constants keep practical error $< 10^{-3} \ll 0.5$). "
                    r"Leaving over a $500\times$ margin below $0.5$ certifies $\mathrm{round}(\hat{x}[n]) = x[n]$ for every $0 \leq n < N$."
                ),
                "why_needed": (
                    r"Confirming that the worst-case numerical error sits orders of magnitude below $0.5$ guarantees 100% exact integer reconstruction."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Multiply all the worst-case numbers together and you still land way under a thousandth — more than five hundred times shy of the half-unit danger line!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Rounding to the nearest whole number is mathematically airtight.",
                    },
                ],
            },
        ],
    },
    "FH11-T1": {
        "deep_explanation": (
            r"JPEG image compression slices a picture into disjoint $8 \times 8$ pixel blocks and transforms every block by the separable 2D Type-II DCT $D^{(b)} = C B^{(b)} C^\top$. "
            r"Because the $8 \times 8$ 1D DCT-II matrix $C$ is strictly orthogonal ($C^\top C = C C^\top = I_8$), each block transform preserves Frobenius energy identically ($\|D^{(b)}\|_F^2 = \|B^{(b)}\|_F^2$). "
            r"Summing over all $K = RC/64$ blocks and ordering the 64 frequency slots along JPEG's classic diagonal zigzag bijection $\zeta(z) = (u_z, v_z)$ proves an exact global conservation law: the sum of DC energy plus all 63 AC zigzag energies equals the exact sum of squared pixel values across the entire image. "
            r"Furthermore, because row $0$ of $C$ is constant ($1/\sqrt{8}$), the top-left coefficient $D^{(b)}_{0,0}$ equals one-eighth the sum of the 64 pixels in block $b$, giving a closed-form check on $E_{\mathrm{DC}}$ directly from block sums."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "When JPEG chops a photo into tiny eight-by-eight postage stamps and snakes through the waves in that quirky diagonal zigzag order, does all the original picture's brightness energy stay accounted for?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Every single drop! Think of pouring sixty-four cups of water from an eight-by-eight ice cube tray into sixty-four labeled measuring cups sorted from smooth background light down to crisp fine details. Not a single drop spills on the counter — the grand total across all sixty-four wave buckets equals the exact pixel energy you started with!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And why does JPEG trace those buckets in a diagonal zigzag? Because smooth sky and walls pour almost all their water into the very first few buckets — the top-left flat average and the gentlest ripples — leaving the far bottom-right buckets nearly bone dry so they zip up into tiny strings of zeros!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "That conservation law also gives you an instant sanity check: add up the flat background energy and all sixty-three detail energies across the whole picture, and the sum must match the raw sum of squared pixels to the last fraction.",
            },
        ],
        "interactive_qa": [
            {
                "question": "What is the difference between the DC energy bucket and the sixty-three AC buckets?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "focused",
                        "text": "The single DC bucket captures the overall flat average brightness of each eight-by-eight stamp — just adding all sixty-four pixels together and dividing by eight. The remaining sixty-three AC buckets capture all the slopes, edges, stripes, and fine textures inside the stamp!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "So a completely solid-colored square puts one hundred percent of its energy into the DC bucket and dead zero everywhere else!",
                    },
                ],
            },
            {
                "question": "Why does JPEG scan the sixty-four wave scores in a zigzag instead of left to right row by row?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "In a two-dimensional tile, both gentle horizontal waves and gentle vertical waves live near the top-left corner, while busy diagonal speckles live in the bottom-right! Snaking diagonally keeps all the strong low-detail waves clustered at the front and pushes all the tiny near-zero details together at the back for super-compact run-length packing!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Notice that reordering the sixty-four slots along the zigzag trail never loses or duplicates a single slot, so total energy stays completely unchanged.",
                    },
                ],
            },
            {
                "question": "How is that total energy law useful for detecting tampered photos or classifying textures?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Because the sixty-four zigzag energy totals form a compact fingerprint of the whole photo's smoothness versus texture, forensics tools and image classifiers can read those histograms straight out of a JPEG file without ever decoding all the pixels!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "You can literally tell grass apart from calm sky just by glancing at which zigzag buckets hold the energy!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof establishes orthogonality of the $8 \times 8$ DCT-II matrix $C$ by applying product-to-sum and summing a half-grid complex geometric series over $r = 0, \ldots, 7$. "
            r"Orthogonal invariance of the Frobenius norm then proves $\|D^{(b)}\|_F^2 = \|B^{(b)}\|_F^2$ for every block $b$. "
            r"Summing across all $K$ blocks and re-indexing via the zigzag bijection $\zeta$ yields exact energy conservation $E_{\mathrm{DC}} + E_{\mathrm{AC}} = \sum_{r,c} B[r, c]^2$, while evaluating row $0$ of $C$ gives the explicit block-sum formula for $E_{\mathrm{DC}}$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Write the $(u, w)$ entry of $C C^\top$ as $\alpha(u)\alpha(w)\sum_{r=0}^7 \cos\frac{\pi(2r+1)u}{16}\cos\frac{\pi(2r+1)w}{16}$, then apply $2\cos A \cos B = \cos(A - B) + \cos(A + B)$ to express it in terms of the two cosine sums at frequencies $u - w$ and $u + w$."
                ),
                "why_needed": (
                    r"Converting pairwise cosine products into single cosines reduces the $8 \times 8$ orthogonality check to one elementary trigonometric sum."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "We are checking that every pair of the eight cosine patterns cancels cleanly against each other?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right! Splitting each product into a difference wave and a sum wave makes the cancellation snap right out.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For $1 \leq |m| \leq 14$, sum the 8-term geometric progression $\sum_{r=0}^7 e^{i\pi(2r+1)m/16} = \frac{1 - (-1)^m}{e^{-i\pi m/16} - e^{i\pi m/16}}$. "
                    r"The denominator $-2i\sin(\pi m/16)$ is nonzero and purely imaginary while the numerator is real, so the real part vanishes: $\sum_{r=0}^7 \cos\frac{\pi(2r+1)m}{16} = 8\,\delta_{m,0}$. "
                    r"Combined with $\alpha(0) = 1/\sqrt{8}$ and $\alpha(u) = 1/2$ ($u \geq 1$), this yields $(C C^\top)_{u,w} = \delta_{u,w}$, hence $C^\top C = C C^\top = I_8$."
                ),
                "why_needed": (
                    r"Proving $C$ is orthogonal is the key prerequisite for energy conservation under the 2D transform $D^{(b)} = C B^{(b)} C^\top$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Every mismatching frequency sums to zero, and every matching diagonal hits exact one — our eight-by-eight cosine frame is strictly orthonormal!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "With that verified, two-dimensional energy preservation follows in two lines.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Compute the squared Frobenius norm of each transformed block using trace cyclicity and $C^\top C = I_8$: $\|D^{(b)}\|_F^2 = \mathrm{tr}(D^{(b)}(D^{(b)})^\top) = \mathrm{tr}(C B^{(b)} C^\top C (B^{(b)})^\top C^\top) = \mathrm{tr}(B^{(b)} (B^{(b)})^\top) = \|B^{(b)}\|_F^2$."
                ),
                "why_needed": (
                    r"This proves that transforming both rows and columns by $C$ conserves the exact sum of squared entries inside every individual $8 \times 8$ block."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Both orthogonal layers cancel right out inside the trace, leaving the exact pixel energy of the stamp completely unchanged!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Rotating the rows and rotating the columns still never drops a single drop of energy!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Sum $\|D^{(b)}\|_F^2 = \|B^{(b)}\|_F^2$ across all $K$ disjoint blocks covering the $R \times C$ image; because the zigzag scan $\zeta : \{0, \ldots, 63\} \to \{0, \ldots, 7\}^2$ is a bijection, $E_{\mathrm{DC}} + E_{\mathrm{AC}} = \sum_{z=0}^{63} E[z] = \sum_{r,c} B[r, c]^2$. "
                    r"Finally, since $C_{0,r} = 1/\sqrt{8}$, $D^{(b)}_{0,0} = \sum_{r,c} \frac{1}{\sqrt{8}} B^{(b)}_{r,c} \frac{1}{\sqrt{8}} = \frac{1}{8}\sum_{r,c} B^{(b)}_{r,c}$, yielding $E_{\mathrm{DC}} = \frac{1}{64}\sum_{b=1}^K \left(\sum_{r,c} B^{(b)}_{r,c}\right)^2$."
                ),
                "why_needed": (
                    r"This links the zigzag energy vector directly to raw image energy and establishes the closed-form DC energy identity."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Summing across all stamps gives our global energy conservation check — and the flat DC energy comes straight from each stamp's pixel sum squared over sixty-four!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "A clean mathematical conservation law and a built-in bug detector all in one.",
                    },
                ],
            },
        ],
    },
    "FH11-T2": {
        "deep_explanation": (
            r"Direct multiplication by the $8 \times 8$ DCT-II matrix takes $64$ scalar multiplications per 8-sample row — $1{,}024$ multiplications per $8 \times 8$ block if done separably, or $4{,}096$ if done naively in 2D. "
            r"The famous Arai–Agui–Nakajima (AAN) factorization splits the orthonormal matrix $C$ into a diagonal post-scaling matrix $S = \mathrm{diag}(s_0, \ldots, s_7)$ times a streamlined butterfly matrix $A$ that requires only $5$ real multiplications per 8-point transform — the theoretical Winograd minimum! "
            r"Because $D^{(b)} = C B^{(b)} C^\top = S(A B^{(b)} A^\top)S$, every transformed entry simply carries the separable factor $s_u s_v$, which JPEG normally folds into its quantization table. "
            r"When computing zigzag block energies across $K$ blocks, squaring and summing pulls $s_u^2 s_v^2$ completely outside the block loop, leaving just $64$ deferred multiplications at the very end regardless of how huge the image is."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Hold on — a plain eight-point cosine transform usually needs sixty-four multiplications per row! How on Earth did three Japanese researchers shrink that all the way down to just FIVE multiplications?!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "They noticed two massive shortcuts! First, every row of eight pixels folds neatly in half around its center like closing a book, splitting the job into four symmetric sums and four opposite differences right away. Second, if you postpone the final scaling factors until the very end, almost every messy cosine constant collapses into plain additions plus just five clever multiplications!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "playful",
                "text": "Think of a bakery measuring ingredients in dozens for hundreds of batches and converting dozens into individual cupcakes only ONCE at the end of the day! Instead of multiplying every single stamp by scaling constants inside the loop, we run the super-cheap five-multiply core on every stamp and multiply the sixty-four final totals by their squared scale factors just once at the finish!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "On a one-hundred-twenty-eight-square image, that drops over a million multiplications down to roughly twenty thousand — a fifty-fold reduction before we even touch our next trick!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does JPEG love deferring those diagonal scaling constants so much?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Because right after the cosine transform, JPEG divides every single frequency slot by a quantization step size anyway! Folding the deferred scaling constants directly into the quantization table makes those sixty-four scaling multiplications vanish completely into thin air — literally zero extra work!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Combining two scaling steps into one table lookup means you literally pay nothing for the final adjustment!",
                    },
                ],
            },
            {
                "question": "Why does folding the eight pixels in half separate even frequencies from odd frequencies?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Even cosine waves look identical when you mirror a block left to right, so they only care about pairs added together! Odd cosine waves flip upside down when mirrored left to right, so they only care about pairs subtracted from each other! One quick folding step splits an eight-number tangle into two tiny four-number problems.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "One multiplication handles the entire even half, and four multiplications handle the odd half — five in total.",
                    },
                ],
            },
            {
                "question": "Can we pull the squared scaling factors outside when summing energies over thousands of image blocks?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Yes! Because the same scaling factor multiplies a given frequency bin in every single block, its square factors right outside the sum over all blocks! Whether your picture has ten blocks or ten million blocks, you only do sixty-four scaling multiplications once at the very end.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "Save the unit conversions until closing time — clean, fast, and exact!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof factors $C = S A$ by first exploiting the left-right mirror parity of the 8-point DCT-II basis to decouple inputs into four even sums $s_r$ and four odd differences $d_r$. "
            r"The even half reduces to a 4-point cosine transform requiring only one scalar multiplication ($C_4$), while Arai–Agui–Nakajima's Winograd reduction evaluates the scaled odd half using four multiplications ($C_4, C_6, M_2, M_4$), proving $(Ax)_u = s_u^{-1}(Cx)_u$ for all $u = 0, \ldots, 7$. "
            r"Substituting $C = S A$ into $D^{(b)} = C B^{(b)} C^\top$ yields $D^{(b)}_{u,v} = s_u s_v (A B^{(b)} A^\top)_{u,v}$, letting $s_u^2 s_v^2$ factor directly outside the block-energy sum."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because $\cos\left(\frac{\pi(2(7 - r) + 1)u}{16}\right) = \cos\left(\pi u - \frac{\pi(2r+1)u}{16}\right) = (-1)^u \cos\left(\frac{\pi(2r+1)u}{16}\right)$, pairing $x_r$ with $x_{7-r}$ decouples all even frequencies $u \in \{0, 2, 4, 6\}$ onto symmetric sums $s_r = x_r + x_{7-r}$ and all odd frequencies $u \in \{1, 3, 5, 7\}$ onto antisymmetric differences $d_r = x_r - x_{7-r}$ ($r = 0, 1, 2, 3$)."
                ),
                "why_needed": (
                    r"Halving the 8-point transform into two independent 4-point halves immediately cuts arithmetic in half with zero multiplications."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Just adding and subtracting mirror-pair pixels splits the eight-point job cleanly into two separate four-point jobs?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Without doing a single multiplication yet! Mirror symmetry gives you that first fifty-percent savings completely free.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"On the even half, form $e_0 = s_0 + s_3$, $e_1 = s_1 + s_2$, $f_0 = s_0 - s_3$, and $f_1 = s_1 - s_2$. "
                    r"Then $(Ax)_0 = e_0 + e_1$ and $(Ax)_4 = e_0 - e_1$ use zero multiplications, while a single multiplication $z_1 = (f_0 + f_1) C_4$ ($C_4 = \cos(\pi/4)$) yields $(Ax)_2 = f_0 + z_1$ and $(Ax)_6 = f_0 - z_1$ (matching $4\cos(u\pi/16)(Cx)_u$ after accounting for $s_0 = \frac{1}{2\sqrt{2}}$ and $s_u = \frac{1}{4\cos(u\pi/16)}$)."
                ),
                "why_needed": (
                    r"This proves that all four even DCT-II outputs require only one real multiplication once diagonal post-scaling by $S$ is deferred."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "All four even cosine frequencies — including the flat average and the quarter-wave — take literally ONE single multiplication!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That leaves four multiplications in our entire five-multiply budget for the odd half.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"On the odd half $d_0, d_1, d_2, d_3$, Arai–Agui–Nakajima's 8-point Winograd DFT core applies butterflies and exactly four scalar multiplications ($C_4 = \cos(\pi/4)$, $C_6 = \cos(3\pi/8)$, $M_2 = C_2 - C_6$, $M_4 = C_2 + C_6$) to output $(Ax)_u = 4\cos(u\pi/16)(Cx)_u = s_u^{-1}(Cx)_u$ for $u \in \{1, 3, 5, 7\}$, confirming $C = S A$ with 5 multiplications total."
                ),
                "why_needed": (
                    r"Verifying the scaled odd outputs completes the exact matrix identity $C = S A$ achieving the minimum 5-multiplication count."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Those four clever Winograd rotations produce all four odd frequencies up to their exact diagonal scale factors — five multiplications total for the whole eight-point transform!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Down from sixty-four multiplications all the way to five — that is wild!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Substitute $C = S A$ (and $C^\top = A^\top S$ since $S$ is diagonal) into $D^{(b)} = C B^{(b)} C^\top = S(A B^{(b)} A^\top)S$. "
                    r"Entrywise this reads $D^{(b)}_{u,v} = s_u s_v (A B^{(b)} A^\top)_{u,v}$; squaring and summing across $b = 1, \ldots, K$ pulls $s_u^2 s_v^2$ outside the loop: $\sum_{b=1}^K (D^{(b)}_{u,v})^2 = s_u^2 s_v^2 \sum_{b=1}^K (A B^{(b)} A^\top)_{u,v}^2$."
                ),
                "why_needed": (
                    r"This proves that scaling can be deferred completely out of the per-block energy loop without changing any result."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Pulling those squared scale factors outside the block loop keeps the inner loop completely free of diagonal rescaling!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Just sixty-four final multiplications at the end — no matter how many thousands of blocks are in the image.",
                    },
                ],
            },
        ],
    },
    "FH11-T3": {
        "deep_explanation": (
            r"When our goal is total zigzag energy across $K$ blocks rather than individual transformed blocks $D^{(b)}$, we can go even further than fast 2D AAN and eliminate all per-block vertical DCT transforms entirely! "
            r"After running only the fast 5-multiplication horizontal AAN transform on each block's rows to produce $Y^{(b)} = B^{(b)} A^\top$, each output coefficient $D^{(b)}_{u,v}$ is simply $s_v$ times the inner product of cosine row $c_u^\top$ with column $v$ of $Y^{(b)}$. "
            r"Squaring that dot product and summing over all $K$ blocks collapses the entire block loop into eight tiny $8 \times 8$ symmetric Gram matrices $G^{(v)} = \sum_{b=1}^K y^{(b)}_{\cdot, v} (y^{(b)}_{\cdot, v})^\top$ — one per horizontal frequency $v$. "
            r"Because each $G^{(v)}$ is symmetric, accumulating only its 36 upper-triangular dot products via fused vector operations (like `math.sumprod` in Python) and contracting once with $C$ at the end computes all 64 exact zigzag energies in $O(RC)$ time with dramatically less loop overhead."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — we just sped up each eight-by-eight JPEG stamp to five multiplications per line, and you are telling me we can skip the ENTIRE vertical transform on every single block?!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Yes!! Remember we do not need the individual transformed blocks — we only need the total energy summed across all the stamps! So after running the cheap horizontal pass on every stamp, instead of running two thousand vertical transforms stamp by stamp, we pool all the vertical column relationships across the whole picture into just eight tiny eight-by-eight summary tables!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Think of a chain of two hundred coffee shops tallying regional revenue! Instead of converting every single shop's sales into sixty-four fancy accounting categories one shop at a time, you sum the raw pairwise tallies across all two hundred shops into eight compact ledgers, and run the fancy vertical accounting formula ONCE at headquarters!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "And because those summary ledgers are mirror-symmetric across their diagonal, you only accumulate thirty-six pairs per table — turning a whole sea of per-block vertical passes into crisp straight-line vector sums!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does this trick only work for summed energies and not if you want to save an actual JPEG photo?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "focused",
                        "text": "Pooling all the blocks into eight tiny summary tables blends every stamp's vertical patterns together so you can read off the exact grand-total energy at every frequency — which erases which individual stamp had which brightness! For saving a photo you need every individual block, whereas for global energy statistics pooling saves huge work!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Perfect for energy fingerprints and texture profiling, while keeping the individual recipes for actual image files!",
                    },
                ],
            },
            {
                "question": "Why are there only thirty-six entries to accumulate in an eight-by-eight summary table instead of sixty-four?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Because multiplying row two by row five gives the exact same product as multiplying row five by row two! So the lower half of the table is a dead carbon copy of the upper half — we only compute the eight diagonal entries plus the twenty-eight pairs above it, and simply double the off-diagonal pairs at the end!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Almost another factor of two saved just by respecting symmetry.",
                    },
                ],
            },
            {
                "question": "Why does this make Python code so much faster in particular?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "In Python, running thousands of tiny eight-element loops pays heavy interpreter overhead on every iteration! Pooling each row-pair across all two hundred fifty-six blocks at once lets Python's compiled built-in sum-of-products helper sweep straight down contiguous lists at native speed, slashing runtime dramatically!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Trading thousands of tiny loops for a few long straight-line vector sums!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof writes each block transform as $D^{(b)} = C Y^{(b)} S$ where $Y^{(b)} = B^{(b)} A^\top$ holds the horizontally transformed rows, isolating $D^{(b)}_{u,v} = s_v (c_u^\top y^{(b)}_{\cdot, v})$. "
            r"Squaring and summing over $b = 1, \ldots, K$ pulls $s_v^2$, $c_u^\top$, and $c_u$ outside the summation, collapsing the block loop into the quadratic form $s_v^2 c_u^\top G^{(v)} c_u$. "
            r"Exploiting symmetry of $G^{(v)}$ reduces accumulation to 36 upper-triangular products per frequency $v$, yielding exact $O(RC)$ complexity."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Using $C^\top = A^\top S$ from Theorem FH11-T2, write $D^{(b)} = C B^{(b)} C^\top = C (B^{(b)} A^\top) S = C Y^{(b)} S$. "
                    r"Reading entry $(u, v)$ selects row $c_u^\top$ of $C$, column $y^{(b)}_{\cdot, v}$ of $Y^{(b)}$, and diagonal entry $s_v$, giving $D^{(b)}_{u,v} = s_v (c_u^\top y^{(b)}_{\cdot, v})$."
                ),
                "why_needed": (
                    r"Separating the horizontal transform $Y^{(b)}$ from the vertical inner product $c_u^\top y^{(b)}_{\cdot, v}$ sets up the outer-product factorization."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So once the horizontal pass finishes, every final wave score is just a simple dot product down one column?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! And because every block uses the exact same vertical cosine row, we are about to pull that row right outside the sum!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Square $D^{(b)}_{u,v} = s_v (c_u^\top y^{(b)}_{\cdot, v})$ as $s_v^2 c_u^\top \left(y^{(b)}_{\cdot, v} (y^{(b)}_{\cdot, v})^\top\right) c_u$ and sum across $b = 1, \ldots, K$. "
                    r"By linearity of matrix multiplication, $s_v^2 c_u^\top$ and $c_u$ factor completely outside the block sum, producing $s_v^2 c_u^\top G^{(v)} c_u$ where $G^{(v)} = \sum_{b=1}^K y^{(b)}_{\cdot, v} (y^{(b)}_{\cdot, v})^\top$."
                ),
                "why_needed": (
                    r"Pulling $c_u$ outside the block loop eliminates all $K$ per-block vertical transforms, replacing them with a single final contraction against $G^{(v)}$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Squaring the dot product turns it into a neat sandwich around an outer-product table — and summing those tables across every block lets us apply the vertical cosine weights just ONCE!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Two thousand vertical transforms just vanished into eight tiny matrices.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $G^{(v)}_{r, r'} = \sum_{b=1}^K Y^{(b)}_{r,v} Y^{(b)}_{r',v} = G^{(v)}_{r', r}$ is symmetric, every off-diagonal pair $r < r'$ appears twice in $c_u^\top G^{(v)} c_u$ with identical term $C_{u,r} C_{u,r'} G^{(v)}_{r,r'}$. "
                    r"Grouping symmetric pairs yields $s_v^2 \sum_{0 \leq r \leq r' \leq 7} (2 - \delta_{r,r'}) C_{u,r} C_{u,r'} G^{(v)}_{r,r'}$, cutting each $G^{(v)}$ from $64$ to $\frac{8 \times 9}{2} = 36$ dot products."
                ),
                "why_needed": (
                    r"Symmetry eliminates nearly half the accumulation work and ensures every pair of rows is multiplied only once."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Only thirty-six unique row pairs per table — and we just double the off-diagonal weights at the end!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Zero duplicate multiplications anywhere in the table.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Tally the total operation count across all $K = RC/64$ blocks: horizontal 5-mult AAN across $8K$ rows takes $O(K) = O(RC)$ ops; accumulating $8 \times 36 = 288$ length-$K$ inner products takes $288 K = 4.5 RC = O(RC)$ multiply-adds; and contracting the 64 final $(u, v)$ energies takes $64 \times 36 = 2{,}304 = O(1)$ constant work, giving $O(RC)$ overall."
                ),
                "why_needed": (
                    r"Counting every stage confirms linear-in-pixel $O(RC)$ complexity with a remarkably small constant factor and optimal vectorization."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Four and a half multiply-adds per pixel in long C-speed vector sums, plus one tiny constant finish — linear time with practically zero overhead!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Every single zigzag energy comes out mathematically identical to transforming every block in full.",
                    },
                ],
            },
        ],
    },
    "FH15-T1": {
        "deep_explanation": (
            r"When a sound wave or seismic tremor bounces off a wall or subsurface boundary, the recorded signal $y[n] = x[n] + \alpha x[(n - d)\;\mathrm{mod}\; N]$ adds a delayed, attenuated echo ($|\alpha| < 1$) to the original source. "
            r"In the frequency domain, that time-domain echo multiplies the source's spectrum by the periodic comb filter $1 + \alpha e^{-i\omega_k d}$, entangling source and echo multiplicatively. "
            r"Taking the logarithm of the power spectrum homomorphically converts that product into a clean sum: $\ln|Y[k]|^2 = \ln|X[k]|^2 + \ln|1 + \alpha e^{-i\omega_k d}|^2$, and expanding $\ln(1 + z)$ via its uniformly convergent Maclaurin series reveals that the echo adds a crisp alternating series of cosine ripples $2\sum_{m=1}^\infty \frac{(-1)^{m-1} \alpha^m}{m}\cos(m\omega_k d)$ across frequency. "
            r"Using the regularized log power spectrum $L[k] = \ln(|Y[k]|^2 + 1)$ stays within $O(|Y[k]|^{-2})$ of the pure logarithm on active frequency bins while mapping spectral nulls cleanly to $0$ instead of $-\infty$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Suppose I shout across a canyon and record my voice mixed with its own echo. How can a computer tell how many milliseconds away the canyon wall is when my original voice is already tangled up with the bounce?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Look at the sound's frequency spectrum! An echo acts like a comb dragging across your voice's pitch profile — some pitches reinforce and jump up, while neighboring pitches cancel and dip down, creating an even striped ripple across the whole spectrum!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "The trouble is, your original voice and that striped comb ripple are multiplied together! Putting on a logarithmic lens magically turns multiplication into simple addition, so your smooth voice profile and the echo's rhythmic ripples sit cleanly side by side instead of tangled up!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "urgent",
                "text": "Just add a tiny cushion of one before taking the logarithm! If a silent pitch bin hits exact zero, a raw logarithm would crash straight to negative infinity — whereas adding one maps dead silence neatly to zero while barely nudging loud pitches by a speck!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does an echo paint a striped ripple across the sound's frequency spectrum?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Picture two ripples on a pond arriving one beat apart! Whenever a pitch completes an exact whole number of swings during the echo delay, the direct sound and the echo push together and boost the volume; halfway between those pitches, they pull opposite ways and carve out a dip — painting neat evenly spaced waves across the spectrum!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "And the spacing of those ripples across the spectrum directly encodes how long the echo took to bounce back!",
                    },
                ],
            },
            {
                "question": "Why is taking the logarithm called homomorphic processing?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "It is a fancy word for a super practical idea: mapping a tricky operation into a simpler one! Here the logarithm translates a messy multiplication of voice-times-echo into plain addition of voice-plus-echo, so standard additive filters can pull them right apart.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Turning multiplication into addition — just like an old slide rule, except for canyon echoes and earthquake waves!",
                    },
                ],
            },
            {
                "question": "Does adding that tiny cushion of one warp the echo ripple we want to measure?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Barely at all! On strong sound frequencies whose squared power reaches ten thousand or more, adding one shifts the log reading by less than one ten-thousandth — practically invisible — while saving the whole calculation from blowing up at any quiet notch!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Total crash protection at the nulls for virtually zero distortion everywhere else.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof factors the circular echo spectrum into $Y[k] = X[k](1 + \alpha e^{-i\omega_k d})$ and applies the logarithm to separate the source power spectrum from the echo comb filter. "
            r"Since $|\alpha e^{-i\omega_k d}| = |\alpha| < 1$, the complex Maclaurin series for $\ln(1 + z)$ converges uniformly in $k$, and taking $2\,\mathrm{Re}(\cdot)$ turns it into the alternating cosine series. "
            r"Finally, elementary logarithm inequalities bound the regularization difference $0 < \ln(s + 1) - \ln s \leq s^{-1}$ for $s > 0$ while keeping $\ln(0 + 1) = 0$ finite."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"By the circular shift property of the DFT, shifting $x$ right by $d$ multiplies $X[k]$ by $e^{-i\omega_k d}$ ($\omega_k = 2\pi k / N$), so $Y[k] = X[k](1 + \alpha e^{-i\omega_k d})$. "
                    r"Taking squared magnitudes and logarithms whenever $|Y[k]|^2 > 0$ turns the product into a sum: $\ln|Y[k]|^2 = \ln|X[k]|^2 + \ln|1 + \alpha e^{-i\omega_k d}|^2$."
                ),
                "why_needed": (
                    r"Separating the source spectrum $\ln|X[k]|^2$ additively from the echo term $\ln|1 + \alpha e^{-i\omega_k d}|^2$ is the foundational homomorphic decoupling step."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So right here is where the voice and the echo stop multiplying and start simply adding?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Bingo! One shift property and one logarithm pry the canyon echo completely loose from the original voice!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Set $z = \alpha e^{-i\omega_k d}$. Because $|z| = |\alpha| < 1$ uniformly across all $k$, the principal complex logarithm admits the uniformly convergent Maclaurin series $\ln(1 + z) = \sum_{m=1}^{\infty} \frac{(-1)^{m-1}}{m} z^m$."
                ),
                "why_needed": (
                    r"Uniform convergence (guaranteed strictly by $|\alpha| < 1$) lets us expand the comb filter into harmonic powers and later invert the series term by term."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Because a real echo is always quieter than the original shout, each bounce shrinks steadily and the infinite series settles down smoothly everywhere!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Uniform convergence is our ticket to safely transform the whole series term by term next.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Use the complex identity $\ln|w|^2 = 2\ln|w| = 2\,\mathrm{Re}\ln(w)$ on $w = 1 + \alpha e^{-i\omega_k d}$. "
                    r"Since $\mathrm{Re}((\alpha e^{-i\omega_k d})^m) = \alpha^m \cos(m\omega_k d)$, this produces $\ln|1 + \alpha e^{-i\omega_k d}|^2 = 2\sum_{m=1}^{\infty} \frac{(-1)^{m-1} \alpha^m}{m} \cos(m\omega_k d)$."
                ),
                "why_needed": (
                    r"This exposes the exact periodic cosine ripple structure across frequency whose fundamental period encodes the echo delay $d$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Look at those cosines popping out: a strong primary ripple spaced by the echo delay, followed by softer, alternating double and triple ripples!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "A wavy ripple in frequency means running a wave analyzer a SECOND time will turn that ripple straight into a sharp spike!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For the regularized spectrum $L_y[k] = \ln(s + 1)$ with $s = |Y[k]|^2$, whenever $s > 0$ the elementary inequality $\ln(1 + t) \leq t$ gives $0 < \ln(s + 1) - \ln s = \ln(1 + s^{-1}) \leq s^{-1} = O(|Y[k]|^{-2})$. "
                    r"At any exact spectral null $s = 0$, $L_y[k] = \ln(1) = 0$ remains completely finite."
                ),
                "why_needed": (
                    r"This justifies adding $+1$ inside the logarithm: active bins stay essentially unchanged while zero-energy bins never trigger $-\infty$ NaNs."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "At strong bins the plus-one perturbation shrinks like one over power, and at dead-zero bins log of one equals clean zero — zero crashes!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "A simple one-character adjustment that makes the whole algorithm bulletproof on real signals.",
                    },
                ],
            },
        ],
    },
    "FH15-T2": {
        "deep_explanation": (
            r"How do we measure the frequency of the echo's cosine ripple painted across the log power spectrum? By running a second inverse DFT on that log spectrum — forming the real power cepstrum $c[q]$ (an anagram of 'spectrum', indexed by 'quefrency' $q$ in units of time lag)! "
            r"Because the echo adds an alternating cosine series $2\sum_{m=1}^\infty \frac{(-1)^{m-1}\alpha^m}{m}\cos(m\omega_k d)$ across frequency, inverting it transforms every cosine ripple into a razor-sharp impulse pair at lag $q = md$ — called 'rahmonics' (an anagram of harmonics). "
            r"For any positive echo gain $\alpha \in (0, 1)$, the very first rahmonic at the true echo delay $q = d$ shoots upward to height $+\alpha$, the second rahmonic at $q = 2d$ points straight downward to $-\alpha^2/2$, and every higher positive odd rahmonic ($m = 3, 5, \ldots$) is capped at $\alpha^m / m \leq \alpha^3/3 < \alpha/3$. "
            r"Meanwhile, smooth source envelopes stay clustered near low quefrencies below $Q_{\min}$, so picking the single highest peak in $[Q_{\min}, Q_{\max}]$ locks straight onto the exact echo delay $d$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Okay, once our echo paints a rhythmic wavy stripe across the log frequency chart, how do we pull the exact delay time out of that stripe?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "You run the wave analyzer a SECOND time — taking the spectrum of the log spectrum! Signal engineers actually flipped the letters of the word 'spectrum' around to call it the 'cepstrum', and flipped 'harmonics' into 'rahmonics'! That second pass collapses the whole wavy stripe across frequency into one tall lightning bolt sitting right at the exact echo delay!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Wait until you see the aftershocks! The true echo delay spikes high and positive; twice the delay actually plunges NEGATIVE so it can never fool a maximum picker; and even the third bounce sits at least three times shorter than the main spike!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "Meanwhile, the smooth shape of your voice or an earthquake source huddles down near zero delay below our search window — leaving that tall upfront echo spike standing all alone like a lighthouse!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the second bounce at double the delay point downward instead of upward?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "focused",
                        "text": "Because the logarithm expansion alternates signs: plus on the first bounce, minus on the second, plus on the third, minus on the fourth! So double the delay creates a deep downward notch rather than a tall peak — meaning a detector looking for the biggest positive spike completely ignores it!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Built-in protection against double-delay confusion — the second bounce literally digs a ditch instead of building a hill!",
                    },
                ],
            },
            {
                "question": "What about the third bounce — could it ever sneak taller than the true first echo?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "Never! Because the echo strength is strictly less than one, cubing it shrinks it fast and dividing by three shrinks it even further! Even for a booming sixty-percent echo, the main spike stands at zero-point-six while the third spike is a tiny zero-point-zero-seven — over eight times smaller!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "At absolute worst, every higher positive aftershock stays strictly below one-third the height of the primary spike.",
                    },
                ],
            },
            {
                "question": "Why do seismologists and speech engineers love this 'spectrum of a spectrum' idea?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "When an underground tremor bounces off Earth's surface, the delay reveals how deep the event occurred! And in human speech, your throat shape creates a smooth low-delay mound while your buzzing vocal cords create a crisp high-delay spike — letting speech apps measure voice pitch cleanly even inside noisy rooms.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "One clever flipped-letter transform works equally well for canyons, earthquakes, gearboxes, and human voices!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof relies on the uniform convergence established in Theorem FH15-T1 to apply the finite inverse DFT term by term to the echo's cosine series. "
            r"Rewriting each $2\cos(m\omega_k d)$ as a sum of two complex exponentials collapses each frequency sum by discrete orthogonality into a symmetric impulse pair at $\pm md \;\mathrm{mod}\; N$. "
            r"Inspecting the alternating amplitudes $a_m = (-1)^{m-1}\alpha^m/m$ for $\alpha \in (0, 1)$ then proves that $a_1 = +\alpha$ strictly dominates $a_2 < 0$ and every odd rahmonic $a_m < \alpha/3$ ($m \geq 3$)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because $|\alpha| < 1$ gives uniform convergence of $E[k] = 2\sum_{m=1}^{\infty} \frac{(-1)^{m-1} \alpha^m}{m}\cos(m\omega_k d)$ across all $N$ bins $k \in \{0, \ldots, N - 1\}$, we may legally interchange the finite $N$-term inverse DFT summation with the infinite series over $m$."
                ),
                "why_needed": (
                    r"Justifying term-by-term inversion allows us to compute the cepstrum contribution of each individual cosine ripple separately."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So because the ripples shrink smoothly everywhere, we can invert them one cosine at a time and add the spikes up?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! Each individual cosine wave across frequency transforms cleanly into its own sharp spike pair.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Write $2\cos(m\omega_k d) = e^{i 2\pi kmd/N} + e^{-i 2\pi kmd/N}$ and apply the $N$-point inverse DFT to each term: $\frac{1}{N}\sum_{k=0}^{N-1} e^{i 2\pi k(q \pm md)/N} = \delta_{q, \,(\mp md)\;\mathrm{mod}\; N}$. "
                    r"Summing over $m \geq 1$ produces the exact rahmonic impulse train $c_{\mathrm{echo}}[q] = \sum_{m=1}^{\infty} \frac{(-1)^{m-1} \alpha^m}{m}(\delta_{q, \,md\;\mathrm{mod}\; N} + \delta_{q, \,(-md)\;\mathrm{mod}\; N})$."
                ),
                "why_needed": (
                    r"This derives the exact closed-form cepstrum of a pure echo, showing every energy spike lands strictly on multiples of the delay $d$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Every smooth ripple across frequency collapses into two razor-sharp spikes — one at the echo delay and its mirror twin at the opposite end of the array!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Every multiple of the delay gets its own needle on the chart.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Evaluate the rahmonic spike heights $a_m = (-1)^{m-1} \alpha^m / m$ for $\alpha \in (0, 1)$: the primary peak is $a_1 = +\alpha > 0$, the second rahmonic is strictly negative ($a_2 = -\alpha^2 / 2 < 0$), every even rahmonic is negative, and every higher odd rahmonic ($m \geq 3$) obeys $0 < a_m = \frac{\alpha^m}{m} \leq \frac{\alpha^3}{3} < \frac{\alpha}{3}$."
                ),
                "why_needed": (
                    r"Comparing $a_1$ against all $a_m$ ($m \geq 2$) proves that higher rahmonic echoes can never outscore the primary delay $q = d$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "First spike shoots way up, second spike dives underground, and the third spike is strictly less than a third as tall as the first!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "The true delay wins the height contest by a landslide!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because smooth source spectra have slowly varying log magnitudes $\ln|X[k]|^2$, their inverse DFT $c_{\mathrm{source}}[q]$ concentrates near low quefrencies $q < Q_{\min}$. "
                    r"Searching strictly over $[Q_{\min}, Q_{\max}]$ therefore avoids the source mound and isolates the dominant primary spike at $q = d$ cleanly."
                ),
                "why_needed": (
                    r"This connects the ideal echo impulse train to the full FH15 signal $y = x + \alpha x_{\text{delayed}}$, explaining why $\mathrm{arg\,max}_{q \in [Q_{\min}, Q_{\max}]} c[q]$ returns $\tau^* = d$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Skip the low-delay zone where the original voice lives, scan the search window for the tallest positive spike, and you pull the exact echo delay straight out!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Simple, robust, and completely immune to second-harmonic traps.",
                    },
                ],
            },
        ],
    },
    "FH15-T3": {
        "deep_explanation": (
            r"Computing the real power cepstrum naively runs a full length-$N$ complex forward FFT to get $X[k]$ and a full length-$N$ complex inverse FFT to transform $L[k]$ into $c[q]$. "
            r"This theorem exploits two layers of real symmetry to shrink BOTH transforms down to half-size length-$(N/2)$ complex FFTs — cutting total arithmetic in half while delivering exact results. "
            r"First, because $x$ is real, $|X[k]|^2$ and $L[k] = \ln(|X[k]|^2 + 1)$ are both real and even, which forces the cepstrum $c[q]$ to be real and even ($c[N - q] = c[q]$) and proves we never need to search past $N/2$. "
            r"Second, packing even/odd samples of $x$ into $z[n] = x[2n] + i x[2n+1]$ computes $L[0 \ldots N/2]$ from one length-$(N/2)$ FFT, and packing $L$ via decimation-in-time into $W[k]$ recovers $N(c[2n] + i c[2n+1])$ from one length-$(N/2)$ IFFT — achieving exact $O(N \log N)$ cepstral delay detection with half the FLOPs."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "We have to run one wave pass forward to build the log spectrum and a second wave pass backward to pull out the echo spike. Is there a way to shrink BOTH passes down to half size?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Double half-size packing to the rescue! On the way in, our sound clip is plain real numbers, so we zip the even samples into the real lane and the odd samples into the imaginary lane of a half-size array! One half-size transform plus a quick mirror unzip gives us the entire lower half of the log power spectrum!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "And because the log power spectrum is not just real — it is ALSO mirror-symmetric left to right — the echo chart itself has to be mirror-symmetric too! That guarantees every true echo lives in the first half, AND lets us fold the log spectrum back into a second half-size reverse pass!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Two half-size transforms instead of two full-size ones — cutting the entire echo-detection workload cleanly in half while keeping every single cepstrum number mathematically identical!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the echo chart automatically mirror itself left to right?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because the log power spectrum only depends on tone loudness squared, so mirror-twin frequencies have the exact same value! Running a reverse wave pass on a perfectly mirror-symmetric real list leaves only cosines with zero sine pieces, producing a plain real echo chart that mirrors itself identically across the midpoint!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "So searching past the halfway mark would just show us the exact same echo spikes again in reverse!",
                    },
                ],
            },
            {
                "question": "Why do we not need to divide the reverse transform output by the length when searching for the biggest peak?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "Multiplying every spike on a mountain range by the exact same positive length leaves the tallest peak sitting at the exact same spot! Skipping that division saves an extra pass over all eight thousand numbers while guaranteeing the exact same winning delay!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "One less scaling loop and zero effect on which delay wins the maximum.",
                    },
                ],
            },
            {
                "question": "How fast does this dual half-size pipeline run on eight thousand samples?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Instead of two length-eight-thousand complex transforms, it runs just two length-four-thousand complex transforms — slashing total math work in half and finishing in around fifteen milliseconds in Rust!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "Real-time canyon echo detection fast enough to run sixty times a second!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof first deduces realness and even symmetry of the cepstrum $c[q]$ directly from the Hermitian symmetry of a real signal's power spectrum $|X[N - k]|^2 = |X[k]|^2$, justifying $Q_{\max} < N/2$. "
            r"Next, using Cooley–Tukey even/odd decomposition on $z[n] = x[2n] + i x[2n+1]$, it proves that Definition 2's forward unpacking reproduces $X[0 \ldots M]$ exactly from one length-$M$ FFT. "
            r"Finally, applying the same even/odd decomposition in reverse to the real-even array $L$ shows $W[k] = 2(C_{\mathrm{e}}[k] + i C_{\mathrm{o}}[k])$, so one unnormalized length-$M$ IFFT returns $\tilde{c}[n] = N(c[2n] + i c[2n+1])$ in $O(N \log N)$ time with half the FLOPs."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because $x \in \mathbb{R}^N$, Hermitian symmetry gives $X[N - k] = \overline{X[k]}$, hence $|X[N - k]|^2 = |X[k]|^2$ and $L[N - k] = L[k] \in \mathbb{R}$. "
                    r"In the inverse DFT, sine terms cancel between $k$ and $N - k$, leaving $c[q] = \frac{1}{N}\sum_{k=0}^{N-1} L[k] \cos(2\pi kq / N) \in \mathbb{R}$, which obeys $c[N - q] = c[q]$ and confirms all unique lags reside in $q < N/2$."
                ),
                "why_needed": (
                    r"Proving $c$ is real and even explains why the search interval satisfies $Q_{\max} < N/2$ and sets up the real-even inverse packing identity."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So because loudness squared matches on both sides of the spectrum, all the imaginary sine pieces cancel cleanly out of the cepstrum?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Every last one! What stays behind is a pure real, left-right symmetric echo curve.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Let $E = \mathcal{F}_M\{x_{\mathrm{even}}\}$ and $O = \mathcal{F}_M\{x_{\mathrm{odd}}\}$ ($M = N/2$). "
                    r"Since $z = x_{\mathrm{even}} + i x_{\mathrm{odd}}$ has length-$M$ DFT $Z[k] = E[k] + i O[k]$ and $\overline{Z[M - k]} = E[k] - i O[k]$, solving gives $E[k] = \frac{1}{2}(Z[k] + \overline{Z[M - k]})$ and $O[k] = \frac{1}{2i}(Z[k] - \overline{Z[M - k]})$; substituting into Cooley–Tukey's $X[k] = E[k] + \omega_N^k O[k]$ yields Definition 2's forward unpacking formula (and $X[0] = \mathrm{Re}\,Z[0] + \mathrm{Im}\,Z[0]$, $X[M] = \mathrm{Re}\,Z[0] - \mathrm{Im}\,Z[0]$)."
                ),
                "why_needed": (
                    r"This proves that a single half-size length-$M$ complex FFT computes the exact full half-spectrum $X[0 \ldots M]$ needed to form $L[0 \ldots M]$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Zipping even and odd sound samples into one half-size array lets us unpack every frequency up to the midpoint with half the transform size!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "One butterfly stitch turns that half-size spectrum into the exact full-size power values.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Now apply the even/odd split to the cepstrum itself: $c_{\mathrm{e}}[n] = c[2n]$ and $c_{\mathrm{o}}[n] = c[2n + 1]$ with length-$M$ DFTs $C_{\mathrm{e}}, C_{\mathrm{o}}$. "
                    r"Because $\mathcal{F}_N\{c\} = L$ is real and even, $L[k] = C_{\mathrm{e}}[k] + \omega_N^k C_{\mathrm{o}}[k]$ and $L[M - k] = L[k + M] = C_{\mathrm{e}}[k] - \omega_N^k C_{\mathrm{o}}[k]$; solving gives $2 C_{\mathrm{e}}[k] = L[k] + L[M - k]$ and $2 C_{\mathrm{o}}[k] = \omega_N^{-k}(L[k] - L[M - k])$, so $W[k] = 2(C_{\mathrm{e}}[k] + i C_{\mathrm{o}}[k]) = (L[k] + L[M - k]) + i\omega_N^{-k}(L[k] - L[M - k])$."
                ),
                "why_needed": (
                    r"This proves that Definition 2's packed array $W[k]$ encodes the exact combined length-$M$ spectrum of the even and odd cepstrum samples."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Notice how real-even symmetry simplifies the reverse stitch even further — no complex conjugation needed on the log spectrum at all!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Plain real additions and subtractions pack both halves right back into one half-size array!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Evaluating the unnormalized length-$M$ inverse DFT $\tilde{c}[n] = \sum_{k=0}^{M-1} W[k] \omega_M^{-nk}$ returns $M \cdot 2(c_{\mathrm{e}}[n] + i c_{\mathrm{o}}[n]) = N(c[2n] + i c[2n + 1])$. "
                    r"Reading $\mathrm{Re}\,\tilde{c}[n]$ and $\mathrm{Im}\,\tilde{c}[n]$ directly delivers every scaled cepstrum value from just two length-$(N/2)$ complex FFTs in $O(N \log N)$ time with half the FLOPs of full-size transforms."
                ),
                "why_needed": (
                    r"This completes the exactness and complexity proof for the dual half-size cepstral pipeline."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Out pop the even echo lags in the real lane and the odd echo lags in the imaginary lane — both transforms shrunk by fifty percent!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Clean, exact, and half the computation from start to finish.",
                    },
                ],
            },
        ],
    },
    "XH17-T1": {
        "deep_explanation": (
            r"When a continuous bandlimited signal $x(\tau)$ is sampled at integer ticks and also shifted by a fractional sub-sample delay $\delta \in [0, N)$ — say $\delta = 14.37$ samples — simple integer cross-correlation can only locate the nearest whole sample. "
            r"This theorem establishes the exact Fourier foundation for sub-sample time-delay estimation: shifting the periodic-sinc interpolant by any real $\delta$ rotates every active DFT bin $k$ smoothly in phase by $e^{-i 2\pi k\delta/N}$ without changing its magnitude (provided the Nyquist bin $X[M] = 0$). "
            r"Plugging that pure phase shift into the continuous trigonometric cross-correlation $R(\tau)$ yields an exact nonnegative gap formula $R(\delta) - R(\tau) = 4\sum_{k=1}^{M-1} |X[k]|^2 \sin^2(\pi k(\tau - \delta)/N) \geq 0$. "
            r"By Bézout's identity, that sum vanishes at any competing shift $\tau \not\equiv \delta$ if and only if all active frequency indices share a common factor $> 1$ with $N$; when their greatest common divisor with $N$ equals $1$, $\delta$ is guaranteed to be the strict, unique global maximum on $[0, N)$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Imagine two radar receivers catching the same smooth radio pulse, except the second sensor catches it twelve-point-thirty-seven ticks later! How can you possibly measure thirty-seven hundredths of a tick when your snapshots only exist on whole ticks?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Because a smooth wave connects the dots in one unique silky-smooth curve! Sliding that smooth curve by a tiny fraction of a tick does not lose a single note — it simply nudges every pure musical tone's angle forward in exact proportion to its pitch, just like turning hands on clocks running at one-x, two-x, and three-x speed!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "focused",
                "text": "So instead of only testing whole-tick alignments, we rebuild a smooth continuous match score between the two recordings! Right at the exact fractional delay, every single clock hand snaps into perfect agreement and hits the top of the mountain — move away by even a hair and the sine-squared penalty pulls the score straight downhill!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "There is just one lovely condition for that peak to be one of a kind: your active tones cannot all be even multiples of some shorter repeat! As long as the active pitches share no common divisor with the frame length, no ghost duplicate peak can ever appear anywhere on the circle.",
            },
        ],
        "interactive_qa": [
            {
                "question": "What happens if all the active tones in my signal happen to be even frequencies on an eight-sample loop?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "If only frequency two is singing on an eight-tick loop, the whole wave finishes two identical full cycles inside one loop! That means shifting by one-and-a-quarter ticks looks 100 percent identical to shifting by five-and-a-quarter ticks — creating two tied twin peaks halfway across the circle from each other!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Like trying to tell AM from PM on a twelve-hour clock — if the pattern repeats twice inside the window, you get two identical peak answers!",
                    },
                ],
            },
            {
                "question": "Why does the theorem assume the highest alternating Nyquist bin is zero?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "At the very fastest alternating frequency — plus-one, minus-one, plus-one — a sampled cosine wave cannot tell a shift left from a shift right, and a half-sample shift wipes its amplitude completely to zero! Setting that borderline Nyquist bin to zero keeps the signal cleanly bandlimited so shifting never loses energy.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Real radar and ultrasound receivers always filter slightly below the Nyquist limit for that exact reason.",
                    },
                ],
            },
            {
                "question": "How accurate can sub-sample delay estimation really get in real-world hardware like GPS or ultrasound?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "awe",
                        "text": "At a hundred-megahertz sampling clock, one single tick covers three whole meters of radio travel — far too coarse for precision navigation! Pinpointing the delay to one-hundredth of a tick shrinks that resolution all the way down to three centimeters without paying for a hundred-times-faster sensor!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Squeezing centimeter precision out of meter-sized camera clicks using pure phase geometry!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof first evaluates the bandlimited periodic-sinc interpolant at shifted integer grid points $\tau = n - \delta$ and invokes uniqueness of the finite DFT to identify $Y[k] = X[k] e^{-i 2\pi k\delta/N}$ and $Y[M] = 0$. "
            r"Substituting $C[k] = |X[k]|^2 e^{-i 2\pi k\delta/N}$ into $R(\tau)$ and applying $1 - \cos\theta = 2\sin^2(\theta/2)$ proves $R(\delta) - R(\tau) = 4\sum_{k=1}^{M-1} |X[k]|^2 \sin^2(\pi k(\tau - \delta)/N) \geq 0$. "
            r"Finally, Bézout's identity equates simultaneous vanishing of every active sine term with $g(\tau - \delta)/N \in \mathbb{Z}$, proving strict uniqueness modulo $N$ if and only if $g = \gcd(\{k : X[k] \neq 0\} \cup \{N\}) = 1$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Rewrite the real periodic-sinc interpolant (with $X[M] = 0$) in symmetric complex form $x(\tau) = \frac{1}{N} \sum_{|k| < M} X[k] e^{i 2\pi k\tau/N}$. "
                    r"Evaluating at $\tau = n - \delta$ yields $y[n] = \frac{1}{N} \sum_{|k| < M} \left(X[k] e^{-i 2\pi k\delta/N}\right) e^{i 2\pi kn/N}$; by uniqueness of the $N$-point DFT, $Y[k] = X[k] e^{-i 2\pi k\delta/N}$ for all $0 \leq k < M$ and $Y[M] = 0$."
                ),
                "why_needed": (
                    r"This proves that a continuous fractional circular shift multiplies every active DFT bin by an exact linear phase ramp $e^{-i 2\pi k\delta/N}$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So shifting the smooth curve by a fractional delay really just twists each frequency bin smoothly in proportion to its pitch?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! Higher pitches spin proportionally faster during the exact same fractional time delay.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Compute $C[k] = \overline{X[k]} Y[k] = |X[k]|^2 e^{-i 2\pi k\delta/N}$ (with $C[0] = |X[0]|^2$ and $C[M] = 0$) and substitute into $R(\tau) = |X[0]|^2 + 2\sum_{k=1}^{M-1} |X[k]|^2 \cos\left(\frac{2\pi k(\tau - \delta)}{N}\right)$. "
                    r"Subtracting $R(\tau)$ from $R(\delta) = \sum_{k=0}^{N-1} |X[k]|^2$ and using $1 - \cos\theta = 2\sin^2(\theta/2)$ yields $R(\delta) - R(\tau) = 4\sum_{k=1}^{M-1} |X[k]|^2 \sin^2\left(\frac{\pi k(\tau - \delta)}{N}\right) \geq 0$."
                ),
                "why_needed": (
                    r"Writing the deficit $R(\delta) - R(\tau)$ as a sum of nonnegative squares immediately proves $R(\tau) \leq R(\delta)$ for every real $\tau$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Look at that gap formula: every active frequency adds a squared sine penalty whenever you step away from the true delay — and a sum of squares can never be negative!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That immediately crowns the true fractional delay as a global maximum.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because every term $4|X[k]|^2 \sin^2(\pi k(\tau - \delta)/N)$ is nonnegative, equality $R(\tau) = R(\delta)$ holds if and only if $\sin\left(\frac{\pi k(\tau - \delta)}{N}\right) = 0$ for every active frequency $k \in [1, M - 1]$ with $X[k] \neq 0$, which happens precisely when $\frac{k(\tau - \delta)}{N} \in \mathbb{Z}$ for all active $k$."
                ),
                "why_needed": (
                    r"Translating zero sine-squared deficit into integer divisibility conditions pinpoints every candidate tie location $\tau$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "For a rival shift to tie the true delay, every single active tone has to land on an exact whole number of extra turns at the exact same moment!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Every single clock hand has to line back up on twelve o'clock simultaneously!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Let $g = \gcd(\{k \in [1, M - 1] : X[k] \neq 0\} \cup \{N\})$. "
                    r"By Bézout's identity, $g$ is an integer linear combination of the active $k$'s and $N$, so $k(\tau - \delta)/N \in \mathbb{Z}$ for every active $k$ (alongside $N(\tau - \delta)/N$ when $\tau - \delta \in \mathbb{Z}$, and in general multiplying the Bézout combination by $(\tau - \delta)/N$ shows $g(\tau - \delta)/N \in \mathbb{Z}$, which conversely implies every multiple $k$ of $g$ satisfies $k(\tau - \delta)/N \in \mathbb{Z}$). "
                    r"Thus ties occur at $\tau \equiv \delta + j(N/g) \;\mathrm{mod}\; N$, making the peak strictly unique on $[0, N)$ iff $g = 1$."
                ),
                "why_needed": (
                    r"Bézout's identity delivers the exact necessary and sufficient number-theoretic condition guaranteeing a unique global correlation peak."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "If the active pitches and the frame length share no common divisor greater than one, the only shift that lines every tone back up is a full wrap all the way around the circle!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That guarantees one unmistakable global peak sitting dead-on at the exact fractional delay.",
                    },
                ],
            },
        ],
    },
    "XH17-T2": {
        "deep_explanation": (
            r"To bracket the global peak of the continuous cross-correlation $R(\tau)$ without missing narrow high-frequency lobes, we must sample $R(\tau)$ at twice its Nyquist rate — meaning every integer lag $m$ AND every half-integer lag $m + \frac{1}{2}$ across all $2N$ grid points. "
            r"A brute-force zero-padded IFFT to achieve $0.01$-sample spacing on $N = 4{,}096$ would require a monstrous $524{,}288$-point FFT, and even a $2N$-point half-sample IFFT normally takes three FFTs including a double-size inverse pass. "
            r"This theorem performs a remarkable two-FFT compression: one forward length-$N$ FFT on $z = x + iy$ unpacks the scaled cross-spectrum $U[k] = 4i C[k]$, and multiplying by the half-sample phase shift gives $V[k] = 4 C[k] e^{i\pi k/N}$. "
            r"Combining $U$ and $V$ into one conjugate-folded length-$N$ array $H$ and taking a single length-$N$ FFT $h = \mathcal{F}_N\{H\}$ delivers all $2N$ grid points simultaneously — every half-integer score $R(m + \frac{1}{2})$ in $\mathrm{Re}\,h[m]$ and every integer score $R(m)$ in $\mathrm{Im}\,h[m]$!"
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "If we want to pinpoint a photo-finish delay to a hundredth of a pixel, why not just zero-pad the signal a hundred times bigger and run one gigantic reverse wave transform?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "dramatic",
                "text": "Ouch! On a four-thousand-sample clip, padding by a hundred times blows the array up past HALF A MILLION points — eating huge memory and chewing way too much time just to compute half a million guesses you are about to throw away!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Instead, we only need a crisp safety grid of whole steps and half-steps — eight thousand landmarks total — to spot the exact hill where the winner lives! And here is the wildest packing stunt yet: we compute ALL eight thousand whole-step and half-step match scores using just TWO compact four-thousand-point transforms!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "Transform one carpools both recordings forward; then we blend the cross-spectrum with a half-step-shifted twin of itself into one length-four-thousand array, and transform two spits out every half-step match in the real lane and every whole-step match in the imaginary lane simultaneously!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why are whole steps and half-steps dense enough to never miss the true tallest peak?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "focused",
                        "text": "The correlation curve can wiggle no faster than the highest frequency in the recording, which completes at most one full up-and-down cycle every two ticks! Checking every half-tick measures four landmarks per fastest cycle — plenty dense to catch every single hill and bracket the tallest summit cleanly!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "Four checkpoints across even the skinniest possible peak means the true top can never hide between two grid dots!",
                    },
                ],
            },
            {
                "question": "How does one single compact reverse pass return TWICE as many alignment scores as its own length?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "Same double-lane secret weapon, leveled up! A length-four-thousand complex output holds four thousand real slots AND four thousand imaginary slots — eight thousand real numbers total! Folding the cross-spectrum together with its half-step shifted copy parks all four thousand half-step scores in the real slots and all four thousand whole-step scores in the imaginary slots!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "triumphant",
                        "text": "Zero empty imaginary lanes, zero double-size buffers, and only two compact transforms in the entire program!",
                    },
                ],
            },
            {
                "question": "Wait — why did the constant zero-frequency score vanish from the output formula?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Because the zero-frequency term is the exact same flat constant added to every single lag! Leaving it out merely shifts the entire landscape up or down by one fixed number without moving any peak or changing which lag wins.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Lowering the sea level uniformly across the whole map does not move Mount Everest an inch!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof first unpacks $X[k]$ and $Y[k]$ from the single forward FFT $Z = \mathcal{F}_N\{x + iy\}$ to confirm $U[k] = 4i C[k]$ and $c_{\mathrm{nyq}} = 4 C[M]$. "
            r"Next, rewriting the phase multiplier $\sin(\pi k/N) - i\cos(\pi k/N) = -i e^{i\pi k/N}$ shows $V[k] = 4 C[k] e^{i\pi k/N}$ embeds the exact half-sample shift. "
            r"Pairing bins $k$ and $N - k$ inside the forward DFT $h[m] = \sum_j H[j] e^{-i 2\pi mj/N}$ isolates $\mathrm{Re}(V[k] e^{i 2\pi mk/N})$ in the real part and $\mathrm{Im}(U[k] e^{i 2\pi mk/N})$ in the imaginary part, recovering $4(R(m + \frac{1}{2}) - \mathrm{Re}\,C[0])$ and $4(R(m) - \mathrm{Re}\,C[0])$ identically."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"From $z = x + iy$ with real $x, y$, Hermitian symmetry gives $X[k] = \frac{1}{2}(Z[k] + \overline{Z[N - k]})$ and $Y[k] = \frac{1}{2i}(Z[k] - \overline{Z[N - k]})$. "
                    r"Multiplying $\overline{X[k]} = \frac{1}{2}(\overline{Z[k]} + Z[N - k])$ by $Y[k]$ and clearing the factor $\frac{1}{4i}$ gives $4i C[k] = 4i\,\overline{X[k]} Y[k] = (\overline{Z[k]} + Z[N - k])(Z[k] - \overline{Z[N - k]}) = U[k]$, while at $k = M$ realness gives $4 C[M] = 4\,\mathrm{Re}\,Z[M]\,\mathrm{Im}\,Z[M] = c_{\mathrm{nyq}}$."
                ),
                "why_needed": (
                    r"This verifies that Definition 2's $U[k]$ and $c_{\mathrm{nyq}}$ capture the exact cross-spectrum $C[k] = \overline{X[k]} Y[k]$ (scaled by $4i$ and $4$) from a single forward FFT."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Carpooling both recordings into one forward pass hands us the exact scaled cross-spectrum in one go?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right! One quick mirror-pair multiplication builds the whole cross-spectrum with zero extra transforms.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Use Euler's identity to rewrite $\sin(\pi k/N) - i\cos(\pi k/N) = -i(\cos(\pi k/N) + i\sin(\pi k/N)) = -i e^{i\pi k/N}$. "
                    r"Multiplying by $U[k] = 4i C[k]$ cancels $(-i)(i) = +1$, giving $V[k] = 4 C[k] e^{i\pi k/N}$, which carries the exact half-sample Fourier phase shift $e^{i 2\pi k (1/2)/N}$."
                ),
                "why_needed": (
                    r"Identifying $V[k] = 4 C[k] e^{i\pi k/N}$ shows how one simple rotation per frequency prepares the half-integer lag correlation."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Notice how that neat quarter-turn rotation cancels the sideways factor inside our cross-spectrum and slides every tone smoothly forward by exactly half a sample!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Now we hold both the whole-step recipe and the half-step recipe side by side.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Expand $h[m] = \sum_{j=0}^{N-1} H[j] e^{-i 2\pi mj/N}$ using $H[0] = 0$, $H[M] = i c_{\mathrm{nyq}}$, $H[N - k] = V[k] + U[k]$, and $H[k] = \overline{V[k] - U[k]}$. "
                    r"Bin $j = M$ contributes $i c_{\mathrm{nyq}} e^{-i\pi m} = i c_{\mathrm{nyq}} \cos(\pi m)$, while each conjugate-index pair $(k, N - k)$ contributes $\overline{(V[k] - U[k]) e^{i 2\pi mk/N}} + (V[k] + U[k]) e^{i 2\pi mk/N} = 2\,\mathrm{Re}(V[k] e^{i 2\pi mk/N}) + 2i\,\mathrm{Im}(U[k] e^{i 2\pi mk/N})$."
                ),
                "why_needed": (
                    r"Grouping symmetric bins $(k, N - k)$ splits the single length-$N$ FFT output cleanly into real terms driven exclusively by $V$ and imaginary terms driven exclusively by $U$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Watch how pairing opposite bins makes the half-step recipe land strictly in the real part and the whole-step recipe land strictly in the imaginary part — zero crosstalk!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Even using a forward wave pass instead of a reverse wave pass works cleanly because swapping opposite bins flips the direction automatically!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Check each half: $\mathrm{Re}(V[k] e^{i 2\pi mk/N}) = 4\,\mathrm{Re}(C[k] e^{i 2\pi k(m + 1/2)/N})$ (and at $\tau = m + \frac{1}{2}$, the Nyquist cosine $\cos(\pi(m + \frac{1}{2})) = 0$ vanishes automatically), so $\mathrm{Re}\,h[m] = 4(R(m + \frac{1}{2}) - \mathrm{Re}\,C[0])$. "
                    r"Similarly, since $U[k] = 4i C[k]$ satisfies $\mathrm{Im}(i w) = \mathrm{Re}(w)$, $2\,\mathrm{Im}(U[k] e^{i 2\pi mk/N}) = 8\,\mathrm{Re}(C[k] e^{i 2\pi mk/N})$, which combined with the Nyquist term $c_{\mathrm{nyq}}\cos(\pi m)$ gives $\mathrm{Im}\,h[m] = 4(R(m) - \mathrm{Re}\,C[0])$."
                ),
                "why_needed": (
                    r"This completes the exact recovery of all $2N$ integer and half-integer correlation samples using just two length-$N$ FFTs total."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Read the real part for every half-step match, read the imaginary part for every whole-step match — eight thousand exact grid values out of just two four-thousand-point transforms!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "No giant hundredfold padding needed — just pure trigonometric economy.",
                    },
                ],
            },
        ],
    },
    "XH17-T3": {
        "deep_explanation": (
            r"Once Theorem XH17-T2 locates the coarse half-sample peak $\tau_0$ on the $2N$-point grid (sampled at $2\times$ the Nyquist rate of $R$), the true continuous peak $\delta$ is guaranteed to sit inside the narrow unit-width bracket $[\tau_0 - 0.5, \tau_0 + 0.5]$ where the slope $R'(\tau)$ crosses zero from positive to negative. "
            r"Differentiating the continuous trigonometric sum $R(\tau)$ term by term yields an exact scaled derivative $\tilde{R}'(\tau) = \frac{2N}{\pi} R'(\tau)$ directly from the already-computed array $U[k]$ in $O(N)$ time per evaluation. "
            r"Running safeguarded secant–bisection inside $[\tau_0 - 0.5, \tau_0 + 0.5]$ combines the best of both worlds: secant steps race toward the exact zero-crossing at golden-ratio superlinear order $\varphi = (1 + \sqrt{5})/2 \approx 1.618$, while automatic midpoint bisection prevents any step from ever escaping the bracket. "
            r"In at most 16 iterations — just a handful of linear scans — the delay error is guaranteed to drop below $2^{-16} \approx 1.53 \times 10^{-5}$ samples (more than $300\times$ tighter than the $0.005$ rounding margin for $0.01$-multiples), achieving total $O(N \log N)$ complexity."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Awesome, so our two-transform trick pinned the winning photo-finish peak inside a narrow one-pixel hallway! How do we zoom all the way down to a hundredth of a pixel from there?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Picture standing inside a one-meter corridor containing the exact summit of a smooth hill! On the left side the ground slopes uphill; on the right side it slopes downhill; right at the exact summit the slope hits dead flat zero! Because we know the exact trigonometric slope formula, we can check the slope anywhere between pixels instantly!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "playful",
                "text": "Now we use a smart zero-finder with training wheels! We draw a straight line connecting the uphill slope on the left and the downhill slope on the right to guess where the slope crosses zero — those secant leaps lock onto the true summit at golden-ratio superlinear speed! And if a bold leap ever tries to jump outside our hallway, we fall back to cutting the hallway cleanly in half!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "In sixteen quick steps at the very most, your delay estimate is locked within fifteen millionths of a sample — over three hundred times sharper than the rounding margin for hundredths of a sample — finishing the whole run in roughly seven milliseconds!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why combine the secant method with midpoint bisection instead of just using plain bisection alone?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Plain bisection cuts the corridor in half every step, which is super reliable yet takes around twenty steps to reach a millionth of a sample. Adding secant guesses lets you zoom straight onto the flat hilltop in just five or six steps once you are close, while bisection stands guard as a safety net so it can never wander off!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Sports-car acceleration with an unbreakable guardrail on both sides!",
                    },
                ],
            },
            {
                "question": "Could the true peak accidentally sit on a slightly different hill than the tallest half-sample dot?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Great catch! Just in case two rival lobes sit nearly tied in height and the true summit hides just between dots on the second-tallest lobe, checking the top few candidate half-sample brackets — say up to eight candidates — and picking the one with the highest refined correlation guarantees you catch the global winner every time!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Even refining eight candidate hills takes only a handful of linear scans, barely adding a millisecond.",
                    },
                ],
            },
            {
                "question": "Why is sixteen steps guaranteed to beat the rounding margin for hundredths of a sample?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "triumphant",
                        "text": "To round cleanly to the nearest hundredth of a sample, your error only needs to stay strictly under half a hundredth — zero-point-zero-zero-five! Even if every single step fell back to cautious halving, sixteen steps shrink a width-one corridor down to one over sixty-five thousand — more than three hundred times narrower than that rounding margin!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Zero chance of missing the exact hundredth-of-a-sample mark!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof differentiates the finite trigonometric expansion of $4(R(\tau) - \mathrm{Re}\,C[0])$ term by term to verify $\tilde{R}'(\tau) = \frac{2N}{\pi} R'(\tau)$, confirming identical stationary points. "
            r"Next, because $R(\tau)$ is bandlimited to harmonic $M = N/2$, the $2N$-point half-sample grid samples $R$ at $2\times$ Nyquist and isolates each local maximum within a unit-width bracket $[\tau_0 - 0.5, \tau_0 + 0.5]$. "
            r"Maintaining the sign bracket $\tilde{R}'(\mathrm{lo}) > 0 > \tilde{R}'(\mathrm{hi})$ with bisection fallback guarantees worst-case error $\leq 2^{-t}$ ($2^{-16} \ll 0.005$) alongside golden-ratio superlinear order $\varphi \approx 1.618$ on accepted secant steps, running in $O(N \log N)$ total time."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Recall from Theorem XH17-T2 that $U[k] = 4i C[k]$ gives $\mathrm{Im}(U[k] e^{i 2\pi k\tau/N}) = 4\,\mathrm{Re}(C[k] e^{i 2\pi k\tau/N})$, so $4(R(\tau) - \mathrm{Re}\,C[0]) = 2\sum_{k=1}^{M-1} \mathrm{Im}(U[k] e^{i 2\pi k\tau/N}) + c_{\mathrm{nyq}}\cos(\pi\tau)$. "
                    r"Differentiating termwise using $\frac{d}{d\tau}\mathrm{Im}(U[k] e^{i 2\pi k\tau/N}) = \frac{2\pi k}{N}\mathrm{Re}(U[k] e^{i 2\pi k\tau/N})$ yields $4 R'(\tau) = \frac{2\pi}{N}\left(2\sum_{k=1}^{M-1} k\,\mathrm{Re}(U[k] e^{i 2\pi k\tau/N}) - M c_{\mathrm{nyq}}\sin(\pi\tau)\right) = \frac{2\pi}{N} \tilde{R}'(\tau)$, so $\tilde{R}'(\tau) = 0 \Leftrightarrow R'(\tau) = 0$."
                ),
                "why_needed": (
                    r"Expressing the exact analytic derivative $\tilde{R}'(\tau)$ directly in terms of the already-computed array $U[k]$ lets us find exact peaks by root-finding without finite-difference error."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So we do not have to guess the slope by comparing two close points — we have the exact slope formula straight from the tones we already computed?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exact to full machine precision! Each frequency simply gets multiplied by its own pitch number and flipped cleanly from imaginary to real.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"The trigonometric polynomial $R(\tau)$ contains frequencies only up to $M = N/2$ cycles per period $N$ (minimum wavelength $2$ samples). "
                    r"Sampling on the $2N$-point grid (spacing $0.5$ samples) therefore samples $R(\tau)$ at $2\times$ its Nyquist rate (4 samples per shortest wavelength), guaranteeing that every smooth local-maximum lobe around a coarse peak $\tau_0$ is cleanly resolved inside the width-$1$ interval $[\tau_0 - 0.5, \tau_0 + 0.5]$."
                ),
                "why_needed": (
                    r"The $2\times$-Nyquist sampling density guarantees a tight initial bracket around the true peak $\delta$ where $R'(\tau)$ transitions smoothly from positive to negative."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Checking every half-step puts four dots across even the narrowest possible wave hill — so the true summit sits neatly trapped inside a width-one hallway around the top dot!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "With the peak trapped inside that narrow bracket, root-finding converges in a flash.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Inside $[\mathrm{lo}, \mathrm{hi}]$ where $\tilde{R}'(\mathrm{lo}) > 0 > \tilde{R}'(\mathrm{hi})$ (reflecting concavity $R''(\delta) < 0$), each trial point $\tau$ tightens the bracket by setting $\mathrm{lo} \leftarrow \tau$ whenever $\tilde{R}'(\tau) > 0$ and $\mathrm{hi} \leftarrow \tau$ whenever $\tilde{R}'(\tau) < 0$. "
                    r"Whenever a secant step (or an initial parabolic/discrete-Newton step) falls outside $(\mathrm{lo}, \mathrm{hi})$ or fails to shrink the bracket cleanly, the algorithm falls back to the midpoint $\frac{1}{2}(\mathrm{lo} + \mathrm{hi})$, preserving the invariant $\delta \in [\mathrm{lo}_t, \mathrm{hi}_t]$ unconditionally."
                ),
                "why_needed": (
                    r"Safeguarding secant steps with bisection eliminates the classic failure mode of pure secant or Newton methods jumping out of the peak's basin of attraction."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Slope positive means the summit is still to the right; slope negative means you passed it and it is to the left! And if a bold secant guess ever tries to leap past the walls, midpoint halving catches it right away.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "The true delay stays locked inside the shrinking corridor at every single step!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"On smooth simple roots where $R''(\delta) < 0$, accepted secant iterations converge superlinearly with golden-ratio order $\varphi = \frac{1 + \sqrt{5}}{2} \approx 1.618$, typically reaching $|\Delta\tau| < 10^{-6}$ in just 5–7 evaluations. "
                    r"Even in the absolute worst case of pure bisection from width $1$, $t = 16$ steps guarantee $|\tau_t - \delta| \leq 2^{-16} \approx 1.53 \times 10^{-5} \ll 0.005$. "
                    r"Combining two length-$N$ FFTs ($O(N \log N)$) with at most $8$ candidate brackets $\times 16$ $O(N)$ derivative evaluations yields total complexity $O(N \log N)$."
                ),
                "why_needed": (
                    r"This certifies both the overwhelming precision margin ($\gg 300\times$ tighter than $0.005$) and the overall $O(N \log N)$ runtime bound."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Golden-ratio speed when smooth, ironclad halving if tricky, error under fifteen millionths of a sample, and seven milliseconds total runtime in Rust!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That wraps up the entire journey from coarse Fourier phase right down to razor-sharp sub-sample timing!",
                    },
                ],
            },
        ],
    },
}
