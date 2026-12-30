"""Friendly everyday explanations, interactive Q&A, and step-by-step proof guides
for the first 28 Fourier theorem, lemma, and corollary nodes (FE01 through FM12).
"""

from __future__ import annotations

FRIENDLY_FOURIER_A: dict[str, dict] = {
    # ==================== FE01 ====================
    "FE01-T1": {
        "deep_explanation": (
            r"Discrete Parseval's identity states that the total energy of a signal is conserved identically between the time domain and the frequency domain, up to the normalization factor $N$ of the unnormalized DFT: $\sum_{k=0}^{N-1} |X[k]|^2 = N \sum_{n=0}^{N-1} x_n^2 = NE$. "
            r"Because the zero-frequency (DC) bin simply sums the raw samples ($X[0] = S = \sum_{n=0}^{N-1} x_n$), peeling off $|X[0]|^2 = S^2$ immediately isolates the combined spectral power of every oscillating (AC) frequency bin as the exact non-negative integer $A = NE - S^2$. "
            r"Practically, substation power meters, embedded ADC diagnostics, and ECG baseline monitors can measure total AC oscillation strength in a single $\Theta(N)$ integer pass without computing a single sine, cosine, or FFT butterfly. "
            r"For example, on $x = (1, 3, 5, 3)$ we have $S = 12$, $E = 44$, and $A = 4(44) - 12^2 = 32$, which matches the direct non-DC DFT energy $|-4|^2 + |0|^2 + |-4|^2 = 32$ bit for bit."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait, if a power meter wants to know how much buzzing and wiggling is inside a live electrical signal, does it really have to break the whole wave apart into individual musical notes first?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Not at all! Think of your monthly utility bill as one big pile of coins. Whether you count all the coins in your hand right now or sort them into separate jars by pitch on a stereo equalizer, the total amount of energy is strictly locked together.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And here is the neatest shortcut in signal engineering: the flat, steady hum sitting underneath the wiggle is just the plain running sum of the readings! Once you know the total energy and subtract out that steady background slice, everything left over is the exact total energy of all the wiggles combined.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "That means a tiny sensor chip on a wind turbine or a wearable heart monitor can measure total vibration strength with plain whole-number additions and multiplications, before ever waking up a heavy frequency analyzer.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the steady background level separate so cleanly from the wiggles?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "thoughtful",
                        "text": "Every pure ripple goes up and down equally over a full cycle, so its peaks and valleys balance out to zero on average. The steady baseline never moves at all, so it lives in its own private bucket completely separate from every ripple.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Like separating the flat ocean depth from the height of the waves rolling across the surface! Once you subtract the flat depth, only wave energy remains.",
                    },
                ],
            },
            {
                "question": "Can this shortcut tell me which single frequency is loudest?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Good catch — it tells you the combined loudness of every wiggle put together, like reading the master volume needle on an amplifier rather than checking each individual equalizer slider.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "That is why power substations and vibration monitors use it as a lightning-fast watchdog: it runs in microseconds on every batch and only triggers the full note-by-note analyzer when total wiggle energy spikes.",
                    },
                ],
            },
            {
                "question": "Why is the leftover wiggle energy guaranteed to be an exact whole number?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Even though individual frequency bins involve smooth spinning waves and messy decimals, all the twisted cross-terms cancel out completely when you add up every bin together.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "All that swirling wave geometry evaporates right back into a crisp whole-number recipe with zero rounding dust left behind!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof expands the total spectral energy $\sum_{k=0}^{N-1} |X[k]|^2$ by multiplying each DFT bin by its complex conjugate and swapping the order of summation so the frequency index $k$ moves inside. "
            r"The inner sum over roots of unity evaluates to $N$ on the diagonal $n = m$ and cancels to $0$ whenever $n \neq m$, collapsing the double sum directly to $NE$. "
            r"Subtracting the DC bin squared magnitude $|X[0]|^2 = S^2$ leaves $\sum_{k=1}^{N-1} |X[k]|^2 = NE - S^2 = A$, which is necessarily a non-negative integer."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"For real samples $x_n$, the squared magnitude of bin $k$ expands as $|X[k]|^2 = X[k]\overline{X[k]} = \sum_{n=0}^{N-1} \sum_{m=0}^{N-1} x_n x_m W_N^{k(n-m)}$, because conjugating $W_N^{km}$ flips its sign in the exponent. "
                    r"Swapping the finite outer sum over $k$ inside the sums over $n$ and $m$ isolates the purely geometric phase factor $\sum_{k=0}^{N-1} W_N^{k(n-m)}$ for each sample pair $(n, m)$."
                ),
                "why_needed": (
                    r"Without exchanging the summation order, the sample values $x_n$ remain entangled inside each frequency bin and the universal cancellation of the roots of unity cannot be applied."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Why rearrange the additions before computing anything? Does changing the order really change what we can see?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "It is like sorting a messy stack of receipts by store instead of by date! Once you group all the spinning waves for each pair of readings together, a hidden cancellation jumps right off the page.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Defining the single complex rotation $\zeta = W_N^{n-m} = e^{-i 2\pi(n-m)/N}$ turns the inner sum into a plain geometric sum $\sum_{k=0}^{N-1} \zeta^k$. "
                    r"On the diagonal where $n = m$, the exponent is zero so $\zeta = 1$, and summing $1$ across all $N$ frequency bins gives exactly $N$."
                ),
                "why_needed": (
                    r"The diagonal terms $n = m$ are the sole survivors of the double sum and directly produce the factor $N$ multiplying each squared sample $x_n^2$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "When a reading gets paired with itself, the spinning pointer never rotates at all — it just points straight ahead every single step!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Exactly! Adding up that steady forward arrow once for every bin builds a clean copy of the signal's own energy, scaled up by the number of bins.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Whenever $n \neq m$, the difference satisfies $1 \leq |n - m| < N$, so $\zeta = e^{-i 2\pi(n-m)/N}$ is a nontrivial $N$-th root of unity with $\zeta \neq 1$ and $\zeta^N = 1$. "
                    r"By the finite geometric series formula, $\sum_{k=0}^{N-1} \zeta^k = (1 - \zeta^N)/(1 - \zeta) = 0$, proving the orthogonality relation $\sum_{k=0}^{N-1} W_N^{k(n-m)} = N\delta_{n,m}$ and collapsing the double sum to $N \sum_{n=0}^{N-1} x_n^2 = NE$."
                ),
                "why_needed": (
                    r"If off-diagonal pairs $n \neq m$ failed to cancel completely, cross-products $x_n x_m$ would survive and total spectral energy would depend on sample order rather than solely on $E$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Now picture two different readings paired together: their arrows march around a clock face in evenly spaced spokes, pulling equally in every direction until they cancel dead center at zero!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "So every single mismatch wipes itself out cleanly, leaving only the readings matched with themselves. No wonder the formula shrinks so dramatically!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Separating the $k = 0$ term from $\sum_{k=0}^{N-1} |X[k]|^2 = NE$ and substituting $|X[0]|^2 = (\sum_{n=0}^{N-1} x_n)^2 = S^2$ gives $\sum_{k=1}^{N-1} |X[k]|^2 = NE - S^2 = A$. "
                    r"Because $N, E, S \in \mathbb{Z}$ and every squared magnitude $|X[k]|^2 \geq 0$, the result $A$ is guaranteed to be an exact non-negative integer."
                ),
                "why_needed": (
                    r"Removing the DC bin isolates genuine oscillatory AC content from constant offset and guarantees the integer quantity $NE - S^2$ can never turn negative."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Now we just lift out the steady flat-line bin from the grand total, and boom — every remaining wiggle adds up to one exact whole number that can never go below zero!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Zero floating-point drift, zero trigonometric tables, and rock-solid proof that the number is always non-negative.",
                    },
                ],
            },
        ],
    },
    "FE01-T2": {
        "deep_explanation": (
            r"This theorem reveals that the scaled Parseval AC energy $A = NE - S^2$ is algebraically identical to two classical measures of spread: $N$ times the sum of squared deviations around the mean ($N \sum_{n=0}^{N-1} (x_n - \bar{x})^2$) and the sum of squared differences over all unordered pairs of samples ($\sum_{0 \leq i < j < N} (x_i - x_j)^2$). "
            r"This bridge unifies frequency-domain engineering with statistics and geometry: AC oscillation energy is literally the signal's variance scaled by $N^2$, measuring how strongly samples disagree with their average and with one another. "
            r"Consequently, $A = 0$ holds if and only if every pair of samples is equal, certifying that a signal has zero non-DC spectral energy precisely when it is completely flat and constant. "
            r"Better yet, computing $NE - S^2$ in integer arithmetic avoids the notorious floating-point catastrophic cancellation that ruins $E - S^2/N$ when a tiny ripple rides atop a large DC offset."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Hold on — earlier we talked about AC wiggle energy as a frequency thing, and now people are calling the exact same number a measure of spread around the average? How can two totally different ideas match identically?",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "Think about a group of friends standing at different heights on a staircase. How much the group wiggles in rhythm is really just another way of asking how far each person stands from the group's average step — or how far apart every pair of friends stands from each other!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "And that makes the zero case painfully obvious! The only way every pair of friends has zero height gap between them is if everybody is standing on the exact same flat step — meaning the signal is a completely dead, flat line.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "urgent",
                "text": "Plus, keeping the formula in pure whole numbers saves you from a classic computer bug! If a tiny hum sits on top of a huge steady voltage, subtracting two huge rounded decimals wipes out the tiny ripple, whereas whole-number arithmetic preserves every bit of it.",
            },
        ],
        "interactive_qa": [
            {
                "question": "If every reading jumps up by the exact same amount, does the wiggle energy change?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Not by a single drop! If you lift the entire staircase up by ten floors, the gap between every pair of friends stays completely unchanged.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "That makes total sense — shifting the whole signal upward only changes the steady baseline, never how much it bounces around.",
                    },
                ],
            },
            {
                "question": "Why does decimal subtraction fail when the ripple is tiny compared to the baseline?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Imagine weighing a giant truck with a feather on the hood, then weighing the empty truck on a scale that only keeps a handful of digits, and subtracting the two numbers. The rounding error on the truck completely swallows the feather!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "skeptical",
                        "text": "In power-grid or heartbeat monitoring, a tiny fault ripple sitting on a big baseline can vanish — or even look slightly negative — unless you stick to exact whole-number arithmetic.",
                    },
                ],
            },
            {
                "question": "Could a bouncing signal somehow cancel out to zero wiggle energy?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Never! Because every difference between two readings gets squared before adding, negative dips turn positive too. Two different readings always add strictly positive energy.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "So zero wiggle energy is an ironclad fingerprint: the signal must be completely flat from start to finish.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof establishes both equivalent forms of $A = NE - S^2$ through direct algebraic expansion. "
            r"Expanding the centered squared deviation sum around $\bar{x} = S/N$ collapses directly to $NE - S^2$, and applying Lagrange's identity rewrites the sum of all pairwise squared differences into the exact same expression. "
            r"Non-negativity of every squared pair immediately characterizes $A = 0$ as constant signals, while contrasting exact integer evaluation against floating-point subtraction explains why catastrophic cancellation is eliminated."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Expanding $(x_n - \bar{x})^2 = x_n^2 - 2\bar{x}x_n + \bar{x}^2$ and summing over $n = 0, \ldots, N-1$ gives $E - 2\bar{x}S + N\bar{x}^2$. "
                    r"Multiplying through by $N$ and substituting $N\bar{x} = S$ converts this to $NE - 2S^2 + S^2 = NE - S^2 = A$."
                ),
                "why_needed": (
                    r"This identity connects frequency-domain AC energy directly to sample variance, proving that $A$ measures dispersion around the mean rather than raw amplitude."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So measuring how far each reading sits from the average and multiplying everything out lands on the exact same formula as our frequency-energy shortcut?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right on the nose! Two completely different perspectives — ripples in frequency and spread around the mean — fold down to the exact same expression.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Lagrange's identity rewrites the sum over all unordered pairs $0 \leq i < j < N$ as half the full double sum $\frac{1}{2} \sum_{i=0}^{N-1} \sum_{j=0}^{N-1} (x_i^2 - 2x_i x_j + x_j^2)$, since $i = j$ contributes zero and each $i \neq j$ pair appears twice. "
                    r"Evaluating the three separable sums yields $\frac{1}{2}(NE - 2S^2 + NE) = NE - S^2 = A$."
                ),
                "why_needed": (
                    r"Rewriting $A$ as a sum of pairwise squared differences removes the mean $\bar{x}$ altogether and makes shift invariance and equality conditions transparent."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Notice how clever that is: instead of comparing every reading to an average in the middle, you compare every reading directly against every other reading!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "And even though comparing every pair one by one would take ages on a long recording, our simple formula computes the exact same grand total in a single fast sweep.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because every real square $(x_i - x_j)^2$ is non-negative, their sum $A = \sum_{0 \leq i < j < N} (x_i - x_j)^2$ can equal zero if and only if every single term vanishes simultaneously. "
                    r"Thus $A = 0$ holds if and only if $x_i = x_j$ for all pairs $(i, j)$, meaning $x_0 = x_1 = \ldots = x_{N-1}$ is strictly constant."
                ),
                "why_needed": (
                    r"This furnishes a sharp, zero-false-positive diagnostic criterion for detecting a dead sensor, stuck ADC line, or pure DC signal."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Think of a jar where you only drop in zero or positive coins — the only way the jar stays completely empty is if every single drop was zero!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "So if the wiggle meter reads zero, every single reading in the whole clip had to be completely identical — zero exceptions.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"When a small AC ripple rides on a huge constant offset, $S^2/N$ nearly equals $E$, so floating-point subtraction $E - S^2/N$ subtracts two nearly equal rounded numbers and loses most or all significant digits (catastrophic cancellation). "
                    r"Evaluating $NE - S^2$ strictly in integer arithmetic performs exact multiplication and subtraction with zero rounding error."
                ),
                "why_needed": (
                    r"This explains why real-time firmware and substation meters should keep $N, E, S$ in exact integers rather than converting early to floating-point variance formulas."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "This step is pure software gold! In everyday code, subtracting two huge rounded decimals can destroy a tiny real signal or even spit out a nonsense negative number.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Keeping the whole calculation in crisp integers means even a whisper-quiet ripple on a giant baseline comes through loud, clear, and exact.",
                    },
                ],
            },
        ],
    },
    "FE01-C1": {
        "deep_explanation": (
            r"This corollary turns the exact Parseval integer formula into a rock-solid hardware and software guarantee. "
            r"Under 16-bit ADC sensor bounds ($N \leq 2^{15}$ samples and $|x_n| \leq 2^{15}$), worst-case bounding proves that the running sum $|S| \leq 2^{30}$, the energy $E \leq 2^{45}$, and the scaled AC energy $0 \leq A \leq NE \leq 2^{60} < 2^{63} - 1$ all fit comfortably inside standard signed 64-bit integers with zero risk of silent overflow. "
            r"Furthermore, because $S$ and $E$ depend solely on how many times each sample value appears and never on sample ordering, collapsing the stream into a frequency histogram of distinct values $v_r$ and counts $c_r$ reproduces $S$, $E$, and $A$ identically. "
            r"Even at the absolute extreme of $32{,}768$ samples all equal to $-32{,}768$, $NE = 2^{60} \approx 1.15 \times 10^{18}$ sits eightfold below the signed 64-bit ceiling."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "skeptical",
                "text": "Wait a second — multiplying tens of thousands of readings by their own squares sounds like it could make gigantic numbers! Could a standard computer counter run out of room and wrap around into nonsense?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "I love that you always check the ceiling first! Even if we cram the absolute maximum number of readings at the loudest extreme a sixteen-bit sensor can produce, the biggest intermediate product still stays eight times smaller than a standard sixty-four-bit whole-number counter.",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "And there is a fun bonus trick tucked inside: if lots of readings repeat the same value, you do not have to add them one by one! Just tally how many times each reading showed up, like sorting coins into neat stacks before multiplying each stack's height by its coin value.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "Between guaranteed overflow safety and exact tally grouping, embedded engineers get an algorithm that is both fast and mathematically bulletproof on every possible input.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why check the absolute worst-case signal instead of typical real-world data?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "urgent",
                        "text": "Because real-world hardware fails right when something extreme happens — like a lightning surge pinning every sensor reading to its maximum limit! A worst-case ceiling guarantees the meter stays accurate right during an emergency.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "thoughtful",
                        "text": "That makes sense — you design a bridge for the heaviest convoy possible, not just an average Tuesday afternoon.",
                    },
                ],
            },
            {
                "question": "Does sorting readings into a tally throw away information about rhythm?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "It does throw away which exact pitch or timing happened when, but remember — total wiggle energy only cares about the mix of heights, never the order they arrived in! Shuffling the deck leaves the total spread untouched.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "So if a sensor only produces a small handful of distinct readings, grouping them into counts gives the exact same total wiggle energy with far fewer multiplications.",
                    },
                ],
            },
            {
                "question": "What if a future sensor has even more precision or longer windows?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Then you simply step up to a double-wide whole-number counter! The exact same safety blueprint tells you right away how many bits you need before writing a single line of code.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Measure the tallest box before you pick the moving truck — simple, practical, and zero surprises.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof checks worst-case integer bit-widths by bounding $|S|$, $E$, and $NE$ from above using the triangle inequality under the 16-bit sensor limits $N \leq 2^{15}$ and $|x_n| \leq 2^{15}$. "
            r"Comparing $2^{60}$ against $2^{63} - 1$ confirms signed 64-bit safety with three bits of headroom. "
            r"Finally, factoring repeated values by distributivity proves that computing moments from a value-count histogram is strictly exact."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Applying the triangle inequality with $N \leq 2^{15}$ and $|x_n| \leq 2^{15}$ gives $|S| \leq \sum_{n=0}^{N-1} |x_n| \leq 2^{15} \cdot 2^{15} = 2^{30}$. "
                    r"Squaring the amplitude bound yields $x_n^2 \leq 2^{30}$, so summing over at most $2^{15}$ samples bounds total time-domain energy by $E \leq 2^{15} \cdot 2^{30} = 2^{45}$."
                ),
                "why_needed": (
                    r"Bounding both running accumulators $S$ and $E$ upfront guarantees that neither intermediate sum can overflow during the linear pass over the input buffer."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So first we check the running sum and the running sum of squares at absolute full blast?",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Yep! Even if every single reading slams against the wall at once, both running totals stay way below the limits of a standard counter.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $S^2 \geq 0$ and $A = NE - S^2 \geq 0$, the AC energy sits cleanly inside $0 \leq A \leq NE$. "
                    r"Multiplying the worst-case bounds $N \leq 2^{15}$ and $E \leq 2^{45}$ gives $NE \leq 2^{60} \approx 1.15 \times 10^{18}$, which is strictly smaller than the signed 64-bit maximum $2^{63} - 1 \approx 9.22 \times 10^{18}$ (and leaves vast headroom in 128-bit integers)."
                ),
                "why_needed": (
                    r"Even when $S$ and $E$ fit individually, multiplying $N$ by $E$ could overflow unless $NE$ itself is verified below $2^{63} - 1$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "And the biggest single step — multiplying the count of readings by the total squared energy — still leaves an eight-times safety cushion below the ceiling!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That cushion turns a scary wraparound risk into a certified guarantee across every valid recording.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Partitioning the $N$ sample indices by their distinct values $v_r$ (at most $D \leq \min(N, 2^{16})$ distinct levels for 16-bit inputs) with multiplicities $c_r$ allows factoring each common value out of the sum. "
                    r"By distributivity, $\sum_{n=0}^{N-1} x_n^p = \sum_r c_r v_r^p$ for both $p = 1$ and $p = 2$, so $S$, $E$, and $A = NE - S^2$ are strictly invariant under histogram aggregation."
                ),
                "why_needed": (
                    r"This confirms that deduplicating repeated values into a count table introduces zero approximation error while slashing work on low-cardinality or quantized streams."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So if a signal hits the same reading five hundred times, multiplying that value by five hundred gives the exact same answer as adding it five hundred times?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Identical down to the last digit! Grouping identical readings into tallies is pure bookkeeping magic with zero loss of accuracy.",
                    },
                ],
            },
        ],
    },
    # ==================== FE05 ====================
    "FE05-T1": {
        "deep_explanation": (
            r"When a continuous cosine tone $x_f(t) = \cos(2\pi f t)$ is sampled uniformly at rate $f_s$, the discrete sequence $x_f[n] = \cos(2\pi f n / f_s)$ loses the ability to distinguish arbitrarily high frequencies from slower baseband tones in $[0, f_N]$ where $f_N = f_s/2$ is the Nyquist frequency. "
            r"This theorem proves that every non-negative integer frequency $f$ masquerades as one and only one alias frequency $f_a \in [0, f_N]$, given explicitly by the modular folding map $f_a = \min(f\,\mathrm{mod}\,f_s, f_s - (f\,\mathrm{mod}\,f_s))$. "
            r"Two symmetries drive this collapse: shifting $f$ by any multiple of $f_s$ adds an integer number of full $2\pi$ revolutions per sample, and reflecting $r$ across $f_N$ to $f_s - r$ merely flips the rotation direction of a cosine wave without changing its real projection. "
            r"For instance, at $f_s = 100$ Hz ($f_N = 50$ Hz), a $70$ Hz tone produces the exact same samples as a $30$ Hz tone at every single sample tick $n \in \mathbb{Z}$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Have you ever watched a movie where a fast-spinning bicycle wheel suddenly looks like it is rolling slowly backward? Is that really the same thing that happens to sound waves in digital audio?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "It is the exact same illusion! A movie camera only snaps a set number of snapshots per second. If a spoke whips almost all the way around between two snapshots, your eyes connect the dots the short way and see a slow, gentle spin instead of a frantic blur!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "Sound recorders and radio receivers do the exact same snapshot trick. Any tone faster than half the snapshot rate folds right back down into the slow range, pretending to be a completely different pitch — and for any input pitch, there is one exact imposter pitch it mimics at every single snapshot.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "That is why audio engineers put a gentle filter in front of every microphone converter, and why clever radio engineers actually harness this folding on purpose to tune down super-fast sky signals without bulky hardware!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why is half the snapshot rate the magic dividing line?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "To capture a wave honestly, you need at least two snapshots per full up-and-down cycle — one near a crest and one near a valley. Faster than half the snapshot rate, the wave finishes more than half a swing between pictures, so the dots line up like a slower wave instead.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Like taking one photo every second of a pendulum that swings faster than half a beat per second — you can no longer tell which swing you caught!",
                    },
                ],
            },
            {
                "question": "Could a fast tone pretend to be two different slow tones at once?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Never! Inside the slow home band from zero up to half the snapshot rate, every single pitch leaves its own unique footprint on the very first step after zero. So each fast tone maps to one and only one slow twin.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "amused",
                        "text": "Lots of fast frequencies share the same costume, yes — like a whole crowd wearing the same disguise — but each individual fast frequency only ever wears one disguise.",
                    },
                ],
            },
            {
                "question": "What happens if a tone spins at the exact snapshot rate?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Every time the camera clicks, the bicycle spoke has spun all the way back to twelve o'clock! Looking only at the snapshots, the wheel appears totally frozen at zero speed.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "A furious blur looks completely motionless — no wonder unguarded high frequencies can sneak into recordings as phantom steady offsets!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof first shows that reducing $f$ modulo $f_s$ and reflecting $r$ to $f_s - r$ leave every discrete cosine sample $x_f[n] = \cos(2\pi f n / f_s)$ unchanged by $2\pi$-periodicity and even symmetry of cosine. "
            r"Choosing $f_a = \min(r, f_s - r)$ places the aliased frequency inside the principal Nyquist band $[0, f_N]$. "
            r"Finally, evaluating two alias-equivalent baseband frequencies at $n = 1$ invokes the strict monotonicity of $\cos(\theta)$ on $[0, \pi]$ to prove uniqueness."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Write $f = q f_s + r$ with quotient $q \in \mathbb{Z}_{\geq 0}$ and remainder $r \in \{0, \ldots, f_s - 1\}$. "
                    r"Substituting into $x_f[n] = \cos(2\pi(qf_s + r)n / f_s) = \cos(2\pi q n + 2\pi r n / f_s)$ drops the integer multiple $2\pi q n$ by $2\pi$-periodicity of cosine, leaving $x_f[n] = x_r[n]$ for every integer $n$."
                ),
                "why_needed": (
                    r"This reduces infinitely many possible input frequencies $f \geq 0$ down to the single finite residue interval $[0, f_s - 1]$ without changing a single sample."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So any full extra spins that finish completely between two camera clicks are totally invisible?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Completely invisible! Whether a spoke makes zero full turns or a hundred full turns between snapshots, all the camera ever sees is the leftover partial turn.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For the mirror residue $f_s - r$, we have $x_{f_s - r}[n] = \cos(2\pi n - 2\pi r n / f_s) = \cos(-2\pi r n / f_s)$ by $2\pi$-periodicity. "
                    r"Since cosine is an even function ($\cos(-\theta) = \cos(\theta)$), this equals $\cos(2\pi r n / f_s) = x_r[n]$, proving that $r$ and $f_s - r$ generate identical sample sequences."
                ),
                "why_needed": (
                    r"Periodicity alone only narrows $f$ to $[0, f_s)$; cosine's even symmetry is what folds the upper half $(f_N, f_s)$ back down into the Nyquist band $[0, f_N]$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Think about a clock hand sweeping forward by ten minutes versus backward by ten minutes — its horizontal shadow on the floor lands in the exact same spot!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That horizontal-shadow mirror symmetry is why a frequency slightly below the snapshot rate disguises itself as a gentle slow frequency right above zero.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Splitting on the Nyquist midpoint $f_N = f_s / 2$: if $r \leq f_N$, then $f_a = \min(r, f_s - r) = r$ already lies in $[0, f_N]$. "
                    r"If instead $r > f_N$, then $f_N < r < f_s$ implies $0 < f_s - r < f_N$, so $f_a = f_s - r$ lands strictly inside $(0, f_N)$."
                ),
                "why_needed": (
                    r"Checking both cases verifies that $\min(r, f_s - r)$ always produces a valid frequency inside the principal baseband $[0, f_N]$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "If the leftover step is less than half a lap, we keep it; if it is more than half a lap, we measure the shorter shortcut back to the top instead.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Either way, the shorter distance around the dial can never be more than half a lap!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Suppose two baseband frequencies $u, v \in [0, f_N]$ produce identical discrete samples $x_u[n] = x_v[n]$ for all $n$. "
                    r"Evaluating at just $n = 1$ gives $\cos(\pi u / f_N) = \cos(\pi v / f_N)$, and because $\cos(\theta)$ is strictly decreasing on $[0, \pi]$ (hence injective), we must have $u = v$."
                ),
                "why_needed": (
                    r"Without this uniqueness check, the aliased baseband frequency might not be well-defined, leaving room for two distinct answers inside $[0, f_N]$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Here is the clincher: as a clock hand moves from twelve o'clock down to six o'clock, its vertical height drops steadily without ever repeating itself.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "So just looking at the very first snapshot after start is enough to lock down one unique slow frequency — no two frequencies in the home band can ever impersonate each other!",
                    },
                ],
            },
        ],
    },
    "FE05-T2": {
        "deep_explanation": (
            r"This theorem gives the modular aliasing map a vivid geometric and physical interpretation: $\mathcal{A}_{f_s}(f)$ equals the Euclidean distance $\min_{k \in \mathbb{Z}} |f - k f_s|$ from $f$ to the nearest integer multiple of the sampling rate $f_s$. "
            r"As $f$ sweeps upward through consecutive Nyquist zones $m = \lfloor f / f_N \rfloor$ of width $f_N$, the aliased frequency bounces back and forth between $0$ and $f_N$ like an accordion or periodic triangle wave: rising linearly as $\delta = f - m f_N$ in even zones ($m = 0, 2, 4, \ldots$) and falling linearly as $f_N - \delta$ in odd zones ($m = 1, 3, 5, \ldots$). "
            r"Crucially, for sine components $y_f[n] = \sin(2\pi f n / f_s)$, even Nyquist zones preserve polarity ($+\sin$) while odd Nyquist zones flip the sign ($-\sin$), causing spectral inversion where high and low pitches trade places inside the band. "
            r"Direct-IF software-defined radios rely on this exact parity law to subsample high-frequency carriers intentionally and know immediately whether to flip the spectrum back in software."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — if I slowly turn a radio dial higher and higher past the snapshot limit, does the fake frequency jump randomly around, or does it follow a smooth pattern?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Picture folding a long paper ribbon back and forth like a handheld paper fan! As you slide your finger steadily along the ribbon, your finger sweeps up from zero to the top edge, bounces cleanly off the crease back down to zero, and bounces up again in a crisp zigzag!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And here is the wild plot twist for music or radio channels sitting on a downward-sloping fold: everything gets mirror-flipped! High notes trade places with low notes, and sine waves flip completely upside down.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "Engineers call each panel of that paper fan a Nyquist zone. Knowing whether your station lives in an even panel or an odd panel tells a modern software radio whether the broadcast arrives right-side up or mirror-reversed!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the fake frequency equal the distance to the nearest multiple of the snapshot rate?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because every exact multiple of the snapshot rate looks completely frozen — like zero speed! So how fast a wave appears to move is simply how far off it sits from the closest frozen multiple, whether slightly above it or slightly below it.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Oh, that is so intuitive! Being just below a frozen multiple makes it creep slowly backward, while being just above makes it creep slowly forward at the same apparent speed.",
                    },
                ],
            },
            {
                "question": "Why do cosine waves stay right-side up in odd zones while sine waves flip upside down?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Imagine walking backward along a perfectly symmetric hill versus walking backward along a ramp that starts at zero and goes up. The symmetric hill looks identical in reverse, but the rising ramp becomes a falling ramp!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "In real radio signals, you have both shapes blended together, so that upside-down flip in odd zones reverses the whole frequency ordering of the channel — and software easily flips it right back once you know the zone number.",
                    },
                ],
            },
            {
                "question": "Why would radio engineers ever sample a station in a higher folded zone on purpose?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "Cost and battery life! Instead of running a blazing-fast converter or building extra analog frequency mixers, you let the paper-fan fold gently drop a narrow high-frequency radio channel straight into a slower, cheaper digital chip.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Turning a bug that ruins bad audio recordings into a clever free down-shifter for radio receivers — I love good engineering!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof first splits all integer multiples $k f_s$ into those at or below $f$ ($k \leq q$) and those strictly above $f$ ($k \geq q + 1$), showing that the nearest multiple achieves distance $\min(r, f_s - r)$. "
            r"Next, writing the Nyquist zone index $m = \lfloor f / f_N \rfloor$ by parity as $m = 2q + b$ ($b \in \{0, 1\}$) directly splits the remainder $r = b f_N + \delta$ into the rising even-zone branch and falling odd-zone branch. "
            r"Evaluating $\sin(2\pi f n / f_s)$ on each parity branch immediately exposes the sign preservation for even $m$ and phase inversion for odd $m$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Write $f = q f_s + r$ with $0 \leq r < f_s$. "
                    r"Every integer $k \leq q$ satisfies $|f - k f_s| = (q - k)f_s + r \geq r$ (minimized at $k = q$), while every $k \geq q + 1$ satisfies $|f - k f_s| = (k - q)f_s - r \geq f_s - r$ (minimized at $k = q + 1$), proving $\min_{k \in \mathbb{Z}} |f - k f_s| = \min(r, f_s - r) = \mathcal{A}_{f_s}(f)$."
                ),
                "why_needed": (
                    r"This identifies the algebraic modulo formula with nearest-lattice-point distance, explaining the geometric origin of aliasing and radar PRF unfolding."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So out of infinitely many mileposts along the number line, only the milepost right behind you and the one right ahead of you can possibly be the closest?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! Every other milepost is strictly farther away, so the shorter of those two neighbors always wins.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Write the 0-based Nyquist zone $m = \lfloor f / f_N \rfloor$ in binary parity form $m = 2q + b$ with $b \in \{0, 1\}$, and let $\delta = f - m f_N \in [0, f_N)$. "
                    r"Since $f_s = 2 f_N$, this yields $f = q f_s + (b f_N + \delta)$, identifying the remainder modulo $f_s$ precisely as $r = b f_N + \delta \in [0, f_s)$."
                ),
                "why_needed": (
                    r"Linking the Nyquist zone parity bit $b$ to the half-period remainder $r$ is the bridge between zone indexing and the two arms of the triangle wave."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Think of counting half-laps around a track: every pair of half-laps makes one full lap, and the single odd-or-even flag tells you whether you are on the front straightaway or the back straightaway!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That one single parity switch cleanly separates the rising panels of our paper fan from the falling ones.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"When the Nyquist zone $m$ is even ($b = 0$), the remainder is $r = \delta < f_N$, so $\mathcal{A}_{f_s}(f) = \min(\delta, f_s - \delta) = \delta$. "
                    r"For a sine carrier, $2\pi$-periodicity drops $2\pi q n$ and gives $\sin(2\pi f n / f_s) = \sin(2\pi q n + 2\pi \delta n / f_s) = +\sin(2\pi \delta n / f_s)$, preserving phase."
                ),
                "why_needed": (
                    r"This confirms that even Nyquist zones shift a signal downward cleanly with normal frequency orientation and untouched sine polarity."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "On an even panel of the fan, everything translates straight down without twisting — higher input pitch still sounds like higher aliased pitch, and the wave keeps its upright shape.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Nice and polite! No upside-down surprises on the even strips.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"When $m$ is odd ($b = 1$), $r = f_N + \delta \geq f_N$, so the closer multiple is $(q + 1)f_s$ and $\mathcal{A}_{f_s}(f) = f_s - (f_N + \delta) = f_N - \delta$. "
                    r"Substituting $f = (q + 1)f_s - (f_N - \delta)$ into the sine carrier and using odd symmetry $\sin(-\theta) = -\sin(\theta)$ gives $\sin(2\pi(q+1)n - 2\pi(f_N - \delta)n/f_s) = -\sin(2\pi(f_N - \delta)n/f_s)$, proving spectral inversion."
                ),
                "why_needed": (
                    r"Without tracking this minus sign, receivers subsampling an odd Nyquist zone would decode mirror-inverted audio or corrupted quadrature phase channels."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "On an odd panel, you are approaching the next full lap from underneath, so the leftover motion runs backward — flipping the sine wave upside down!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "That is why a software radio flips the spectrum whenever it tunes an odd zone: one simple sign flip untwists the whole broadcast!",
                    },
                ],
            },
        ],
    },
    "FE05-C1": {
        "deep_explanation": (
            r"This corollary verifies that the simplest possible constant-time implementation — computing $r = f\,\mathrm{mod}\,f_s$ and returning $f_s - r$ if $r > f_s/2$, else $r$ — is algebraically exact on every residue including the sensitive boundaries at DC ($r = 0$) and Nyquist ($r = f_N$). "
            r"Because $f_s$ is even, the midpoint $f_N = f_s/2$ is an exact integer, and the inequality $r \leq f_N$ is logically equivalent to $r \leq f_s - r$, so no special-case boundary logic is required. "
            r"Even at extreme inputs up to $f_i = 10^{12} < 2^{40}$ and $f_s \leq 10^9 < 2^{30}$, every intermediate operand sits orders of magnitude inside signed 64-bit integer range, replacing up to $5 \times 10^{11}$ naive folding steps with a single $O(1)$ hardware remainder instruction per query."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — if someone hands you a frequency in the trillions, couldn't you just keep folding it back step by step until it lands inside the safe zone?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "amused",
                "text": "Haha, if you folded a trillion-cycle tone one step at a time, your computer would be grinding away for minutes! One single clock-remainder step leaps straight over half a trillion folds in a single heartbeat.",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "And I love how clean the border cases turn out: sitting right at zero stays zero, and sitting right on the halfway crease stays right on the crease — zero awkward edge rules or fragile exceptions.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Best of all, even frequencies in the trillions fit effortlessly inside a standard sixty-four-bit whole number with billions of times of spare headroom, so tens of thousands of queries finish in a blink.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the halfway point itself not need a special exception?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Right at the halfway crease, the distance forward to zero and the distance backward to zero are completely tied! Whether you pick the left side or the right side, both give the exact same halfway frequency.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "No tie-breaking drama at all — both answers agree to the exact notch!",
                    },
                ],
            },
            {
                "question": "Why does the snapshot rate need to be an even whole number here?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Because cutting an even snapshot rate in half lands cleanly on a whole number with no messy half-step left over! That lets the quick check stay purely in crisp whole-number arithmetic.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "If the rate were odd, you could still compare twice the remainder against the rate, so the same idea generalizes cleanly — even rates just make the halfway check look extra tidy.",
                    },
                ],
            },
            {
                "question": "How much faster is one remainder compared to folding step by step?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "It is like taking an express elevator straight to the penthouse instead of climbing five hundred billion stairs! One tiny division step works at the exact same speed whether the pitch is ten or a trillion.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "Constant time no matter how wildly huge the input gets — now that is satisfying!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof checks three implementation guarantees in sequence: equivalence of the single threshold test $r > f_s/2$ to $\min(r, f_s - r)$, exact behavior at the two boundary points $r = 0$ and $r = f_N$, and 64-bit integer headroom across the full input range. "
            r"Together, these certify an exact, overflow-free $O(1)$-per-query and $\Theta(Q)$-total algorithm."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Adding $r$ to both sides of $r \leq f_s - r$ produces $2r \leq f_s$, which for even $f_s$ is equivalent to $r \leq f_s / 2$. "
                    r"Therefore, branching on $r > f_s / 2$ selects $f_s - r$ precisely when $f_s - r < r$ and selects $r$ otherwise, matching $\min(r, f_s - r)$ identically."
                ),
                "why_needed": (
                    r"This proves that the fast single-comparison implementation cannot disagree with the mathematical minimum formula at any residue."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So checking whether you passed the halfway mark is completely identical to checking which side is shorter?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "One hundred percent! Past halfway means the road back to the finish line is shorter than the road behind you; before halfway means staying put is shorter.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"At the DC endpoint $r = 0$, the condition $0 \leq f_N$ holds and the formula returns $0$, matching $\min(0, f_s) = 0$. "
                    r"At the Nyquist endpoint $r = f_N$, the condition $f_N \leq f_N$ holds and returns $f_N$, matching $\min(f_N, f_s - f_N) = f_N$ without any extra branch."
                ),
                "why_needed": (
                    r"Boundary inputs like DC ($r = 0$) and Nyquist ($r = f_N$) are classic sites for off-by-one bugs; explicit verification guarantees they work seamlessly."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Always test the fenceposts! Here, both fenceposts — zero and exact halfway — drop straight out of the exact same rule with zero special patches.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Fewer special cases mean cleaner code and zero hidden corner-case surprises.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $0 \leq f_i \leq 10^{12} < 2^{40}$ and $2 \leq f_s \leq 10^9 < 2^{30}$, both inputs sit more than 23 bits below the signed 64-bit maximum $2^{63} - 1$. "
                    r"Non-negative remainder $r = f_i\,\mathrm{mod}\,f_s \in [0, f_s - 1]$ and subtraction $f_s - r \in [1, f_s]$ therefore never overflow, running in $O(1)$ per query and $\Theta(Q)$ total time."
                ),
                "why_needed": (
                    r"Confirming bit-width safety and $O(1)$ per-query work ensures large batch queries complete reliably well inside strict time limits."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Even the biggest frequency in the trillions sits comfortably in the shallow end of a sixty-four-bit whole number, and subtracting a smaller number from a bigger one can never spill over.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Fast, safe, and totally fearless even on giant frequencies!",
                    },
                ],
            },
        ],
    },
    # ==================== FE11 ====================
    "FE11-T1": {
        "deep_explanation": (
            r"Hermitian conjugate symmetry is the exact frequency-domain fingerprint of a strictly real-valued signal: a discrete sequence $x$ lies in $\mathbb{R}^N$ if and only if its DFT obeys $X[(N - k)\,\mathrm{mod}\,N] = \overline{X[k]}$ for every bin $k$. "
            r"Physically, a real signal has zero imaginary component, so every counterclockwise-spinning complex wave at frequency $+k$ must be paired with an equal-amplitude, opposite-phase clockwise wave at frequency $-k \equiv N - k$ so their vertical imaginary parts cancel cleanly at every time step. "
            r"The same mirror law immediately forces any self-paired bin to have zero imaginary part: the DC bin $X[0]$ is always real, and for even $N$ the Nyquist bin $X[N/2] = \sum_{n=0}^{N-1} (-1)^n x_n$ is always real too. "
            r"Because the correspondence works in both directions, satellites and audio encoders can transmit only the first half of the spectrum, while DSL modems and half-Fourier MRI scanners enforce mirror symmetry to guarantee strictly real time-domain waveforms."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — if a satellite only beams down the first half of a signal's frequency chart to save battery power, how on earth does the ground station rebuild the missing second half without losing a single detail?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Picture holding a mirror right down the middle of a butterfly! Every real-world signal — whether it is a guitar string, a heartbeat, or a radio wave — creates a frequency chart whose second half is an exact flipped mirror twin of the first half.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And it works in reverse too! In broadband modems and medical scanners, engineers intentionally build mirror-twin frequency charts so that when they turn the frequencies back into a live electrical voltage, the signal comes out purely real with zero phantom leftover twist.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "Two halves locked together like twin skaters spinning in opposite directions — their sideways pulls cancel completely, leaving a pure real-world motion and cutting storage and bandwidth straight in half!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do twin waves spinning in opposite directions create a purely real signal?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Imagine two dancers walking around a circle at the exact same speed, one clockwise and one counterclockwise, starting together on the right. Their up-and-down motions always cancel out perfectly, leaving only pure back-and-forth motion along a straight real line!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Oh, I can see that in my head! One goes up while the other goes down by the exact same amount, so together they slide strictly back and forth.",
                    },
                ],
            },
            {
                "question": "Why are the zero bin and the halfway bin forced to have no twist at all?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Those two bins sit right on the mirror crease — each one is its own twin! The only way a twist can equal its own upside-down reflection is if the twist is strictly zero.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "You can even see why directly: the zero bin just adds all the real readings up, and the halfway bin alternates plus and minus on real readings — neither can ever manufacture an imaginary twist.",
                    },
                ],
            },
            {
                "question": "What happens if a tiny glitch breaks the mirror symmetry before converting back?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "urgent",
                        "text": "Because the rule is strictly two-way, even a tiny mismatch between twin bins causes unwanted imaginary residue to leak right back into the reconstructed signal — which is a classic bug check in signal pipelines!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "A built-in lie detector for corrupted frequency charts!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof establishes the if-and-only-if equivalence by conjugating the forward DFT in one direction and the inverse DFT in the other. "
            r"In the forward direction, real samples stay fixed under conjugation while $W_N^{kn}$ flips to $W_N^{(N-k)n}$, immediately proving $X \in \mathcal{H}_N$ and forcing self-paired bins ($k = 0$ and $k = N/2$) to be real. "
            r"In the reverse direction, conjugating the inverse DFT and reindexing by the bijection $m = (N - k)\,\mathrm{mod}\,N$ shows $\overline{x_n} = x_n$, proving $x$ is strictly real."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Assume $x \in \mathbb{R}^N$, so $\overline{x_n} = x_n$, and take the complex conjugate of $X[k] = \sum_{n=0}^{N-1} x_n W_N^{kn}$. "
                    r"Since $\overline{W_N^{kn}} = W_N^{-kn} = W_N^{(N-k)n}$ (using $W_N^{Nn} = 1$), we obtain $\overline{X[k]} = \sum_{n=0}^{N-1} x_n W_N^{(N-k)n} = X[(N - k)\,\mathrm{mod}\,N]$, placing $X$ inside $\mathcal{H}_N$."
                ),
                "why_needed": (
                    r"This proves the forward half: every real-valued time signal automatically obeys mirror conjugate symmetry in the frequency domain."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So flipping the mirror on a real signal's frequency bin simply reverses the spin direction of every wave inside it?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right! Because the raw readings themselves are real and unchanged by flipping, reversing every wave's spin lands you straight on the partner bin across the circle.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Evaluating the mirror identity at $k = 0$ gives $\overline{X[0]} = X[0]$, forcing $\mathrm{Im}(X[0]) = 0$ so the DC bin is strictly real. "
                    r"When $N$ is even and $k = N/2$, the mirror index $N - N/2 = N/2$ maps the Nyquist bin to itself, forcing $\overline{X[N/2]} = X[N/2]$ — which matches the alternating real sum $X[N/2] = \sum_{n=0}^{N-1} (-1)^n x_n$."
                ),
                "why_needed": (
                    r"These two constraints explain why the DC and Nyquist bins carry only one real degree of freedom each instead of two, which is essential for exact half-spectrum packing."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Notice how the zero bin and the halfway bin are fixed right on the mirror line! Being your own reflection leaves zero room for any imaginary part.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And that saves two extra slots when engineers pack a real signal's spectrum tightly into memory!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For the converse, suppose $X \in \mathcal{H}_N$ and take the complex conjugate of the inverse DFT formula $x_n = \frac{1}{N} \sum_{k=0}^{N-1} X[k] W_N^{-kn}$. "
                    r"Conjugating term by term leaves $\frac{1}{N}$ unchanged and turns $W_N^{-kn}$ into $W_N^{kn}$, giving $\overline{x_n} = \frac{1}{N} \sum_{k=0}^{N-1} \overline{X[k]} W_N^{kn}$."
                ),
                "why_needed": (
                    r"To prove a reconstructed signal is real, we must show $\overline{x_n} = x_n$; conjugating the inverse transform sets up the direct comparison."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Now we test the other way around: suppose you start with a mirror-balanced frequency chart and flip the reconstructed signal upside down.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "If flipping the reconstructed signal leaves it completely unchanged, then it could never have had any imaginary part to begin with!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Substitute the symmetry condition $\overline{X[k]} = X[(N - k)\,\mathrm{mod}\,N]$ and change summation variables via the bijection $m = (N - k)\,\mathrm{mod}\,N$ on $\{0, \ldots, N - 1\}$. "
                    r"Because $W_N^{kn} = W_N^{(N-m)n} = W_N^{-mn}$, the sum becomes $\overline{x_n} = \frac{1}{N} \sum_{m=0}^{N-1} X[m] W_N^{-mn} = x_n$, proving $x_n \in \mathbb{R}$ for every sample."
                ),
                "why_needed": (
                    r"Completing the converse guarantees that enforcing Hermitian symmetry in the frequency domain is not just necessary, but completely sufficient to synthesize a strictly real waveform."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Re-labeling each bin to its mirror partner simply shuffles the exact same terms back into the original inverse recipe — proving the flipped signal equals the original!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "That is the exact green light that lets broadband modems and audio libraries rebuild real-world signals straight from half-charts without fear.",
                    },
                ],
            },
        ],
    },
    "FE11-T2": {
        "deep_explanation": (
            r"Even though a length-$N$ complex DFT contains $2N$ real coordinates (real and imaginary parts for $N$ bins), the Hermitian-symmetric subspace $\mathcal{H}_N$ preserves exact information conservation: its real dimension is $\mathrm{dim}_{\mathbb{R}}(\mathcal{H}_N) = N$ for every $N \geq 2$, whether even or odd. "
            r"Storing only the first $H = \lfloor N/2 \rfloor + 1$ bins captures all $N$ independent real degrees of freedom — two real endpoints ($X[0], X[N/2]$) plus $N/2 - 1$ interior complex bins when $N$ is even, or one real DC bin ($X[0]$) plus $(N - 1)/2$ interior complex bins when $N$ is odd. "
            r"Even better, reconstructing the redundant upper bins $m \in \{H, \ldots, N - 1\}$ via the reverse reflection $k = N - m$ always sweeps cleanly from $k = N - H$ down to $1$ inside $1 \leq k < N/2$ for both parities. "
            r"This single unified loop eliminates parity conditionals altogether, making real-to-complex FFT libraries and telemetry unpackers both simpler and completely lossless."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait a minute — if we start with ten plain real readings and turn them into ten frequency bins where each bin has two numbers, did we somehow invent ten extra numbers out of thin air?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "No free lunches in physics or bookkeeping! Every time you count up the genuinely independent knobs in a real signal's frequency chart, the tally comes out to the exact number of original readings — not one knob more, not one knob less.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And here is the programmer's favorite part: you might expect even-length clips and odd-length clips to need annoying separate reconstruction rules, because even clips have a special middle bin while odd clips do not. Instead, one single backward sweep fills in the missing mirror bins cleanly for both!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "Information is never duplicated for real and never thrown away — just packed neatly into half the shelf space and unpacked in one smooth reverse pass.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do even-length and odd-length signals end up with the exact same number of knobs as samples?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "In an even clip of six readings, two special bins sit flat with one number each, and two twin-pair bins hold two numbers each — two plus four makes six! In an odd clip of five readings, only the zero bin sits flat with one number, and two twin-pair bins hold two numbers each — one plus four makes five!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "That accounts for every single penny! The budget balances to the exact dollar whether the clip is even or odd.",
                    },
                ],
            },
            {
                "question": "How does one loop avoid mixing up even and odd lengths when rebuilding the second half?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "You just subtract the half-spectrum count from the total length to find your starting mirror bin, then walk backward down to bin one! For an even clip that automatically skips the middle bin; for an odd clip it starts right at the last stored bin.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "triumphant",
                        "text": "No branching, no off-by-one headache, and every single missing bin gets copied from its exact conjugate twin.",
                    },
                ],
            },
            {
                "question": "Does keeping only the first half of the frequency chart really save half the memory?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Almost exactly half — just one extra slot for the endpoints! On huge audio tracks, weather grids, or satellite telemetry streams, cutting data size and memory traffic in half is a gigantic win.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "thoughtful",
                        "text": "And since nothing is lost, it is pure compression powered by symmetry rather than approximation.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof checks even $N = 2M$ and odd $N = 2M + 1$ separately to count independent real coordinates in $\mathcal{H}_N$, showing both cases sum to exactly $N$. "
            r"In each parity case, it tracks the exact index range of the reflected index $k = N - m$ as $m$ runs from $H = \lfloor N/2 \rfloor + 1$ to $N - 1$. "
            r"Both cases map $m$ bijectively onto $k \in \{N - H, \ldots, 1\} \subset [1, N/2)$, proving the single branchless unpacking loop is exact."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"For even $N = 2M$ ($M \geq 1$), we have $H = M + 1$ and $N - H = M - 1$. "
                    r"The two self-conjugate bins $X[0], X[M] \in \mathbb{R}$ supply $2$ real coordinates while the $M - 1$ interior complex bins $\{X[k]\}_{k=1}^{M-1}$ supply $2(M - 1)$ real coordinates, totaling $2 + 2(M - 1) = 2M = N$, leaving the upper bins $m \in \{M + 1, \ldots, 2M - 1\}$ determined by reflection."
                ),
                "why_needed": (
                    r"Counting coordinates in the even case confirms exact $N$-dimensionality and identifies the exact set of redundant upper indices."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So in an even-length clip, the start bin and the dead-center bin take one real slot each, and the bins strictly between them take two slots each?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Bingo! Add them all up and you land right back on the original clip length, while every bin past the middle is a pure mirror copy.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"In this even case, as $m$ steps upward across $M + 1, \ldots, 2M - 1$, the reflected index $k = 2M - m$ steps downward from $M - 1 = N - H$ to $1$. "
                    r"Every reflected index therefore satisfies $1 \leq k \leq M - 1 < N/2$, touching neither DC ($k = 0$) nor Nyquist ($k = M$)."
                ),
                "why_needed": (
                    r"This guarantees that reflecting $m \mapsto N - m$ never accidentally duplicates the self-paired DC or Nyquist bins."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Walking backward from right before the center down to bin one automatically skips over the center bin so it never gets duplicated by mistake!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And skipping bin zero protects the steady baseline from ever being mirrored too.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For odd $N = 2M + 1$, we still have $H = \lfloor (2M + 1)/2 \rfloor + 1 = M + 1$, while $N - H = M$. "
                    r"Now only $X[0] \in \mathbb{R}$ is self-conjugate ($1$ real coordinate) and all $M$ bins $\{X[k]\}_{k=1}^{M}$ are free complex numbers ($2M$ real coordinates), totaling $1 + 2M = N$ with redundant bins $m \in \{M + 1, \ldots, 2M\}$."
                ),
                "why_needed": (
                    r"Verifying the odd case proves that absence of a Nyquist bin still preserves $\mathrm{dim}_{\mathbb{R}}(\mathcal{H}_N) = N$ identically."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "When the clip has an odd number of readings, there is no dead-center bin at all — just the lone starting bin plus evenly matched pairs all the way up!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And one plus twice the number of pairs still equals the exact clip length!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"In the odd case, as $m$ runs across $M + 1, \ldots, 2M$, the reflected index $k = (2M + 1) - m$ steps downward from $M = N - H$ to $1$, again satisfying $1 \leq k < N/2$. "
                    r"Because both parities share the identical reflection loop $k = N - H, \ldots, 1$, the unpacking operator $\mathcal{U}_N$ is a lossless, parity-free bijection onto $\mathcal{H}_N$."
                ),
                "why_needed": (
                    r"Unifying both parities into the exact same formula $k = N - H, \ldots, 1$ proves that one branchless loop handles every $N \geq 2$ without error."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Look at that harmony — whether the length is even or odd, the exact same starting formula walks straight down to bin one and rebuilds every missing bin!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "When two cases collapse into one clean rule with zero special checks, you know you have hit the true structure underneath.",
                    },
                ],
            },
        ],
    },
    "FE11-C1": {
        "deep_explanation": (
            r"This corollary unpacks two powerful practical consequences of Hermitian symmetry: even/odd spectral duality and guaranteed overflow-free sign negation. "
            r"Decomposing any real signal $x$ into its circularly even part $x_e[n] = \frac{1}{2}(x[n] + x[-n\,\mathrm{mod}\,N])$ and circularly odd part $x_o[n] = \frac{1}{2}(x[n] - x[-n\,\mathrm{mod}\,N])$ maps directly onto the real and imaginary parts of its spectrum: $\mathcal{F}_N(x_e) = \mathrm{Re}(X)$ is purely real and even, while $\mathcal{F}_N(x_o) = i\,\mathrm{Im}(X)$ is purely imaginary and odd. "
            r"The exact same symmetry lets engineers pack two independent real signals $(x, y)$ into one complex stream $z = x + iy$ and separate both DFTs from a single complex FFT. "
            r"Finally, under the bounded input specification $|\mathrm{re}_k|, |\mathrm{im}_k| \leq 10^9 < 2^{31} - 1$, flipping the sign to compute $-\mathrm{im}_k$ during Hermitian unpacking avoids the classic two's-complement minimum-integer overflow bug in both 32-bit and 64-bit signed arithmetic."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — does the real part and the imaginary part of a frequency bin actually mean something physical about the shape of the original sound wave?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Yes, and it is surprisingly pretty! Any wave can be split into a balanced, mirror-symmetric half — like a calm dome — and a lopsided, seesaw half that tilts up on the right and down on the left. The real half of the frequency chart belongs purely to the symmetric dome, and the imaginary half belongs purely to the lopsided seesaw!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And engineers pull a wild two-for-one trick with that! You can tuck two completely separate real audio channels into the real and imaginary slots of one signal, run a single frequency transform, and cleanly unzip both stereo channels at the other end!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "focused",
                "text": "Plus, when you flip the sign of the imaginary numbers to rebuild the second half of the chart, staying within one billion guarantees you never hit the notorious computer trap where negating the most negative integer overflows right back onto itself.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does a perfectly symmetric wave have zero imaginary part in its spectrum?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Pure cosine hills are symmetric and pure sine seesaws are lopsided! If your original wave is already completely symmetric, it only needs cosine hills to build it — zero sine seesaws needed, so the imaginary column sits at dead zero.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Cosines build the balanced domes and sines build the tilted seesaws — that finally makes the real and imaginary halves feel completely tangible!",
                    },
                ],
            },
            {
                "question": "How can two separate real recordings share one complex transform without getting tangled?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Because real signals have mirror-symmetric frequency charts, combining two of them breaks the mirror in a very specific, reversible way! Adding a bin to its flipped mirror partner cancels the second channel and hands back the first; subtracting them hands back the second.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "triumphant",
                        "text": "Two full audio channels transformed for the price of one — that is the exact engine behind fast stereo audio processors!",
                    },
                ],
            },
            {
                "question": "How could simply flipping a minus sign ever overflow a computer integer?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "dramatic",
                        "text": "Classic systems gotcha! In standard signed computer numbers, the negative side reaches one step farther than the positive side — so negating that very bottom value has nowhere positive to land and wraps right back around to negative!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Staying below one billion keeps us more than a billion steps away from that cliff edge, so flipping signs is always completely safe.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof uses DFT linearity and conjugate symmetry $X[-k\,\mathrm{mod}\,N] = \overline{X[k]}$ to identify the even and odd circular parts of $x$ with $\mathrm{Re}(X)$ and $i\,\mathrm{Im}(X)$. "
            r"Applying the same conjugate separation to $z = x + iy$ immediately extracts two real DFTs from one complex transform. "
            r"Finally, comparing $10^9$ against $2^{31} - 1$ confirms that integer negation $-\mathrm{im}_k$ cannot hit the asymmetric two's-complement minimum $-2^{31}$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because reversing time $n \mapsto -n\,\mathrm{mod}\,N$ reverses frequency $k \mapsto -k\,\mathrm{mod}\,N$ in the DFT, linearity plus Hermitian symmetry $X[-k\,\mathrm{mod}\,N] = \overline{X[k]}$ yields $\mathcal{F}_N(x_e)[k] = \frac{1}{2}(X[k] + \overline{X[k]}) = \mathrm{Re}(X[k])$. "
                    r"Likewise, $\mathcal{F}_N(x_o)[k] = \frac{1}{2}(X[k] - \overline{X[k]}) = i\,\mathrm{Im}(X[k])$, pairing circularly even signals with even real spectra and odd signals with odd imaginary spectra."
                ),
                "why_needed": (
                    r"This structural decomposition explains why zero-phase symmetric filters produce purely real frequency responses and why phase shift lives in the odd component."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So averaging a frequency bin with its mirror twin pulls out the symmetric part of the wave, and taking their difference pulls out the tilted part?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Spot on! Mirroring in time matches mirroring in frequency, so adding and subtracting cleanly separates the symmetric dome from the seesaw tilt.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Given two real signals $x, y \in \mathbb{R}^N$, forming $z = x + iy$ gives $Z[k] = X[k] + iY[k]$ by linearity and $\overline{Z[-k\,\mathrm{mod}\,N]} = X[k] - iY[k]$ by Hermitian symmetry of $X$ and $Y$. "
                    r"Adding and subtracting separates $\mathcal{F}_N(x)[k] = \frac{1}{2}(Z[k] + \overline{Z[-k\,\mathrm{mod}\,N]})$ and $\mathcal{F}_N(y)[k] = \frac{1}{2i}(Z[k] - \overline{Z[-k\,\mathrm{mod}\,N]})$ using a single complex FFT."
                ),
                "why_needed": (
                    r"This two-for-one identity is the algebraic foundation behind real-packed FFT algorithms that double throughput on stereo and half-size real transforms."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "This is literally the secret recipe used by high-speed audio and radio libraries: pack left and right tracks into one complex bundle, transform once, and unzip both cleanly!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "You get twice the real work out of the exact same transform engine with just a handful of additions at the end.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"In two's-complement signed arithmetic, only the minimum representable value ($-2^{31}$ in 32-bit or $-2^{63}$ in 64-bit) overflows upon unary negation. "
                    r"Because $|\mathrm{im}_k| \leq 10^9 < 2^{31} - 1 \approx 2.147 \times 10^9$, negating $\mathrm{im}_k$ to write $(\mathrm{re}_k, -\mathrm{im}_k)$ is strictly within range and overflow-free in both 32-bit and 64-bit signed integers."
                ),
                "why_needed": (
                    r"Verifying the negation range rules out undefined behavior in C/C++ or panic traps in debug Rust builds when flipping imaginary signs during unpacking."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "And because every imaginary reading stays well inside plus or minus one billion, flipping its sign never triggers that quirky bottom-edge computer bug?",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Never! You are over a billion counts away from the edge even in compact thirty-two-bit slots, and light-years away in sixty-four-bit slots.",
                    },
                ],
            },
        ],
    },
    # ==================== FE14 ====================
    "FE14-T1": {
        "deep_explanation": (
            r"When searching for the strongest oscillating carrier tone inside a real-valued sensor recording, a huge constant DC offset can easily dwarf the true signal and contaminate floating-point precision inside FFT butterflies. "
            r"This theorem proves that centering the signal by subtracting its sample mean ($\tilde{x}_n = x_n - \bar{x}$) surgical-strikes the zero-frequency bin to $\tilde{X}[0] = 0$ while leaving every single non-DC frequency bin $1 \leq k \leq N - 1$ mathematically untouched ($\tilde{X}[k] = X[k]$). "
            r"Combining this with Hermitian conjugate symmetry ($P[N - k] = P[k]$) confirms that every non-DC frequency above Nyquist $H = \lfloor N/2 \rfloor$ is a power mirror of a bin in $\{1, \ldots, H\}$, so searching only $1 \leq k \leq H$ is guaranteed to find the global dominant carrier. "
            r"In COSPAS-SARSAT emergency distress beacons and radio astronomy receivers, removing the mean first protects weak tones from precision loss when sitting atop million-unit DC drift."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "If an emergency radio beacon sends a quiet steady tone on top of a massive constant background hum, doesn't subtracting the average from every reading accidentally mess up the tone we are hunting for?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Not by a single hair! Subtracting the average is like lowering the floor of a room straight down to sea level: the steady background level drops cleanly to zero, while every single musical pitch bouncing inside the room keeps its exact height and rhythm!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And in real receiver code, that tiny cleanup is a lifesaver! Without subtracting the average first, gigantic steady numbers slosh through every stage of the transform and drown out a whisper-quiet beacon in rounding noise.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "Once the background floor is zeroed out, mirror symmetry lets us stop scanning halfway across the frequency dial too — every tone past the halfway mark is just an echo of one we already checked.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does subtracting a constant never change any oscillating pitch bin?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Every pure pitch bin tests the signal against a balanced wave that spends just as much time above zero as below zero. When you multiply a flat constant by a balanced wave and add it up, the positive halves and negative halves wipe each other out to zero!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "So a flat offset is completely invisible to every pitch except the zero-pitch bucket — subtracting it only ever empties that one bucket!",
                    },
                ],
            },
            {
                "question": "If the non-zero pitches are mathematically identical, why bother subtracting the average before running the transform?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "urgent",
                        "text": "Because computers have finite decimal precision! If your steady baseline is a million and your distress tone is only one, carrying that million through all the intermediate additions blurs out the small tone like trying to measure a ladybug on top of a whale.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Clearing the average upfront takes one tiny pass and keeps the whole dynamic range dedicated purely to the real oscillations.",
                    },
                ],
            },
            {
                "question": "Could the loudest pitch ever hide in the second half of the frequency chart?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Impossible for any real-world recording! Every bin in the upper half has the exact same loudness as its mirror twin in the lower half, so scanning from bin one up to the halfway bin is guaranteed to spot the true champion.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "Half the search work, cleaner numbers, and guaranteed exact peak detection!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof applies DFT linearity to the mean-centered sequence $\tilde{x}_n = x_n - \bar{x}$ and evaluates the constant geometric sum $\sum_{n=0}^{N-1} W_N^{kn}$ separately at $k = 0$ and at $1 \leq k \leq N - 1$. "
            r"At $k = 0$ the sum equals $N$ and cancels $X[0] = N\bar{x}$ to zero, whereas for every $k \neq 0$ the root-of-unity geometric series vanishes identically. "
            r"Invoking Hermitian symmetry for real $x$ shows $P[N - k] = P[k]$, establishing that the global non-DC maximum occurs inside $\{1, \ldots, \lfloor N/2 \rfloor\}$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because the DFT is a linear map, transforming $\tilde{x}_n = x_n - \bar{x}$ splits into two terms: $\tilde{X}[k] = \sum_{n=0}^{N-1} x_n W_N^{kn} - \bar{x} \sum_{n=0}^{N-1} W_N^{kn} = X[k] - \bar{x} \sum_{n=0}^{N-1} W_N^{kn}$. "
                    r"The entire effect of mean subtraction on every frequency bin therefore depends solely on the closed-form geometric sum $\sum_{n=0}^{N-1} W_N^{kn}$."
                ),
                "why_needed": (
                    r"Linearity isolates the constant-shift perturbation from the arbitrary signal $x$, letting us analyze it uniformly for every input."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So removing the average just subtracts the frequency chart of a flat horizontal line from the frequency chart of our original signal?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! Now we only need to check what a perfectly flat line looks like in every pitch bucket.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"At the zero-frequency bin $k = 0$, every factor $W_N^{0 \cdot n} = 1$, so $\sum_{n=0}^{N-1} W_N^{0} = N$. "
                    r"Since the sample mean is $\bar{x} = X[0] / N$, substituting gives $\tilde{X}[0] = X[0] - N(X[0]/N) = 0$, completely zeroing the DC component."
                ),
                "why_needed": (
                    r"Confirming $\tilde{X}[0] = 0$ verifies that the unwanted constant baseline has been completely eliminated from the spectrum."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "In the zero-pitch bucket, adding up the average once for every reading rebuilds the exact old steady total and cancels it clean to zero!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "The background floor is officially gone.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For any non-DC bin $1 \leq k \leq N - 1$, the complex ratio $W_N^k = e^{-i 2\pi k / N}$ is distinct from $1$ yet satisfies $(W_N^k)^N = e^{-i 2\pi k} = 1$. "
                    r"Applying the finite geometric series formula gives $\sum_{n=0}^{N-1} W_N^{kn} = (1 - W_N^{kN}) / (1 - W_N^k) = 0$, so $\tilde{X}[k] = X[k] - 0 = X[k]$ identically."
                ),
                "why_needed": (
                    r"This guarantees that zeroing the mean introduces zero distortion into any oscillating frequency bin we want to inspect."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "For every real oscillating pitch, the flat constant gets spun evenly all the way around a clock face — every spoke cancels an opposite spoke to exact zero!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Not even a tiny scratch on a single musical note! That is surgical precision.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $x \in \mathbb{R}^N$, Hermitian symmetry guarantees $X[N - k] = \overline{X[k]}$, hence equal spectral power $P[N - k] = |X[N - k]|^2 = |X[k]|^2 = P[k]$. "
                    r"Every non-DC bin above $H = \lfloor N/2 \rfloor$ duplicates a bin $N - k \in \{1, \ldots, H\}$, so searching only $1 \leq k \leq H$ finds the global non-DC maximum while mean centering prevents large DC offsets from eroding floating-point mantissa bits in FFT butterflies."
                ),
                "why_needed": (
                    r"This justifies cutting the peak search interval in half while explaining the practical numerical benefit of mean subtraction before the FFT."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Mirror symmetry means the second half of the dial holds no surprises — every loud note past halfway already appeared in the first half with identical loudness.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Combine that with clearing the massive steady baseline first, and our peak finder stays crisp and fast even on weak satellite signals!",
                    },
                ],
            },
        ],
    },
    "FE14-T2": {
        "deep_explanation": (
            r"When transforming a real-valued sequence of even length $N = 2M$, running a full length-$N$ complex FFT wastes half its work computing redundant conjugate mirror bins and imaginary inputs that are identically zero. "
            r"This theorem shows how to pack the even-indexed samples into the real slot and odd-indexed samples into the imaginary slot of a half-length complex vector $z_j = \tilde{x}_{2j} + i\tilde{x}_{2j+1}$ ($0 \leq j < M$), run a single $M$-point FFT $Z = \mathcal{F}_M(z)$, and unpack the exact scaled half-spectrum $2X[k]$ in $O(M)$ arithmetic. "
            r"Using Hermitian symmetry of the underlying even and odd real sub-transforms $E[k]$ and $O[k]$, adding and subtracting $Z[k]$ with $\overline{Z[M - k]}$ cleanly separates $2E[k]$ and $2iO[k]$, and one twiddle rotation $-iW_N^k$ recombines them into $2X[k]$. "
            r"Even scaling by $2$ is free when maximizing power, since $|2X[k]|^2 = 4P[k]$ preserves the dominant frequency bin $k^*$ identically without dividing by $2$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — if you have a thousand plain real sound readings, how on earth can you run a frequency transform of only half that size and still get the exact full answer?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Think of packing a two-lane highway of plain real numbers into a single-lane carpool! Every car carries one even-numbered reading in the driver's seat and the very next odd-numbered reading in the passenger seat — suddenly your line of cars is only half as long!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Then you run just one half-size transform on that shorter carpool! At the exit gate, mirror symmetry lets you smoothly separate the drivers from the passengers and blend them with one gentle phase twist to get twice every frequency bin — cutting both memory and math basically in half!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "And when you are only hunting for the loudest note, getting twice every bin is even nicer: multiplying every bar on the equalizer by four leaves the tallest bar in the exact same spot, so you do not even have to divide back out.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why don't the even readings and odd readings get scrambled together permanently?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because both groups came from pure real readings! Each group secretly obeys mirror symmetry on its own, while putting one in the passenger seat flips its mirror rule upside down — so adding and subtracting across the mirror pulls the two groups right back apart cleanly.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Like writing two secret messages on the same page, one right-side up and one mirror-flipped, so holding a mirror to the page lets you read each one separately!",
                    },
                ],
            },
            {
                "question": "What happens to the very last halfway frequency bin when unpacking?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "It is actually the easiest bin of all! The steady-average bin of the carpool holds the sum of all even readings in the driver slot and all odd readings in the passenger slot — so just subtracting passenger from driver hands you the exact alternating halfway bin immediately!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "No fancy twist needed at the halfway bin — just one plain subtraction!",
                    },
                ],
            },
            {
                "question": "Why keep the extra factor of two instead of dividing by two right away?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "When every frequency bin is scaled by the exact same positive constant, the loudest frequency stays the exact same loudest frequency! Skipping the divide saves hundreds of tiny arithmetic steps without changing a single decision.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "And in later algorithms like Hann windowing, that exact factor of two even makes the next step's fractions vanish into clean whole-number weights!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof pairs the classic radix-2 decimation-in-time identity $X[k] = E[k] + W_N^k O[k]$ with linearity of the packed half-size DFT $Z[k] = E[k] + iO[k]$. "
            r"Applying Hermitian symmetry of the real sub-transforms $E$ and $O$ yields $\overline{Z[M - k]} = E[k] - iO[k]$, forming a $2 \times 2$ linear system that isolates $2E[k]$ and $2iO[k]$. "
            r"Recombining with $-iW_N^k$ recovers $2X[k]$ for $1 \leq k < M$, while evaluating $k = M$ directly from $Z[0]$ completes the half-spectrum and preserves $\mathrm{arg\,max}$ via $|2X[k]|^2 = 4P[k]$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Let $E[k]$ and $O[k]$ denote the $M$-point DFTs of the even-indexed subsequence $(\tilde{x}_{2j})$ and odd-indexed subsequence $(\tilde{x}_{2j+1})$. "
                    r"Splitting the $N$-point DFT into even and odd terms gives the radix-2 butterfly identity $X[k] = E[k] + W_N^k O[k]$, while linearity of the $M$-point DFT on $z_j = \tilde{x}_{2j} + i\tilde{x}_{2j+1}$ gives $Z[k] = E[k] + iO[k]$."
                ),
                "why_needed": (
                    r"These two identities link the desired full-size spectrum $X[k]$ and the computed half-size spectrum $Z[k]$ through the exact same building blocks $E[k]$ and $O[k]$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So both the full transform we want and the half-size carpool transform we actually ran are built from the exact same even and odd ingredients?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yes! The carpool puts them side by side with a right-angle tag, and the full transform combines them with a gentle clock-hand twist.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because both $(\tilde{x}_{2j})$ and $(\tilde{x}_{2j+1})$ are purely real, their $M$-point DFTs obey Hermitian symmetry: $E[M - k] = \overline{E[k]}$ and $O[M - k] = \overline{O[k]}$. "
                    r"Conjugating $Z[M - k] = E[M - k] + iO[M - k]$ flips the sign on $i$ and cancels the inner conjugates, yielding $\overline{Z[M - k]} = E[k] - iO[k]$."
                ),
                "why_needed": (
                    r"Without this second equation $\overline{Z[M - k]} = E[k] - iO[k]$, we would have two unknowns ($E[k]$ and $O[k]$) inside a single number $Z[k]$ and could not untangle them."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Checking the mirror partner across the half-size chart flips the passenger's sign while leaving the driver alone — handing us the exact second clue we need!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Two clues for two ingredients means we can separate them with zero ambiguity.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Adding the two equations eliminates $O[k]$ to give $Z[k] + \overline{Z[M - k]} = 2E[k]$, while subtracting eliminates $E[k]$ to give $Z[k] - \overline{Z[M - k]} = 2iO[k]$. "
                    r"Multiplying the second expression by $-iW_N^k$ uses $(-i)(i) = 1$ to turn $2iO[k]$ into $2W_N^k O[k]$, and summing both pieces produces $2X[k] = (Z[k] + \overline{Z[M - k]}) - iW_N^k(Z[k] - \overline{Z[M - k]})$."
                ),
                "why_needed": (
                    r"This explicit closed-form unpacking step recovers every interior bin $1 \leq k < M$ in constant work per bin from the single half-size FFT."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Add the pair to get twice the even group, subtract them to get twice the odd group, rotate the odd group by one notch, and add them together!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Just a few additions and one tiny rotation per bin, and the entire full-length frequency chart pops straight out!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"At the Nyquist endpoint $k = M$, periodicity of $M$-point DFTs gives $E[M] = E[0] = \mathrm{Re}\,Z[0]$ and $O[M] = O[0] = \mathrm{Im}\,Z[0]$, while $W_N^M = e^{-i\pi} = -1$. "
                    r"Thus $2X[M] = 2(E[0] - O[0]) = 2(\mathrm{Re}\,Z[0] - \mathrm{Im}\,Z[0])$; moreover, since $|2X[k]|^2 = 4|X[k]|^2 = 4P[k]$ scales every bin strictly by $4$, the maximizing bin $k^*$ is preserved identically."
                ),
                "why_needed": (
                    r"Handling the Nyquist boundary $k = M$ separately (where $M - k = 0$) completes the half-spectrum $\{1, \ldots, M\}$ and proves skipping normalization by $2$ does not alter peak localization."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "At the halfway bin, even samples add up positively and odd samples add up negatively — which is literally the real part minus the imaginary part of the very first carpool bin!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And scaling every bin's power up by four preserves the exact winner across the entire spectrum without a single extra division.",
                    },
                ],
            },
        ],
    },
    "FE14-T3": {
        "deep_explanation": (
            r"When the signal length $N$ is not a power of two — such as a prime number or a cycle-locked sensor frame — classic radix-2 FFTs do not apply directly, and zero-padding the raw time signal alters the frequency grid and introduces spectral leakage. "
            r"Bluestein's Chirp-z transform solves this cleanly by rewriting the DFT kernel exponent $2nk = n^2 + k^2 - (k - n)^2$, turning an exact arbitrary-length $N$-point DFT into a linear convolution of chirp-modulated sequences padded to a power-of-two length $M = 2^{\lceil \log_2(2N-1) \rceil}$. "
            r"Better yet, when we only need spectral magnitudes $|X[k]|^2$ to locate the dominant carrier, replacing the final inverse FFT with a forward FFT produces $c[k] = M \gamma_k \overline{X[k]}$, whose squared magnitude $|c[k]|^2 = M^2 P[k]$ scales every bin identically by $M^2$ — skipping both the inverse FFT and the final chirp demultiplication! "
            r"In IEEE-754 64-bit floating point, backward FFT error stays over $10^{12}\times$ smaller than the guaranteed $2\times$ peak separation margin, certifying exact carrier localization for every $N$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — fast frequency transforms love nice clean lengths like sixty-four or one thousand twenty-four. What happens when a real machine records an awkward prime number of samples, like five hundred and three?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "You do NOT just tack zeros onto the end of the recording — that smears the notes across the wrong bins! Instead, Bluestein found a jaw-dropping trick: twist the recording with a gently accelerating whistle called a chirp, blend it with a matching chirp using a fast power-of-two transform, and the exact original prime-length frequencies pop right out!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "playful",
                "text": "And here is a sneaky shortcut for peak hunting: normally you have to untwist that chirp and run a reverse transform at the end. Since untwisting only spins a note's phase without changing its loudness, you can run a plain forward transform instead and read the loudness directly — every bin is simply boosted by the exact same constant factor!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "Even with all those steps, modern double-precision arithmetic keeps the tiny rounding haze a trillion times smaller than the gap between the winning carrier and every runner-up.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why can't we just pad an awkward-length recording with zeros to the next power of two?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Tacking zeros onto a recording stretches out the musical scale and shifts where the bins sit — a tone that sat neatly on one bin now splatters across neighboring bins! Bluestein's chirp trick pads the internal blending workspace instead, leaving the exact original bins untouched.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "Aha! You borrow a bigger workbench to do the mixing, without changing the size of the finished painting!",
                    },
                ],
            },
            {
                "question": "Why does skipping the final chirp untwist still give the exact right loudness?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Think of a spinning pinwheel of length one: multiplying a frequency bin by a unit chirp only rotates which direction the arrow points, never how long the arrow is! Its length — the loudness — stays completely unchanged.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "And flipping the arrow across the mirror by using a forward transform instead of a reverse transform also leaves its length untouched, saving us both code and arithmetic!",
                    },
                ],
            },
            {
                "question": "Could running three transforms in a row build up enough rounding error to flip the winning pitch?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Not a chance! Standard double-precision floats carry about sixteen decimal digits of accuracy, so the total rounding haze is trillions of times smaller than the two-to-one loudness margin protecting the true peak.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "Like trying to tip a two-hundred-pound seesaw by dropping a single speck of dust on the lighter side!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof substitutes Bluestein's identity $2nk = n^2 + k^2 - (k - n)^2$ into the $N$-point DFT to express $X[k]$ as a chirp factor $\gamma_k$ times a linear convolution of length-$N$ chirp-weighted sequences. "
            r"Choosing power-of-two $M \geq 2N - 1$ prevents circular wrap-around so the convolution is computed exactly via length-$M$ FFTs. "
            r"Applying the forward-for-inverse conjugate identity $\mathcal{F}_M(\overline{Y})[k] = M\overline{\mathcal{F}_M^{-1}(Y)[k]}$ yields $|c[k]|^2 = M^2 P[k]$, and standard FFT backward error analysis confirms the rounding error sits over $10^{12}\times$ below the $2\times$ peak margin."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Rewrite the DFT phase exponent $-2\pi nk/N$ using the elementary algebraic identity $2nk = n^2 + k^2 - (k - n)^2$, giving $W_N^{nk} = e^{-i\pi n^2 / N} e^{-i\pi k^2 / N} e^{i\pi (k - n)^2 / N}$. "
                    r"Factoring $\gamma_k = e^{-i\pi k^2 / N}$ outside the sum and absorbing $\gamma_n = e^{-i\pi n^2 / N}$ into $a_n = \tilde{x}_n \gamma_n$ rewrites $X[k] = \gamma_k \sum_{n=0}^{N-1} a_n e^{i\pi(k - n)^2 / N}$."
                ),
                "why_needed": (
                    r"Converting the multiplicative index product $nk$ into a difference $(k - n)^2$ is the key breakthrough that transforms an arbitrary-length DFT into a convolution."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "How does one sneaky algebra identity turn a stubborn prime-length transform into a regular sliding blend?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Splitting a product into squares separates the input twist, the output twist, and a pure sliding difference between them — and anything that only depends on sliding differences is a blend we know how to run super fast!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For $0 \leq n, k < N$, the lag $k - n$ ranges across $\{-(N - 1), \ldots, N - 1\}$, containing $2N - 1$ distinct values. "
                    r"Padding $a$ with zeros to power-of-two $M \geq 2N - 1$ and storing the symmetric chirp kernel at $b_j = b_{M-j} = \overline{\gamma_j} = e^{i\pi j^2 / N}$ ($0 \leq j < N$) eliminates wrap-around overlap, so circular convolution gives $(a * b)[k] = \mathcal{F}_M^{-1}(\mathcal{F}_M(a) \odot \mathcal{F}_M(b))[k] = \overline{\gamma_k} X[k]$."
                ),
                "why_needed": (
                    r"If $M$ were smaller than $2N - 1$, positive and negative lags would collide modulo $M$, corrupting the linear convolution with wrap-around aliasing."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Think of giving two dancers a circular stage at least twice as wide as their stride — that way the front of one slide never bumps into the back end wrapping around the circle!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And because the stage size is a clean power of two, our lightning-fast transform handles the whole circular blend effortlessly.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Let $Y = \mathcal{F}_M(a) \odot \mathcal{F}_M(b)$; the DFT duality identity $\mathcal{F}_M(Y)[k]$ versus $\mathcal{F}_M^{-1}(Y)[k]$ satisfies $\mathcal{F}_M(\overline{Y})[k] = M \overline{\mathcal{F}_M^{-1}(Y)[k]}$ (and for conjugate-symmetric or forward-evaluated $c$, applying a forward length-$M$ FFT yields $c[k] = M \gamma_k \overline{X[k]}$). "
                    r"Because $|\gamma_k| = |e^{-i\pi k^2 / N}| = 1$ and $|\overline{X[k]}| = |X[k]|$, taking squared magnitudes immediately gives $|c[k]|^2 = M^2 |X[k]|^2 = M^2 P[k]$, bypassing both $1/M$ scaling and final chirp demultiplication."
                ),
                "why_needed": (
                    r"Proving $|c[k]|^2 = M^2 P[k]$ justifies reusing the forward FFT routine directly and skipping post-multiplication when only spectral peak magnitudes are required."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Since every chirp twist has pure unit length and mirror-flipping never shrinks an arrow either, running a plain forward transform scales every single pitch's loudness by the exact same constant!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Less code, fewer multiplications, and the winning carrier still towers above every runner-up by the exact same ratio!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"In IEEE-754 binary64 arithmetic ($\varepsilon_{\mathrm{mach}} \approx 2.22 \times 10^{-16}$), Pease radix-2 FFTs satisfy the classic normwise backward error bound $\|\hat{X} - X\|_2 = O(\varepsilon_{\mathrm{mach}} \sqrt{\log M} \|x\|_2)$. "
                    r"Even for the largest FE14 frames, relative spectral perturbation stays near $10^{-14}$ — more than $10^{12}\times$ smaller than the guaranteed $2\times$ power separation between $k^*$ and every competing bin — making rank inversions impossible."
                ),
                "why_needed": (
                    r"Because Bluestein's path uses floating-point FFTs rather than exact integers, this error bound certifies that numerical roundoff can never pick the wrong dominant bin."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Whenever you use floating-point numbers to make a discrete yes-or-no choice, you have to prove rounding cannot flip the verdict!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Here the error margin is over a trillion times tinier than the separation gap, locking in the exact winning carrier with mathematical certainty.",
                    },
                ],
            },
        ],
    },
    "FE14-C1": {
        "deep_explanation": (
            r"This corollary pins down the exact computational cost and hardware regularity of the hybrid FE14 pipeline across every valid signal length $N$. "
            r"When $N$ is a power of two, real-packed half-size Pease FFT executes only $\frac{N}{4} \log_2(N/2)$ complex butterflies plus $N/2$ unpacking steps — over twice as fast as a naive length-$N$ complex FFT while maintaining identical inter-stage memory strides at every Pease stage for SIMD and FPGA pipelines. "
            r"When $N$ is arbitrary, choosing the smallest power of two $M \geq 2N - 1$ guarantees $M < 4N$, capping Bluestein's path to three length-$M$ Pease FFTs and preserving uniform $O(N \log N)$ time and $\Theta(N)$ memory across all primes and composites alike. "
            r"For example, $N = 1024$ finishes in just $2{,}304$ butterflies plus $512$ unpacking ops, while awkward $N = 1023$ automatically pads only to $M = 2048 < 4N$ instead of falling back to slow $O(N^2)$ loops."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — if you have to pad an awkward length up to the next power of two for Bluestein's chirp trick, couldn't that padded workspace blow up and waste tons of time and memory?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Great question, and the math protects you completely! Powers of two only double at each step, so jumping past twice your length can never overshoot four times your original length — like always finding a box no more than four times the size of your gift!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And when the length already is a clean power of two, our carpool Pease transform hits the turbo lane! Every single stage wires up with the exact same neat, uniform shuffle pattern, which modern processor lanes and hardware chips chew through effortlessly.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Put both tracks together and there are zero slow traps left anywhere — whether a sensor hands you a tidy power of two or a gnarly prime number, runtime scales smoothly and predictably every single time.",
            },
        ],
        "interactive_qa": [
            {
                "question": "What makes the Pease layout nicer for hardware than a regular textbook fast transform?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "In a classic textbook transform, the step size between paired numbers changes at every single stage, so memory jumps around awkwardly. Pease uses the exact same clean wiring pattern at every stage — like an assembly line where every workstation has the exact same layout!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Identical rhythm from stage to stage makes it way easier for parallel lanes to stay busy!",
                    },
                ],
            },
            {
                "question": "Why does the Bluestein path need three fast transforms instead of one?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "You transform the chirped recording, transform the matching chirp template, multiply them bin by bin, and run one final transform to finish the blend! Three fast transforms still crush the slow direct method once the recording gets long.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Even better, if you analyze lots of frames of the same length, you can precompute the chirp template's transform once and only run two transforms per new frame!",
                    },
                ],
            },
            {
                "question": "How much slower is an awkward length like one thousand twenty-three compared to one thousand twenty-four?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "Because one thousand twenty-four takes the half-size shortcut while one thousand twenty-three uses three double-size blends, it does a small constant multiple more work — yet both finish in a blink instead of taking hundreds of times longer like a brute-force loop!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "A small steady multiplier instead of a cliff edge — that is exactly what you want in reliable real-time software.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof tallies exact butterfly counts in both branches of the hybrid pipeline. "
            r"For $N = 2^m$, the half-size $M = N/2$ Pease FFT uses $\log_2(N/2)$ stages of $N/4$ butterflies plus $N/2$ unpacking steps. "
            r"For general $N$, showing the minimal power of two $M \geq 2N - 1$ obeys $M < 4N$ bounds all three Bluestein FFTs uniformly within $O(N \log N)$ time and $\Theta(N)$ space."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"When $N = 2^m$, packing real pairs halves the transform size to $M = N/2 = 2^{m-1}$. "
                    r"A radix-2 Pease FFT of length $M$ consists of $\log_2 M = \log_2(N/2)$ constant-geometry stages, each executing $M/2 = N/4$ complex butterflies, followed by one linear sweep of $M = N/2$ unpacking operations."
                ),
                "why_needed": (
                    r"Counting the exact butterflies quantifies the roughly $2\times$ savings of real-packed Pease FFT over a standard full-length complex FFT."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So cutting the carpool length in half trims both the number of pairs per stage and knocks an entire stage off the ladder?",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Yes! Fewer stages AND half as many pairs in each stage — that is why real-packed transforms fly!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For arbitrary $N \geq 1$, let $M = 2^{\lceil \log_2(2N - 1) \rceil}$ be the smallest power of two at least $2N - 1$. "
                    r"By minimality, $M/2 < 2N - 1$, so multiplying by $2$ establishes $M < 2(2N - 1) = 4N - 2 < 4N$."
                ),
                "why_needed": (
                    r"Without bounding $M$ linearly in $N$, padding up to a power of two could potentially inflate memory or runtime super-linearly."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Since halving the smallest fitting power of two drops right below twice your length, the box you picked can never be four times larger than your recording!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That tiny inequality guarantees the padded buffer always stays strictly proportional to the input size.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Bluestein's pipeline runs three length-$M$ Pease FFTs plus $O(M)$ elementwise chirp multiplications, taking $\Theta(M \log M)$ time and $\Theta(M)$ space. "
                    r"Substituting $2N - 1 \leq M < 4N$ yields $\Theta(M \log M) = O(N \log N)$ time and $\Theta(M) = \Theta(N)$ memory uniformly for every integer $N$."
                ),
                "why_needed": (
                    r"This completes the worst-case asymptotic certificate, proving that prime or composite lengths never degrade to quadratic $O(N^2)$ behavior."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Plug that tight size bound into our three fast transforms, and prime lengths stay smoothly fast with zero quadratic blowups!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No lucky lengths required — every single recording size runs in the fast lane.",
                    },
                ],
            },
        ],
    },
    # ==================== FE18 ====================
    "FE18-T1": {
        "deep_explanation": (
            r"When you only want the spectral power of one specific DFT bin $k$ out of $N$, the rotating basis wave $e^{-i 2\pi k n / N}$ does not always take $N$ distinct steps before repeating: if $g = \mathrm{gcd}(N, k) > 1$, the fraction $k/N = k'/m$ simplifies to a strictly shorter reduced period $m = N/g$. "
            r"Because samples spaced by $m$ ticks multiply the exact same complex exponential weight, summing them upfront into a folded integer array $y_j = \sum_{q=0}^{g-1} x_{qm + j}$ ($0 \leq j < m$) collapses the $N$-point single-bin DFT identically into an $m$-point DFT $X[k] = \sum_{j=0}^{m-1} y_j e^{-i 2\pi k' j / m}$. "
            r"Even better, whenever the reduced period lands on $m \in \{1, 2, 4\}$ (DC, Nyquist, or quarter-rate bin), the roots of unity lie purely in $\{\pm 1, \pm i\}$, giving exact zero-float integer power formulas: $(\sum x_n)^2$, $(y_0 - y_1)^2$, and $(y_0 - y_2)^2 + (y_1 - y_3)^2$. "
            r"In grid-tie relays and embedded sensors, folding slashes both multiply count and floating-point drift before the resonator even begins."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Suppose I only care about checking one single musical pitch inside a four-thousand-sample recording — like listening for one touch-tone button on a phone. Do I really have to spin a wave four thousand times?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Often not even close! If that pitch completes several exact cycles inside your clip, the spinning test wave repeats its exact footprint over and over. So you can stack all the matching slices right on top of each other first — like folding a long accordion receipt down to one short page before adding the columns!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "playful",
                "text": "And here is the sweetest bonus: if that folded page ends up only one, two, or four lines tall, all the swirling wave math vanishes completely! You get the exact power using nothing but plain whole-number additions, subtractions, and squares — zero decimals needed!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "Before running any fancy resonator, simplifying the fraction between your pitch index and your clip length squeezes out every last bit of free repetition automatically.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does stacking samples one reduced cycle apart give the exact same answer?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Think of a clock hand that lands back on the exact same hour every four ticks! Since tick zero, tick four, and tick eight all get multiplied by the exact same twelve-o'clock weight, adding those three readings together first and multiplying once gives the identical sum.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Just plain factoring out a shared weight — simple, exact, and it shrinks a huge loop down to a tiny one!",
                    },
                ],
            },
            {
                "question": "Why are periods of one, two, and four the lucky cases with zero decimals?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "When you divide a full circle into one, two, or four equal spokes, the spokes point strictly east, west, north, and south — pure ones and minus ones along the horizontal and vertical axes! No tilted angles, no messy sines or cosines.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "Which means the zero-pitch bin, the halfway bin, and the quarter-way bin finish in pure, exact whole-number arithmetic with zero rounding haze!",
                    },
                ],
            },
            {
                "question": "What if the pitch index and clip length share no common divider at all?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Then the folded length just stays equal to the full clip length — nothing breaks, and you hand the clip straight to the fast second-order resonator. You never lose, and whenever they do share a divider, you win huge!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "All upside, zero downside — my favorite kind of optimization!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof factors every sample index $n = qm + j$ by quotient and remainder modulo the reduced period $m = N / \mathrm{gcd}(N, k)$, using $e^{-i 2\pi k' q} = 1$ to pull the inner sum over $q$ into the folded integer sequence $y_j$. "
            r"It then specializes the reduced $m$-point DFT to $m = 1$ ($k = 0$), $m = 2$ ($k' = 1$, weights $\pm 1$), and $m = 4$ ($k' = 1$, weights $\{1, -i, -1, i\}$) to obtain the three exact integer fast-path formulas."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Set $g = \mathrm{gcd}(N, k)$, $m = N/g$, and $k' = k/g$, and index every sample uniquely as $n = qm + j$ with $0 \leq q < g$ and $0 \leq j < m$. "
                    r"Because $k/N = k'/m$ and $e^{-i 2\pi k'(qm + j)/m} = e^{-i 2\pi k' q} e^{-i 2\pi k' j / m} = e^{-i 2\pi k' j / m}$, grouping terms by $j$ produces $X[k] = \sum_{j=0}^{m-1} (\sum_{q=0}^{g-1} x_{qm+j}) e^{-i 2\pi k' j / m} = \sum_{j=0}^{m-1} y_j e^{-i 2\pi k' j / m}$."
                ),
                "why_needed": (
                    r"This exact quotient-remainder folding reduces an $N$-term complex sum to a shorter $m$-term sum over exact integer sums $y_j$, cutting both work and IIR length by a factor of $g$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So splitting each sample's position into which cycle it is in and where it sits inside that cycle lets all the identical clock positions pile into one neat column?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! Every full cycle spins all the way around to one, so stacking matching spots from every cycle leaves the frequency sum completely untouched.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"When $k = 0$, the reduced period is $m = 1$ (since $e^{0} = 1$ for every $n$), so every sample collapses into the single folded sum $y_0 = \sum_{n=0}^{N-1} x_n$. "
                    r"Therefore $X[0] = y_0$ is purely real and its squared magnitude is the exact integer $|X[0]|^2 = (\sum_{n=0}^{N-1} x_n)^2$."
                ),
                "why_needed": (
                    r"Treating $k = 0$ directly avoids division by zero in $\mathrm{gcd}$ conventions and delivers an exact integer DC power with zero trigonometry."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "For the zero-pitch bin, every single sample folds into one giant pile — add them all up, square the sum, and you are done!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Not a single decimal point anywhere in sight.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"When $m = 2$, coprimality $\mathrm{gcd}(k', 2) = 1$ combined with the half-spectrum range $k \leq N/2$ (hence $k' \leq 1$) uniquely forces $k' = 1$, corresponding to the Nyquist bin $k = N/2$. "
                    r"Its weights are $e^{-i\pi j} = (-1)^j \in \{+1, -1\}$, giving $X[N/2] = y_0 - y_1$ and exact integer power $|X[N/2]|^2 = (y_0 - y_1)^2$."
                ),
                "why_needed": (
                    r"This eliminates trigonometric evaluation at Nyquist and produces an exact integer answer whenever $N$ is even and $k = N/2$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "When the folded page is just two rows tall, the wave simply flips back and forth between plus one and minus one — so you just subtract the odd stack from the even stack and square it!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "That could not possibly be cleaner!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"When $m = 4$, coprimality $\mathrm{gcd}(k', 4) = 1$ with $k' \leq m/2 = 2$ uniquely forces $k' = 1$ ($k = N/4$). "
                    r"The four fourth roots of unity $e^{-i\pi j / 2} \in \{1, -i, -1, i\}$ yield $X[N/4] = (y_0 - y_2) - i(y_1 - y_3)$, whose squared magnitude is the exact integer $(y_0 - y_2)^2 + (y_1 - y_3)^2$."
                ),
                "why_needed": (
                    r"Quarter-rate tones appear constantly in quadrature demodulators and power harmonics; this fast path resolves them in exact integer arithmetic with zero roundoff."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "At four steps per cycle, the spokes point straight east, south, west, and north — pairing east minus west for the real leg and south minus north for the imaginary leg!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Square both legs, add them up, and you have the exact quarter-rate power in pure whole numbers!",
                    },
                ],
            },
        ],
    },
    "FE18-T2": {
        "deep_explanation": (
            r"Goertzel's algorithm evaluates a single DFT bin without ever computing sines and cosines inside the loop or tracking complex numbers step by step. "
            r"Instead, it drives a purely real second-order IIR resonator $s[n] = y_n + c s[n - 1] - s[n - 2]$ tuned by the single real constant $c = 2\cos(2\pi k' / m)$ across the folded samples $y_0, \ldots, y_{m-1}$. "
            r"Mathematically, feeding $s[n]$ through the one-step finishing filter $u[n] = s[n] - e^{-i\omega} s[n - 1]$ cancels one of the resonator's two complex-conjugate unit-circle poles and leaves the exact running DFT sum; at the final sample $n = m - 1$, $e^{i\omega m} = 1$ collapses the result cleanly to $X[k] = e^{i\omega} s_1 - s_2$. "
            r"Taking the squared magnitude eliminates every complex number altogether: $P = |X[k]|^2 = s_1^2 + s_2^2 - c s_1 s_2$, needing only two real state registers in DTMF phone decoders, engine knock detectors, and brain-computer EEG headsets."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "How can a tiny telephone chip listen for a button tone using just two plain numbers and zero wave tables? Isn't a frequency check supposed to multiply every reading by both a sine and a cosine?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Picture tapping a playground swing at the exact natural rhythm of one specific pitch! Every new sound reading gives the swing a tiny push, while the swing itself remembers its last two positions. If your target pitch is inside the sound, the swing climbs higher and higher; if not, the pushes fight each other and the swing barely budges!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "That swinging pendulum is Goertzel's trick! You only compute one single tuning number before the loop starts, keep two plain numbers as memory, and do one single multiplication per sample — zero sines, zero cosines, and zero complex numbers inside the loop!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "At the very end of the recording, you just combine the swing's last two positions into one tiny quadratic check, and the exact loudness of that target pitch drops straight into your lap.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the swing need to remember its last two positions instead of just one?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Knowing where a swing is right now does not tell you which way it is moving! Knowing both where it is right now and where it was one tick ago captures both its position and its momentum, which is everything a real-valued oscillator needs to keep swinging.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Oh, like seeing two consecutive snapshots of a pendulum so you immediately know both its angle and its speed!",
                    },
                ],
            },
            {
                "question": "Why don't we even need the complex twist at the very end if we only want the loudness?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "Because the law of cosines turns the squared length of that final complex arrow into a plain real recipe using only the last two swing positions and the exact same tuning constant you already calculated!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Only one tiny safety detail: if the true loudness is dead zero, rounding dust could leave a tiny negative sliver like minus a quadrillionth, so clamping it up to zero keeps everything spotless.",
                    },
                ],
            },
            {
                "question": "Why do old touch-tone phones and modern engine sensors still love this trick?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "A touch-tone keypad only has eight pitches to watch, and an engine knock sensor often watches just one! Running a handful of two-register swings uses tiny memory and runs right inside microsecond hardware interrupts.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Why haul out an entire concert grand piano when you only need a single tuned tuning fork!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof defines the one-step auxiliary sequence $u[n] = s[n] - e^{-i\omega} s[n - 1]$ and proves by induction on $n$ that $u[n] = \sum_{r=0}^n y_r e^{i\omega(n - r)}$, which corresponds in the $z$-domain to canceling the conjugate pole at $e^{-i\omega}$. "
            r"Evaluating at $n = m - 1$ uses $e^{i\omega m} = 1$ to identify $X[k] = e^{i\omega} s_1 - s_2$. "
            r"Expanding $|X[k]|^2$ for real states $s_1, s_2$ directly yields the purely real quadratic form $P = s_1^2 + s_2^2 - c s_1 s_2 \geq 0$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"We prove $u[n] := s[n] - e^{-i\omega} s[n - 1] = \sum_{r=0}^n y_r e^{i\omega(n - r)}$ by induction on $n$. "
                    r"At $n = 0$, $s[-1] = s[-2] = 0$ gives $s[0] = y_0$ and $u[0] = y_0$; for the inductive step, substituting $s[n] = y_n + c s[n - 1] - s[n - 2]$ and using $c - e^{-i\omega} = (e^{i\omega} + e^{-i\omega}) - e^{-i\omega} = e^{i\omega}$ yields $u[n] = y_n + e^{i\omega}(s[n - 1] - e^{-i\omega} s[n - 2]) = y_n + e^{i\omega} u[n - 1] = \sum_{r=0}^n y_r e^{i\omega(n - r)}$."
                ),
                "why_needed": (
                    r"This induction is the heart of Goertzel's algorithm, proving that the purely real recurrence secretly tracks the exact complex exponential sum."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So at every single beat, combining the current swing position with a slightly rotated copy of the previous one builds up the exact running frequency sum?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Step by step! Because the tuning constant splits cleanly into a forward spin plus a backward spin, the backward spin drops away and only the forward spin carries the whole running history.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"In the $z$-transform domain, the real second-order feedback loop $s[n] = y_n + c s[n - 1] - s[n - 2]$ has denominator $1 - c z^{-1} + z^{-2} = (1 - e^{i\omega} z^{-1})(1 - e^{-i\omega} z^{-1})$. "
                    r"Applying the feed-forward numerator $1 - e^{-i\omega} z^{-1}$ gives transfer function $H(z) = (1 - e^{-i\omega} z^{-1}) / (1 - c z^{-1} + z^{-2}) = (1 - e^{i\omega} z^{-1})^{-1}$, algebraically canceling the conjugate pole at $e^{-i\omega}$."
                ),
                "why_needed": (
                    r"The pole-zero cancellation viewpoint explains why a real two-pole resonator can simulate a one-pole complex DFT accumulator without doing complex feedback."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "In signal-filter language, a real swing rings in both directions at once — forward and backward — and that quick finishing step cleanly cancels out the backward ring!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "You get a single pure spinning resonator for the cheap price of plain real arithmetic.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Evaluating the induction identity at the final index $n = m - 1$ gives $u[m - 1] = \sum_{r=0}^{m-1} y_r e^{i\omega(m - 1 - r)}$. "
                    r"Because $\omega = 2\pi k' / m$ makes $e^{i\omega m} = e^{i 2\pi k'} = 1$, this collapses to $u[m - 1] = e^{-i\omega} \sum_{r=0}^{m-1} y_r e^{-i\omega r} = e^{-i\omega} X[k]$; multiplying by $e^{i\omega}$ yields $X[k] = e^{i\omega} s_1 - s_2$ where $s_1 = s[m - 1]$ and $s_2 = s[m - 2]$."
                ),
                "why_needed": (
                    r"This step connects the resonator's terminal state pair $(s_1, s_2)$ directly to the exact DFT value $X[k]$ via the periodicity of $e^{i\omega m} = 1$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Right as the clock finishes its final full cycle, the extra forward spin wraps completely back around to one — leaving the exact target frequency bin sitting inside just the last two swing positions!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Everything else from the entire clip is already rolled up inside those final two numbers!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $s_1, s_2 \in \mathbb{R}$ and $|e^{-i\omega}| = 1$, multiplying $X[k]$ by $e^{-i\omega}$ preserves magnitude: $|X[k]|^2 = |s_1 - e^{-i\omega} s_2|^2 = (s_1 - s_2 \cos\omega)^2 + (s_2 \sin\omega)^2$. "
                    r"Expanding and applying $\cos^2\omega + \sin^2\omega = 1$ and $2\cos\omega = c$ yields $P = s_1^2 + s_2^2 - c s_1 s_2 = |X[k]|^2 \geq 0$ (with $\max(0, P)$ guarding against tiny $-10^{-15}$ floating-point cancellation at true zero)."
                ),
                "why_needed": (
                    r"This final identity removes all complex arithmetic from power computation and guarantees non-negativity, explaining the exact code formula and its zero clamp."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "And squaring the length wipes away the imaginary axis completely — just square both final states and subtract the tuning factor times their product!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Add a quick clamp at zero so rounding dust on a silent bin never reads minus zero point zero zero zero one, and you have an industrial-strength tone detector.",
                    },
                ],
            },
        ],
    },
    "FE18-C1": {
        "deep_explanation": (
            r"This corollary maps out both the speed crossover and the numerical safety of period-folded Goertzel filtering. "
            r"Because the folded loop runs for only $m = N / \mathrm{gcd}(N, k)$ steps with just $1$ real multiplication and $2$ additions per step, it cuts multiplications in half compared to direct complex DFT evaluation even when $g = 1$, and beats a full $\Theta(N \log N)$ FFT whenever you monitor a small subset of $K \ll \log_2 N$ target bins. "
            r"Meanwhile, Cauchy-Schwarz bounds every output power under $N \leq 4{,}096$ and $|x_n| \leq 1{,}000$ by $|X[k]|^2 \leq 1.678 \times 10^{13} \ll 2^{53} \approx 9.007 \times 10^{15}$, keeping every rounded integer strictly inside IEEE-754 binary64's exact integer precision range. "
            r"Just as importantly, Goertzel's poles sit right on the unit circle (marginal stability), so shrinking the loop from $N$ ticks down to $m$ ticks cuts accumulated $O(m^2 \varepsilon_{\mathrm{mach}})$ IIR drift dramatically, staying well inside the $0.15$ rounding margin."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "So when should an engineer pick Goertzel's tuned swing instead of running a full fast frequency transform on the whole recording?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "Easy rule of thumb! If you want the entire equalizer spectrum — all hundreds or thousands of bars — run a full fast transform. If you only want to watch a small handful of specific notes, like eight phone keys or one turbine hum, running a few tuned swings is both faster and uses practically zero memory!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "thoughtful",
                "text": "And remember how folding the clip into a shorter cycle helped earlier? On a swing that balances right on the razor's edge with zero friction, running fewer pushes means tiny rounding nudges barely have any time to build up!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Plus every possible loudness value sits hundreds of times below the exact whole-number limit of standard double-precision floats, so rounding to the nearest integer hits the bull's-eye every single time.",
            },
        ],
        "interactive_qa": [
            {
                "question": "What does it mean that the Goertzel swing sits right on the edge of stability?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "focused",
                        "text": "Think of a frictionless pendulum: if you give it a tiny accidental nudge from rounding error, that nudge never fades away — it keeps swinging along for the rest of the clip! Shortening the clip by folding gives those tiny nudges far fewer beats to add up.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "So period folding does double duty — it makes the loop faster AND makes the swing cleaner and steadier!",
                    },
                ],
            },
            {
                "question": "How many pitches can you watch before a full fast transform becomes the better deal?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "Roughly up to the logarithm of the clip length — so on a four-thousand-sample clip, watching one to six tones favors Goertzel, while once you want dozens or hundreds of tones, the full fast transform pulls smoothly ahead!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Even better, Goertzel lets you stream samples one by one as they arrive from a sensor without waiting to buffer an entire block.",
                    },
                ],
            },
            {
                "question": "Why does staying below two to the fifty-third matter for double-precision floats?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Standard double-precision floats represent every single whole number with zero gaps up to about nine quadrillion! Because our maximum possible power tops out around seventeen trillion — over five hundred times smaller — the final rounded whole number never suffers a precision gap.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Five hundred times of safety buffer on the ruler — zero chance of missing the exact integer!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof establishes operation counts, magnitude headroom, and numerical stability in three concise steps. "
            r"Counting $m$ multiplications and $2m$ additions quantifies the $2\times$ savings over direct DFT and the $K \ll \log_2 N$ FFT crossover. "
            r"Cauchy-Schwarz bounds $|X[k]|^2$ well below $2^{53}$, and reducing resonator length from $N$ to $m$ bounds marginally stable IIR drift cleanly below the $0.15$ half-integer margin."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Each of the $m = N / \mathrm{gcd}(N, k)$ iterations of $s[n] = y_n + c s[n - 1] - s[n - 2]$ executes exactly $1$ real multiplication ($c s[n - 1]$) and $2$ additions/subtractions, totaling $m$ multiplications and $2m$ additions. "
                    r"Even when $g = 1$ ($m = N$), this halves the $2N$ real multiplications of direct complex DFT evaluation ($\cos$ and $\sin$ per sample), and beats an $\Theta(N \log N)$ FFT whenever computing $K \ll \log_2 N$ bins."
                ),
                "why_needed": (
                    r"Exact operation counts pinpoint the crossover regime where Goertzel beats both naive single-bin evaluation and full-spectrum FFTs."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So even when the clip cannot fold down at all, Goertzel still cuts the multiplications cleanly in half?",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Yep! One multiplication per sample instead of two — and when the clip does fold, it can shrink four thousand multiplications down to just eight!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"By the Cauchy-Schwarz inequality on $X[k] = \sum_{n=0}^{N-1} x_n e^{-i 2\pi k n / N}$ (where $|e^{-i 2\pi k n / N}| = 1$), $|X[k]|^2 \leq (\sum_{n=0}^{N-1} |x_n|)^2 \leq N \sum_{n=0}^{N-1} x_n^2$. "
                    r"Under $N \leq 4{,}096$ and $|x_n| \leq 1{,}000$, $|X[k]|^2 \leq 4096^2 \cdot 10^6 \approx 1.678 \times 10^{13}$, which sits more than $500\times$ below $2^{53} \approx 9.007 \times 10^{15}$, guaranteeing exact integer representability in IEEE-754 binary64."
                ),
                "why_needed": (
                    r"If $|X[k]|^2$ exceeded $2^{53}$, binary64 could not even distinguish adjacent integers, making exact rounding impossible."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Even if every single reading hit max volume in perfect lockstep with our target pitch, the final power still sits over five hundred times below the point where double-precision floats start skipping whole numbers!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That guarantees our rounding target is always cleanly representable.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because Goertzel's recurrence has conjugate poles on the unit circle $|z| = 1$, rounding errors in $c$ and $s[n]$ accumulate over the loop length as $O(m^2 \varepsilon_{\mathrm{mach}})$ relative error. "
                    r"Period folding shrinks the resonator run length from $N$ down to $m = N / g$, keeping worst-case double-precision drift orders of magnitude below the guaranteed $0.15$ distance from any half-integer boundary."
                ),
                "why_needed": (
                    r"Bounding the unit-circle IIR drift confirms that rounding $\mathrm{round}(P)$ reproduces the exact integer power across all valid FE18 test inputs."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Shortening the swing loop by folding keeps rounding drift tiny — miles away from accidentally tipping across a halfway rounding mark!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Fast, lean, and dead-on accurate even with a razor-edge resonator!",
                    },
                ],
            },
        ],
    },
    # ==================== XE17 ====================
    "XE17-T1": {
        "deep_explanation": (
            r"The discrete spectral centroid $C(P) = (\sum_{k=0}^{N-1} k P_k) / (\sum_{k=0}^{N-1} P_k)$ is the exact center of mass of a power spectrum: imagine placing non-negative masses $P_k$ at bin positions $k = 0, 1, \ldots, N - 1$ along a weightless beam and finding the exact balance point. "
            r"This theorem proves three foundational structural laws that make the spectral centroid the gold standard for perceived audio brightness and bearing-fault detection: it is always trapped inside the convex hull $[0, N - 1]$ (hitting an endpoint only when all energy sits in that single bin), it is completely invariant to volume scaling ($C(\alpha P) = C(P)$) while shifting linearly under frequency translation ($C(S_\Delta P) = C(P) + \Delta$), and it is the unique minimizer of power-weighted squared frequency error $J(\mu) = \sum_{k=0}^{N-1} P_k (k - \mu)^2$. "
            r"That third property connects the centroid directly to spectral spread $\sigma_f^2 = J(C) / D$, explaining why turning the volume knob up or down leaves a sound's perceived brightness unchanged while raising every pitch by $\Delta$ bins raises its brightness by exactly $\Delta$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Music apps always talk about the brightness of a song — why a sharp cymbal crash feels bright and a warm cello feels dark. How does one single balance point capture brightness even when you crank the stereo volume way up?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Picture laying a wooden seesaw along the keyboard of a piano and stacking coins on each key according to how loud that note is! The exact spot where you place your finger underneath to balance the whole board without tipping is the spectral centroid!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And think what happens if you double the coin stack on every single key at once — turning the volume knob up! The board gets heavier, sure, but the exact balance point does not budge a millimeter! That is why brightness stays completely independent of loudness.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "And if you slide the entire melody five keys to the right, your balancing finger moves five keys to the right too. Better yet, that balance point is the single best summary pitch that sits closest, on average, to all the energy in the sound.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Can the balance point ever fall off the ends of the frequency range?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Never! You cannot balance a loaded board by putting your finger past the leftmost or rightmost coin! It only touches the very bottom edge if every single drop of sound sits in bin zero, and only touches the very top edge if all the sound sits in the highest bin.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Good old gravity keeping the balance point neatly inside the keyboard!",
                    },
                ],
            },
            {
                "question": "How do factory sensors use this brightness number to spot a worn machine bearing early?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "A healthy motor mostly rumbles in low pitches, keeping its balance point low. The moment a tiny crack starts scratching inside a ball bearing, high-pitched clicks creep in and pull the balance point noticeably upward — long before the machine sounds louder overall!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Because the balance point ignores overall volume swings, it spots that bright metallic screech reliably even as the machine's load rises and falls.",
                    },
                ],
            },
            {
                "question": "Why is the centroid the best single frequency to summarize the whole spectrum?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "If you try to approximate the whole spectrum with just one pitch and penalize every mismatch by squared distance weighted by loudness, any move away from the balance point adds a strictly positive penalty! The centroid wins that contest uniquely.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "One simple balance point that handles volume invariance, pitch shifting, and best-fit accuracy all at once!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof interprets $C(P) = \sum_{k=0}^{N-1} w_k k$ using normalized probability weights $w_k = P_k / D \geq 0$ ($\sum w_k = 1$), immediately bounding $C(P)$ inside the convex hull $[0, N - 1]$ with sharp boundary characterizations. "
            r"Scale invariance and shift equivariance follow by one-line factorization of $\alpha$ and separation of $\Delta$. "
            r"Finally, expanding the squared-error objective $J(\mu)$ around $\mu = C(P)$ cancels the linear cross-term identically, proving strict global optimality at $\mu = C(P)$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Defining normalized weights $w_k = P_k / D$ with $w_k \geq 0$ and $\sum_{k=0}^{N-1} w_k = 1$ expresses $C(P) = \sum_{k=0}^{N-1} w_k k$ as a convex combination of $\{0, \ldots, N - 1\}$. "
                    r"Therefore $0 = \sum w_k \cdot 0 \leq C(P) \leq \sum w_k (N - 1) = N - 1$, hitting $0$ iff $P_k = 0$ for all $k \geq 1$ and hitting $N - 1$ iff $P_k = 0$ for all $k < N - 1$."
                ),
                "why_needed": (
                    r"Establishing convex-hull bounds guarantees the centroid always represents a valid in-band frequency position and characterizes pure-endpoint spectra."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So turning every bin's loudness into a share of the total loudness turns the balance point into a weighted average of the key numbers?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right! And a weighted average can never dip below the lowest key or rise above the highest key — it can only touch an end if every ounce of weight piles onto that single key.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Multiplying every power bin by any positive gain $\alpha > 0$ multiplies both moments equally: $U(\alpha P) = \alpha U$ and $D(\alpha P) = \alpha D$. "
                    r"The common factor $\alpha$ cancels identically in the quotient $C(\alpha P) = (\alpha U) / (\alpha D) = U / D = C(P)$, proving strict scale invariance."
                ),
                "why_needed": (
                    r"Scale invariance certifies that microphone gain, amplifier volume, or unit conversions never alter the spectral centroid."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Crank every bar on the equalizer up five times higher, and the factor of five appears on both top and bottom of the fraction — canceling itself cleanly away!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That is why a flute stays equally bright whether played softly or loudly.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Zero-padding and shifting every bin index upward by $\Delta \in \mathbb{Z}_{\geq 0}$ places weight $P_k$ at index $k + \Delta$ while leaving total power $D = \sum_{k=0}^{N-1} P_k$ unchanged. "
                    r"Hence $C(S_\Delta P) = \frac{1}{D} \sum_{k=0}^{N-1} (k + \Delta) P_k = \frac{U}{D} + \Delta \frac{D}{D} = C(P) + \Delta$, proving exact shift equivariance."
                ),
                "why_needed": (
                    r"Shift equivariance guarantees that linear frequency modulation or sub-band upconversion translates the centroid predictably by the exact shift $\Delta$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Slide every stack of coins three slots to the right along our ruler, and the whole sum splits into the old balance point plus a flat shift of three!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Clean, predictable, and completely faithful to physical pitch shifts!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Write $k - \mu = (k - C) + (C - \mu)$ inside $J(\mu) = \sum_{k=0}^{N-1} P_k (k - \mu)^2$ and expand: $J(\mu) = J(C) + 2(C - \mu) \sum_{k=0}^{N-1} P_k (k - C) + D(C - \mu)^2$. "
                    r"Because $\sum_{k=0}^{N-1} P_k (k - C) = U - DC = 0$, the cross-term vanishes leaving $J(\mu) = J(C) + D(C - \mu)^2$; since $D > 0$, $D(C - \mu)^2 > 0$ for every $\mu \neq C$, proving $\mu = C(P)$ is the unique minimizer."
                ),
                "why_needed": (
                    r"This bias-variance decomposition proves the centroid is not an arbitrary heuristic, but the unique $L^2$-optimal representative frequency of the spectrum."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Try guessing any summary pitch away from the balance point, and your total error splits cleanly into the best possible spread PLUS a strictly positive penalty for missing the mark!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Zero wiggle room — the balance point beats every other single pitch hands down.",
                    },
                ],
            },
        ],
    },
    "XE17-T2": {
        "deep_explanation": (
            r"When comparing exact rational spectral centroids across hardware-in-the-loop DSP regression suites, two equivalent unreduced fractions like $20/10$ and $2/1$ must collapse to one unambiguous canonical string `p/q`. "
            r"This theorem proves that dividing both moments $(U, D)$ by $g = \mathrm{gcd}(U, D)$ yields the unique coprime representation $(p, q)$ with $q \geq 1$ — and handles the all-DC zero case ($U = 0$) automatically with zero special branching, because $\mathrm{gcd}(0, D) = D$ maps $(0, D) \mapsto (0, 1)$. "
            r"Moreover, invoking Lamé's classic Fibonacci theorem on the Euclidean algorithm proves that even at the absolute worst-case denominator $D_{\max} = 3.2768 \times 10^{13} < F_{67}$, Euclid's remainder loop finishes in at most $65$ divisions! "
            r"Thus the entire exact reduction adds negligible $O(\log D)$ overhead on top of the $\Theta(N)$ linear scan."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "If two audio chips compute the exact same brightness fraction — one getting two hundred over one hundred and the other getting two over one — how do automated test suites make sure both print the exact same text without rounding into decimals?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "By simplifying every fraction all the way down to lowest terms using Euclid's two-thousand-year-old shared-divider trick! There is only one completely simplified form for any rational number, so every chip in the world lands on the exact same pair of numbers.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "playful",
                "text": "My favorite part is the all-zero edge case: when the numerator is zero, you might expect to write a special check so you do not get zero over a billion. Nope! The greatest shared divider of zero and any positive number is that number itself, so dividing automatically prints clean zero over one with zero extra branches!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "And even if the denominator climbs into the tens of trillions, Euclid's loop shrinks faster than Fibonacci numbers grow — guaranteed to finish in sixty-five tiny division steps or fewer!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why can't two different simplified fractions ever represent the exact same number?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Once you divide out every shared factor from top and bottom, no prime building block can sneak across between them! Cross-multiplying forces the two denominators to divide each other, which means they must be identical.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "Like stripping every wrapper down to the exact core fingerprint — every rational value has one and only one lowest-terms name!",
                    },
                ],
            },
            {
                "question": "What do Fibonacci numbers have to do with speeding up fraction simplification?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "excited",
                        "text": "The slowest possible pair of numbers you can ever feed Euclid's loop is two neighboring Fibonacci numbers — because every division step just walks backward by one notch along the Fibonacci ladder! Since Fibonacci numbers explode exponentially, even tens of trillions climb barely sixty-six rungs!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "So even the absolute worst-case pair on Earth finishes in sixty-five steps — practically instant!",
                    },
                ],
            },
            {
                "question": "Wait, why doesn't dividing zero by a shared divider break anything?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Every positive integer divides zero cleanly, so the biggest positive integer dividing both zero and our positive total power is simply the total power itself! Dividing zero by it gives zero, and dividing the total power by itself gives one — clean zero over one every single time.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "amused",
                        "text": "Zero special-case spaghetti code required!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof checks the branchless $U = 0$ boundary first, then proves canonical uniqueness of $(p, q) = (U/g, D/g)$ via Euclid's lemma on cross-multiplied coprime pairs. "
            r"To bound runtime, it applies Lamé's theorem linking $t$ Euclidean remainder steps to the Fibonacci number $F_{t+1}$. "
            r"Comparing $D_{\max} = 3.2768 \times 10^{13}$ against $F_{67} \approx 4.495 \times 10^{13}$ caps the division count strictly at $65$, certifying $\Theta(N + \log D)$ worst-case time."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"When $U = 0$ and $D > 0$, every positive integer divides $0$, so the greatest common divisor is $g = \mathrm{gcd}(0, D) = D > 0$. "
                    r"Dividing both components by $g$ yields $(0/D, D/D) = (0, 1)$ automatically, without any explicit `if U == 0` special case."
                ),
                "why_needed": (
                    r"Verifying the zero-numerator case ensures `0/D` never leaks into output and proves that no divide-by-zero occurs because $D > 0$ forces $g \geq 1$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So if all the signal's energy sits in bin zero and the top sum is zero, Euclid's divider does not crash or print zero over five hundred?",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Not at all! The shared divider equals the bottom number, so dividing both halves automatically hands back crisp zero over one!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For any $U \geq 0$ and $D > 0$, dividing by $g = \mathrm{gcd}(U, D)$ produces coprime integers $p = U/g$ and $q = D/g \geq 1$ with $p/q = U/D$. "
                    r"If another coprime pair $(p', q')$ with $q' \geq 1$ satisfies $p'/q' = p/q$, then $p' q = p q'$; since $\mathrm{gcd}(p, q) = 1$ and $\mathrm{gcd}(p', q') = 1$, Euclid's lemma forces $q \mid q'$ and $q' \mid q$, hence $q' = q$ and $p' = p$."
                ),
                "why_needed": (
                    r"Uniqueness ensures that every mathematically equal centroid serializes to one and only one canonical string `p/q` across all implementations."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Once top and bottom share no prime factors left, cross-multiplying two matching fractions forces their denominators to divide each other — so they have to be the exact same fraction!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That guarantees deterministic bit-for-bit agreement across every compiler and hardware test bench.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Lamé's theorem analyzes the Euclidean remainder sequence $(a, b) \leftarrow (b, a\,\mathrm{mod}\,b)$ backwards from the final nonzero remainder $r_t \geq 1 = F_1$ and $r_{t-1} \geq 2 = F_3$ (or starting $F_1 = F_2 = 1$). "
                    r"Because each quotient is at least $1$, induction shows $r_{t-k} \geq F_{k+1}$, forcing the initial smaller operand $b$ to satisfy $b \geq F_{t+1}$ after $t$ division steps."
                ),
                "why_needed": (
                    r"Lamé's Fibonacci lower bound converts the unknown step count $t$ into a sharp logarithmic upper bound in terms of $D$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "To make Euclid's loop drag on as slowly as humanly possible, every quotient has to equal one — which literally builds the Fibonacci sequence backward!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And since Fibonacci numbers grow so fast, you simply cannot pack very many steps underneath a given denominator!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Under XE17 bounds ($N \leq 32{,}768$ and $P_k \leq 10^9$), $D \leq 3.2768 \times 10^{13}$, which lies strictly between $F_{66} \approx 2.778 \times 10^{13}$ and $F_{67} \approx 4.495 \times 10^{13}$. "
                    r"Therefore $t + 1 \leq 66$, bounding the number of modulo divisions by at most $65$ ($\leq \lfloor \log_\phi(\sqrt{5} D) \rfloor$ where $\phi = (1 + \sqrt{5})/2$) and proving $\Theta(N + \log D)$ worst-case time."
                ),
                "why_needed": (
                    r"Pinning down the concrete 65-step ceiling guarantees that exact rational reduction adds negligible microsecond cost even at maximum problem scale."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Sixty-five tiny remainder steps at absolute worst — even on thirty-two thousand maxed-out bins! That finishes faster than you can blink.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Two-thousand-year-old number theory still flying faster than modern hardware limits!",
                    },
                ],
            },
        ],
    },
    "XE17-T3": {
        "deep_explanation": (
            r"This theorem explains both why exact integer arithmetic succeeds effortlessly on XE17 and why naive IEEE-754 64-bit floating point fails catastrophically. "
            r"Evaluating the extremal spectrum ($N = 32{,}768$, every $P_k = 10^9$) shows that total power peaks at $D_{\max} = 3.2768 \times 10^{13} < 2^{45}$ and the weighted moment peaks at $U_{\max} = \frac{32{,}767 \times 32{,}768}{2} \cdot 10^9 \approx 5.369 \times 10^{17} < 2^{59} < 2^{63} - 1$, sitting strictly inside signed 64-bit (and 128-bit) integer range with zero overflow risk. "
            r"In sharp contrast, IEEE-754 binary64 represents consecutive integers accurately only up to $2^{53} \approx 9.007 \times 10^{15}$, so accumulating $U_{\max}$ in floating point silently drops up to $6$ low-order bits! "
            r"Worse still, two distinct legal rational centroids with denominators up to $D_{\max}$ can lie as close as $1/D_{\max}^2 \approx 9.31 \times 10^{-28}$, twelve orders of magnitude tighter than double-precision machine epsilon ($2.22 \times 10^{-16}$), making floating-point reconstruction provably impossible."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "skeptical",
                "text": "Wait a second — standard double-precision decimals are accurate to sixteen digits! Couldn't you just compute the spectral centroid as a regular decimal and convert it back into a fraction at the end?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "urgent",
                "text": "Nope — and this theorem catches two fatal traps waiting for anyone who tries! First, the weighted sum grows up past five hundred quadrillion, which blows right past the exact whole-number limit of standard decimals and quietly chops off the last six binary digits!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "dramatic",
                "text": "And the second trap is even wilder: two completely different legal brightness fractions can sit closer together than one part in a billion billion billion! To a standard decimal ruler that only sees sixteen digits, those distinct fractions blur together into the exact same smudge!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Yet regular sixty-four-bit whole numbers hold both giant sums with room to spare and zero lost bits — proving exact integer reduction is not just cleaner, it is mathematically irreplaceable.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the weighted top sum grow so much bigger than the plain total power?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because every bin's power gets multiplied by its slot number! On thirty-two thousand bins, the high slots multiply a billion by thirty-two thousand — pushing the total past five hundred quadrillion while the plain power stays around thirty trillion.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Aha! That extra slot multiplier is what pushes the top sum past the exact decimal boundary while keeping it safely inside sixty-four-bit whole numbers!",
                    },
                ],
            },
            {
                "question": "Why can two valid fractions sit so unbelievably close together?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Think of two slightly different fractions whose bottoms are each around thirty trillion. When you subtract them, their shared denominator is the product of both bottoms — around a trillion trillion — so their gap can shrink all the way down to one over a trillion trillion!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Standard double-precision floats stop telling numbers apart around sixteen digits, so they are completely blind to gaps twenty-seven digits deep.",
                    },
                ],
            },
            {
                "question": "Why do some programs still use double-wide whole numbers if standard counters already fit?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Because fifty-nine bits out of sixty-three leaves just four bits of safety margin — plenty for the stated limit, yet using a wider integer or Python's unlimited integers buys massive extra breathing room if a future sensor doubles its window length!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Safety belt plus airbag — zero overflow today and zero headaches tomorrow.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof evaluates the exact worst-case upper bounds $D_{\max}$ and $U_{\max}$ at $N = 32{,}768$ and $P_k = 10^9$ to certify signed 64-bit and 128-bit integer safety. "
            r"It then confronts IEEE-754 binary64 with two concrete obstructions: $U_{\max}$ exceeds the exact-integer threshold $2^{53}$ by six bits, and the minimal Farey gap $1 / D_{\max}^2 \approx 9.31 \times 10^{-28}$ between distinct valid centroids lies twelve orders of magnitude below machine epsilon $\varepsilon_{\mathrm{mach}} \approx 2.22 \times 10^{-16}$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Setting every bin to the maximum allowed value $P_k = 10^9$ across the maximum length $N = 32{,}768 = 2^{15}$ gives $D_{\max} = 32{,}768 \times 10^9 = 3.2768 \times 10^{13}$. "
                    r"Since $2^{45} \approx 3.518 \times 10^{13}$, $D_{\max} < 2^{45}$ sits comfortably within signed 64-bit integer limits."
                ),
                "why_needed": (
                    r"Establishing the tight worst-case ceiling on the denominator $D$ confirms both overflow safety and sets the denominator scale for the Farey-gap proof."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "First we max out every single bin to see how big the denominator can possibly get?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yep! Around thirty-three trillion — tiny compared to a sixty-four-bit whole-number ceiling.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"At the same extremal input, the weighted moment reaches $U_{\max} = 10^9 \sum_{k=0}^{32767} k = 10^9 \cdot \frac{32{,}767 \times 32{,}768}{2} \approx 5.369 \times 10^{17}$. "
                    r"Because $2^{59} \approx 5.765 \times 10^{17} < 2^{63} - 1 \approx 9.223 \times 10^{18}$, both $D$ and $U$ accumulate strictly without overflow in signed 64-bit and 128-bit integer arithmetic."
                ),
                "why_needed": (
                    r"Checking $U_{\max}$ directly proves that the much larger weighted numerator still fits safely inside native 64-bit signed integers."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Using the classic triangular sum formula for all the bin slots puts the top sum around five hundred thirty-seven quadrillion — still sixteen times smaller than a sixty-four-bit signed limit!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Both sums are strictly certified overflow-free in exact integer arithmetic.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"IEEE-754 double precision has a 53-bit significand, so it represents consecutive integers exactly only up to $2^{53} \approx 9.007 \times 10^{15}$. "
                    r"Because $U_{\max} \approx 5.369 \times 10^{17} \approx 59.6 \times 2^{53}$, storing $U_{\max}$ in binary64 quantizes it to multiples of $64$, erasing up to $6$ low-order bits before division even starts."
                ),
                "why_needed": (
                    r"This proves that even before dividing $U$ by $D$, floating-point accumulation corrupts exact numerator values on legal XE17 inputs."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Whoa — out at five hundred quadrillion, standard decimals only count by sixty-fours instead of by ones?!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Exactamundo! Six full bits of the numerator simply evaporate into rounding dust the instant you cast it to a standard float.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Two distinct reduced fractions $p_1/q_1 \neq p_2/q_2$ satisfy $|p_1/q_1 - p_2/q_2| = |p_1 q_2 - p_2 q_1| / (q_1 q_2) \geq 1 / (q_1 q_2)$. "
                    r"With valid denominators up to $D_{\max} \approx 3.277 \times 10^{13}$, distinct centroids can be separated by $1 / D_{\max}^2 \approx 9.31 \times 10^{-28} \ll \varepsilon_{\mathrm{mach}} \approx 2.22 \times 10^{-16}$, proving binary64 collides distinct valid answers."
                ),
                "why_needed": (
                    r"This information-theoretic gap proof rules out any clever floating-point rounding or continued-fraction recovery hack from binary64 alone, cementing exact integer GCD as necessary."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Even if someone tried to guess the fraction back from a rounded double-precision decimal, distinct legal spectra collapse onto the exact same floating-point bit pattern!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Once two answers collide on the exact same decimal, no trick on Earth can un-mix them — exact integer reduction is the only road to true precision.",
                    },
                ],
            },
        ],
    },
    # ==================== FM03 ====================
    "FM03-T1": {
        "deep_explanation": (
            r"When you record a finite clip of a continuous wave and take its raw DFT, chopping the signal off abruptly at the start and end creates ugly spectral leakage — energy from a strong tone splatters across every neighboring frequency bin. "
            r"Multiplying the signal in time by a smooth periodic Hann bell curve $w[n] = \frac{1}{2}(1 - \cos(2\pi n / N))$ gently tapers both ends to zero and slashes that leakage dramatically. "
            r"This theorem reveals an astonishing frequency-domain shortcut: expanding the cosine via Euler's formula proves that multiplying by $w[n]$ in time is algebraically identical to applying a tiny three-point stencil $Y[k] = \frac{1}{2} X[k] - \frac{1}{4}(X[\langle k - 1 \rangle_N] + X[\langle k + 1 \rangle_N])$ directly to the unwindowed DFT $X[k]$! "
            r"Equivalently, the window's frequency response is a superposition of three shifted Dirichlet kernels, and scaling by $4$ gives $4Y[k] = 2(2X[k]) - (2X[k-1] + 2X[k+1])$, eliminating cosine window tables completely while leaving peak bin $k^*$ and peak-to-sidelobe ratio $R$ strictly invariant."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Why do radar and audio engineers fade the start and end of a recording smoothly down to silence before checking its frequencies? Wouldn't fading the ends change the sound?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Imagine snipping a violin note right in the middle of a bow stroke — that sudden cliff edge makes an audible click, and clicks spray fake static across every pitch on the dial! Fading gently in and out like a smooth hill removes the cliff edge so quiet neighboring notes stop getting drowned in fake static.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And here is the wildest engineering shortcut of all: you do NOT even need to build a cosine fade table or multiply your time recording sample by sample! Taking the plain unwindowed frequency chart and blending each bin with a quarter minus each of its two immediate neighbors gives the exact same faded frequency chart down to the last digit!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "A smooth fade across thousands of time samples boils down to touching just three neighboring bins in frequency — zero cosine lookups and exact preservation of both the loudest peak and its sidelobe cleanliness ratio!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does fading a whole clip smoothly in time only mix three adjacent bins in frequency?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Because the Hann bell curve is literally just a flat constant minus one single gentle one-cycle cosine wave! In frequency land, a constant sits at zero shift and a single cosine sits strictly at plus-one and minus-one bin — so multiplying by it can only ever reach one neighbor left and one neighbor right!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "No wonder! A single slow wave in time turns into a tiny three-bin neighborhood in frequency!",
                    },
                ],
            },
            {
                "question": "Why do we subtract the two neighbors instead of adding them?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Notice the minus sign in the bell curve: it starts at zero at the edges and peaks in the middle, which means the one-cycle cosine has a minus sign in front of it! In frequency, those minus signs make the leaking tails of adjacent bins oppose each other and cancel out!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "That subtraction is literally the magic cancellation engine that crushes noisy sidelobes across the entire spectrum!",
                    },
                ],
            },
            {
                "question": "Does multiplying every windowed bin by four change the peak-to-sidelobe ratio?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Not a bit! Multiplying both the main peak and the biggest sidelobe by four cancels straight out in their ratio, AND it lets our three-bin blend use clean whole-number weights straight off the scaled half-size transform!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "No fractions, no window table, and the exact same cleanliness score!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof rewrites the periodic Hann window via Euler's cosine identity $w[n] = \frac{1}{2} - \frac{1}{4} W_N^{-n} - \frac{1}{4} W_N^n$ and substitutes it into the windowed DFT sum. "
            r"Exponent shifting immediately produces the three-point circular stencil on $X[k]$ and, for continuous frequency $\omega$, the shifted Dirichlet kernel superposition $W(\omega)$. "
            r"Finally, scaling $Y[k]$ by the positive constant $4$ connects cleanly to $2X[k]$ while keeping both $\mathrm{arg\,max}$ and the ratio $|Y[k^*]| / S_{\max}$ strictly invariant."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Using Euler's formula $\cos(\theta) = \frac{1}{2}(e^{i\theta} + e^{-i\theta})$ with $\theta = 2\pi n / N$ and $W_N = e^{-i 2\pi / N}$, rewrite the periodic Hann window as $w[n] = \frac{1}{2}(1 - \cos(2\pi n / N)) = \frac{1}{2} - \frac{1}{4} W_N^{-n} - \frac{1}{4} W_N^n$. "
                    r"This expresses the entire time-domain taper as a linear combination of just three DFT basis exponentials: frequencies $0$, $+1$, and $-1$."
                ),
                "why_needed": (
                    r"Decomposing $w[n]$ into powers of $W_N^n$ turns time-domain multiplication directly into simple integer shifts of the DFT bin index $k$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So splitting that cosine bell curve into two opposite-spinning waves is what exposes the three neat pieces?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! One steady half in the middle, minus a quarter spinning one notch forward and a quarter spinning one notch backward.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Substituting this three-term expansion into $Y[k] = \sum_{n=0}^{N-1} x_n w[n] W_N^{kn}$ gives $\frac{1}{2} \sum x_n W_N^{kn} - \frac{1}{4} \sum x_n W_N^{(k-1)n} - \frac{1}{4} \sum x_n W_N^{(k+1)n}$. "
                    r"Because $W_N^{Nn} = 1$ makes DFT indices periodic modulo $N$, this simplifies identically to $Y[k] = \frac{1}{2} X[k] - \frac{1}{4}(X[\langle k - 1 \rangle_N] + X[\langle k + 1 \rangle_N])$."
                ),
                "why_needed": (
                    r"This proves the exact equivalence between time-domain Hann multiplication and the three-point frequency-domain stencil, removing time-domain cosine tables altogether."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Multiplying by a one-notch spin simply shifts the bin index by one left or one right — turning time-domain tapering into a three-bin blend in frequency!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And because the circle wraps smoothly around at the edges, every bin follows the exact same clean rule.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Replacing the discrete bin exponent $W_N^{kn}$ with the continuous frequency variable $e^{-i\omega n}$ and setting $x_n \equiv 1$ computes the DTFT of the window itself: $W(\omega) = \sum_{n=0}^{N-1} w[n] e^{-i\omega n}$. "
                    r"Since $D_N(\omega) = \sum_{n=0}^{N-1} e^{-i\omega n} = e^{-i\omega(N-1)/2} \frac{\sin(N\omega/2)}{\sin(\omega/2)}$, linearity immediately yields $W(\omega) = \frac{1}{2} D_N(\omega) - \frac{1}{4} D_N(\omega - 2\pi/N) - \frac{1}{4} D_N(\omega + 2\pi/N)$."
                ),
                "why_needed": (
                    r"The continuous-frequency Dirichlet superposition reveals how the Hann window behaves between integer DFT bins, which drives the sidelobe decay analysis in Theorem FM03-T2."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Now we see what happens even to pitches falling right between two equalizer bars: the smooth window's footprint is three identical rectangular footprints stacked slightly off-center with opposite signs!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Aha — and stacking them off-center with opposite signs is how those ugly leaking tails cancel each other out!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Multiplying the three-point stencil by $4$ gives $4Y[k] = 2(2X[k]) - (2X[k - 1] + 2X[k + 1])$, accepting the scaled real-FFT output $2X[k]$ directly with zero fractional weights. "
                    r"Because $4 > 0$ multiplies every bin magnitude identically ($|4Y[k]| = 4|Y[k]|$), both the dominant bin $k^* = \mathrm{arg\,max}|4Y[k]|$ and the scaled PSLR $R = \mathrm{round}(100 \cdot |4Y[k^*]| / (4 S_{\max}))$ remain strictly unchanged."
                ),
                "why_needed": (
                    r"Confirming scale invariance of $k^*$ and $R$ validates working directly with $4Y[k]$ to avoid unnecessary divisions by $2$ and $4$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Multiplying the whole formula by four pairs seamlessly with our scaled half-size transform — zero halves, zero quarters, just double the center bin minus its two neighbors!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And since the factor of four cancels right out in both peak picking and the cleanliness ratio, we lose zero accuracy while keeping the math ultra crisp.",
                    },
                ],
            },
        ],
    },
    "FM03-T2": {
        "deep_explanation": (
            r"This theorem quantifies exactly why the Hann window dominates radar, audio instrumentation, and vibration diagnostics over a raw unwindowed (rectangular) clip. "
            r"In terms of the bin offset $\nu = N\omega / (2\pi)$, the three shifted Dirichlet kernels of the Hann window combine asymptotically into the crisp closed form $|\frac{\sin(\pi\nu)}{\pi\nu(1 - \nu^2)}|$, where the slow $O(|\nu|^{-1})$ leakage tails of the center and side kernels cancel out identically! "
            r"That algebraic cancellation triples the asymptotic sidelobe decay rate from $O(|\nu|^{-1})$ ($-6$ dB per octave) to cubic $O(|\nu|^{-3})$ ($-18$ dB per octave) and pushes the strongest sidelobe down from a noisy $-13.26$ dB (about $21.7\%$ of the peak) all the way to $-31.47$ dB (only $2.67\%$ of the peak) — an $18.21$ dB dynamic-range leap! "
            r"The single modest trade-off is that removable zeros at $\nu = \pm 1$ widen the central main lobe so its first true nulls sit at $\nu = \pm 2$ instead of $\pm 1$, which is precisely why FM03 defines sidelobes strictly outside the exclusion zone $|k - k^*| \leq 2$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Okay, fading the ends of a clip with that smooth bell curve sounds nice in theory — but how much quieter do those fake leaking ripples actually get compared to just chopping the clip straight off?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "The difference is night and day! Chopping a clip off flat leaves a huge noisy echo over twenty percent as tall as the real note, and its splatter fades agonizingly slowly as you walk away down the dial. With the Hann bell curve, the three overlapping wave tails cancel their slowest splatter completely, shrinking the biggest echo down below three percent!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "Even better, as you move farther away from a loud tone, those leftover ripples die out cubically fast — three times steeper on a decibel chart! That is why a weak heartbeat or a tiny boat on coastal radar suddenly pops cleanly out of the background clutter.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "There is just one fair price for all that quiet: the main peak itself gets twice as wide, stretching out two bins on either side before hitting zero. That is exactly why our sidelobe check skips the two bins right next to the peak!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the main peak get twice as wide when we smooth the clip edges?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Remember how the smooth bell curve blends each bin with its immediate left and right neighbors? Blending across one neighbor spreads a crisp one-bin spike out to touch its neighbors at plus-one and minus-one, pushing the first quiet zeros out to two bins away!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Trade a tiny bit of peak sharpness right at the center for massive silence across the rest of the entire dial — totally worth it!",
                    },
                ],
            },
            {
                "question": "How big of a practical deal is an eighteen-decibel improvement in sidelobe quietness?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Huge! Eighteen decibels means the worst fake echo drops roughly eight times smaller in height — or over sixty times smaller in power! Quiet tones that were completely buried under a rectangular chop suddenly stand out crystal clear.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "awe",
                        "text": "And farther away from the loud tone, cubic decay keeps driving the floor down so rapidly that distant weak harmonics become visible across huge dynamic ranges.",
                    },
                ],
            },
            {
                "question": "Why do we exclude two bins on either side of the peak when measuring the biggest sidelobe?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Because the Hann main hill doesn't touch zero until two bins out! Bins one and two away still belong to the shoulders of the main note itself — genuine unwanted sidelobes only start strictly past two bins away.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Counting the mountain's own foothills as a rival peak wouldn't be fair — starting strictly past two bins measures true leakage cleanly!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof normalizes the Dirichlet superposition $W(\omega)$ by its DC gain $W(0) = N/2$ and substitutes the bin-offset coordinate $\omega = 2\pi\nu/N$. "
            r"Noting that shifting $\omega$ by $\pm 2\pi/N$ flips both $\sin(N\omega/2)$ and the linear phase factor so the two sign changes cancel, taking $N \rightarrow \infty$ merges the three fractions into $\frac{\sin(\pi\nu)}{\pi\nu(1 - \nu^2)}$. "
            r"From this closed form, cubic $O(|\nu|^{-3})$ decay, main-lobe nulls at $\nu = \pm 2$, and the peak sidelobe of $-31.47$ dB at $\nu_1 \approx 2.3619$ follow directly."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Summing the periodic Hann weights gives $W(0) = \sum_{n=0}^{N-1} \frac{1}{2}(1 - \cos(2\pi n / N)) = N/2$, because the full-period cosine sums to zero. "
                    r"Substituting $\omega = 2\pi\nu/N$ into $D_N(\omega \pm 2\pi/N)$ shifts $N\omega/2$ by $\pm \pi$ (negating $\sin(\pi\nu)$) and multiplies the phase factor $e^{-i\omega(N-1)/2}$ by $e^{\mp i\pi(N-1)/N} = -e^{\pm i\pi/N}$, so the two minus signs cancel and $e^{\pm i\pi/N} \rightarrow 1$ as $N \rightarrow \infty$."
                ),
                "why_needed": (
                    r"Tracking both sign flips carefully explains why the minus signs in $W(\omega)$ remain minus signs when the three $\sin(\pi\nu)$ numerators are factored together."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Wait — shifting a wave by one full bin flips two different signs at once, and those two flips cancel each other right out?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yes! Both the sine lobe and the centering phase flip sign together, leaving the original subtraction signs completely intact so the three tails can fight each other!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Dividing $W(2\pi\nu/N)$ by $W(0) = N/2$ and applying the small-angle limit $N\sin(\pi x / N) \rightarrow \pi x$ as $N \rightarrow \infty$ gives $\left|\frac{\sin(\pi\nu)}{\pi}\left(\frac{1}{\nu} - \frac{1}{2(\nu - 1)} - \frac{1}{2(\nu + 1)}\right)\right|$. "
                    r"Putting the three fractions over the common denominator $\nu(\nu - 1)(\nu + 1) = \nu(\nu^2 - 1)$ combines $2(\nu^2 - 1) - \nu(\nu + 1) - \nu(\nu - 1) = -2$, yielding the exact asymptotic magnitude $\left|\frac{\sin(\pi\nu)}{\pi\nu(1 - \nu^2)}\right|$."
                ),
                "why_needed": (
                    r"Combining the three rational terms reveals the exact algebraic cancellation that transforms linear tail decay into cubic decay."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Watch that numerator collapse: every big squared term cancels out dead to zero, leaving just a tiny constant on top over a cubic denominator!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That single line of algebra is the exact reason smooth windows outperform sharp rectangular chops so dramatically.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $\frac{1}{\nu} - \frac{1}{2(\nu - 1)} - \frac{1}{2(\nu + 1)} = \frac{-1}{\nu(\nu^2 - 1)}$, the leading $O(|\nu|^{-1})$ terms cancel identically, accelerating asymptotic sidelobe roll-off from $O(|\nu|^{-1})$ ($-6$ dB/octave) to $O(|\nu|^{-3})$ ($-18$ dB/octave). "
                    r"At $\nu = \pm 1$, the zeros of $\sin(\pi\nu)$ cancel the denominator factors $(1 - \nu^2)$ to finite height $1/2$, leaving the first true main-lobe nulls at $\nu = \pm 2$ — directly explaining why sidelobe search excludes $|k - k^*| \leq 2$."
                ),
                "why_needed": (
                    r"This step derives both the $-18$ dB/octave roll-off rate and the exact $\pm 2$-bin main-lobe width used in FM03's PSLR definition."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "At one bin off center, the curve still sits halfway up at fifty percent — so the main hill really does stretch all the way out to two bins before touching zero!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And once you step past two bins, that cubic denominator crushes the leftover ripples three times faster per octave!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $|\frac{\sin(\pi\nu)}{\pi\nu(1 - \nu^2)}|$ decreases rapidly across successive lobes $(2, 3), (3, 4), \ldots$, the global peak sidelobe occurs inside the first sidelobe interval $(2, 3)$. "
                    r"Numerical maximization locates the peak at $\nu_1 \approx 2.3619$ with amplitude $0.02671$, giving $20\log_{10}(0.02671) \approx -31.47$ dB — beating the rectangular window's $-13.26$ dB peak sidelobe (at $|\nu| \approx 1.430$) by $18.21$ dB."
                ),
                "why_needed": (
                    r"Computing the exact theoretical $-31.47$ dB benchmark validates radar/analyzer PSLR specifications and explains the huge empirical gap between Hann and rectangular windows."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Checking the very first ripple past two bins gives the exact textbook benchmark every signal engineer memorizes: minus thirty-one point five decibels, beating a flat chop by over eighteen full decibels!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "All from one smooth cosine fade — zero extra transform work!",
                    },
                ],
            },
        ],
    },
    "FM03-L1": {
        "deep_explanation": (
            r"This lemma closes the last missing piece needed to combine a half-size real FFT with the three-point Hann stencil all the way through the Nyquist bin $k = M = N/2$. "
            r"Packing the length-$N$ real input into the length-$M$ complex sequence $z[j] = x_{2j} + i x_{2j+1}$ lets one $M$-point FFT $Z$ unpack every scaled bin $2X[0], 2X[1], \ldots, 2X[M]$ without ever allocating a length-$N$ complex spectrum. "
            r"However, evaluating the three-point Hann stencil $4Y[k] = 2(2X[k]) - (2X[k - 1] + 2X[k + 1])$ right at the Nyquist endpoint $k = M$ asks for one bin beyond the half-spectrum, namely $2X[M + 1]$. "
            r"Because $x$ is real, Hermitian conjugate symmetry immediately supplies the exact boundary closure $2X[M + 1] = 2X[N - (M - 1)] = \overline{2X[M - 1]}$, letting the entire windowed half-spectrum evaluate cleanly in one contiguous sweep with zero wrap-around branches."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait a second — if our three-bin smoothing recipe needs both the left neighbor and the right neighbor of every bin, what happens when we reach the very last halfway bin at the end of our half-size spectrum? There is no right neighbor stored there!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Great catch! Picture standing right at the edge of a bathroom mirror and looking one step past the glass: what do you see staring back? An exact flipped reflection of the step right behind you!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Because the recording is purely real, the phantom bin one step past the halfway line is literally the flipped twin of the bin one step before the halfway line! So you tuck that single mirror copy into one extra slot at the end, and your three-bin loop glides smoothly all the way across without a single awkward edge check!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "That tiny mirror cap bridges two powerhouse tricks together — half-size real transforms AND cosine-free Hann smoothing — cleanly from start to finish.",
            },
        ],
        "interactive_qa": [
            {
                "question": "What happens to the two neighbors right at the halfway bin when you add them together?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Adding a number to its own flipped mirror twin wipes out the imaginary parts completely and simply doubles the real part! And since the halfway bin itself is already purely real, the smoothed halfway bin comes out purely real too!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Everything stays balanced right across the mirror crease — zero stray twist ever leaks into the halfway bin!",
                    },
                ],
            },
            {
                "question": "Why did we also need the zero bin unpacked if we only search from bin one upward?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Because bin one needs its left neighbor — which is bin zero! Luckily, unpacking bin zero from our carpool transform is literally just adding the real and imaginary halves of the very first carpool bin together.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "amused",
                        "text": "Add them to get bin zero, subtract them to get the halfway bin — both endpoints come practically for free!",
                    },
                ],
            },
            {
                "question": "Does adding that one extra mirror slot waste noticeable memory?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "One single extra slot on an array of thousands! And in return you save an entire half-length complex array AND eliminate edge-case branching inside your hot loop.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "One extra ghost slot to keep the whole pipeline fast, tidy, and branchless — total bargain!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof unpacks $2X[0 \ldots M]$ from the half-size $M$-point DFT $Z$ of $z[j] = x_{2j} + i x_{2j+1}$ by solving the conjugate pair $Z[k] = E[k] + iO[k]$ and $\overline{Z[M - k]} = E[k] - iO[k]$. "
            r"Specializing $W_N^0 = 1$ and $W_N^M = -1$ produces closed-form real endpoints $2X[0]$ and $2X[M]$. "
            r"Finally, applying Hermitian symmetry of real $x$ at index $M + 1 = N - (M - 1)$ proves $2X[M + 1] = \overline{2X[M - 1]}$, supplying the exact right stencil neighbor at Nyquist."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Writing $Z[k] = E[k] + iO[k]$ as the sum of the $M$-point DFTs of the real even and odd subsequences, Hermitian symmetry gives $E[M - k] = \overline{E[k]}$ and $O[M - k] = \overline{O[k]}$. "
                    r"Conjugating $Z[M - k]$ therefore flips the sign on $iO[k]$ and produces $\overline{Z[M - k]} = E[k] - iO[k]$."
                ),
                "why_needed": (
                    r"Pairing $Z[k]$ with $\overline{Z[M - k]}$ provides the two independent equations required to separate $E[k]$ and $O[k]$ from one half-size FFT."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Just like before, checking the mirror bin across our half-size carpool flips the passenger's sign while leaving the driver's sign untouched?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exact same magic mirror! Two equations immediately unlock both the even and odd ingredients.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Adding and subtracting the two equations yields $2E[k] = Z[k] + \overline{Z[M - k]}$ and $2O[k] = -i(Z[k] - \overline{Z[M - k]})$. "
                    r"Substituting directly into the radix-2 butterfly $2X[k] = 2E[k] + W_N^k (2O[k])$ recovers $2X[k] = (Z[k] + \overline{Z[M - k]}) - i W_N^k (Z[k] - \overline{Z[M - k]})$ for all interior bins $1 \leq k < M$."
                ),
                "why_needed": (
                    r"This explicit formula unpacks all $M - 1$ interior spectral bins needed for the Hann stencil using only $O(M)$ operations."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Add to get twice the even group, subtract and rotate to get twice the odd group, and merge them with one phase turn per bin!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Every interior bin from one up to just before halfway drops right out at double scale, ready for our four-times Hann stencil.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"At the endpoints $k = 0$ and $k = M$, $M$-periodicity gives $E[0] = E[M] = \mathrm{Re}\,Z[0]$ and $O[0] = O[M] = \mathrm{Im}\,Z[0]$. "
                    r"Since $W_N^0 = +1$ and $W_N^M = -1$, we immediately obtain $2X[0] = 2(\mathrm{Re}\,Z[0] + \mathrm{Im}\,Z[0])$ and $2X[M] = 2(\mathrm{Re}\,Z[0] - \mathrm{Im}\,Z[0])$."
                ),
                "why_needed": (
                    r"Both endpoints are required by the three-point Hann stencil — $2X[0]$ as the left neighbor of $k = 1$, and $2X[M]$ as both bin $M$ and the right neighbor of $k = M - 1$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Sum the two halves of the first carpool bin for zero frequency, subtract them for the halfway frequency — both borders done in two plain additions!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "That fills the entire front half of our chart from zero all the way to the halfway line.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $N = 2M$, the bin just past Nyquist satisfies $M + 1 = 2M - (M - 1) = N - (M - 1)$. "
                    r"Hermitian conjugate symmetry of real $x$ therefore forces $X[M + 1] = \overline{X[M - 1]}$ (hence $2X[M + 1] = \overline{2X[M - 1]}$), supplying the exact right neighbor needed to compute $4Y[M] = 2(2X[M]) - (2X[M - 1] + 2X[M + 1])$."
                ),
                "why_needed": (
                    r"Without this conjugate boundary closure, evaluating the three-point Hann stencil at Nyquist $k = M$ would either read out of bounds or require computing the full length-$N$ spectrum."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "One single conjugate copy — placing the flipped version of bin before-halfway right after halfway — seals the boundary cleanly!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Now the three-bin Hann blend runs seamlessly right through the halfway bin with zero special boundary math.",
                    },
                ],
            },
        ],
    },
    # ==================== FM09 ====================
    "FM09-T1": {
        "deep_explanation": (
            r"When a signal's pitch changes over time — like birdsong chirps, spoken vowels, or brain-wave sleep spindles — a single global DFT blurs every moment together. "
            r"The Short-Time Fourier Transform (STFT) solves this by sliding a Hann window of width $W$ across the signal in hops of $H$ samples, building a 2D time-frequency spectrogram whose dominant ridge $k_f^*$ tracks the strongest pitch inside each frame $f$. "
            r"This theorem proves that every individual frame inherits the exact same algebraic accelerators as a single real spectrum: Hermitian symmetry restricts peak tracking strictly to $\mathcal{K}_W = \{1, \ldots, M\}$ ($M = W/2$), half-size real-FFT unpacking on $z_f[j] = x[fH + 2j] + i x[fH + 2j + 1]$ recovers $2X_f[0 \ldots M]$ with boundary closure $2X_f[M + 1] = \overline{2X_f[M - 1]}$, and the three-point stencil $4Y_f[k] = 2(2X_f[k]) - (2X_f[k - 1] + 2X_f[k + 1])$ produces $16 P_f[k] = |4Y_f[k]|^2$ with zero window tables and zero square roots! "
            r"Both vectorized NumPy pipelines and zero-allocation streaming Rust engines use this identical theorem to extract exact spectrogram ridges at top speed."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "If a songbird whistles a note that glides smoothly from low to high, one giant frequency chart for the whole clip just smears all the notes into one pile. How do spectrogram apps draw that crisp glowing ribbon tracing the melody over time?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Picture holding a narrow moving spotlight over a sheet of music and sliding it forward a few inches at a time! Inside each short snapshot frame, the bird's whistle is nearly steady — so you measure the loudest note in frame one, hop forward to frame two, measure again, and connect the brightest peaks into a smooth melody line!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And here is what makes real-time spectrogram apps fly: every single sliding frame gets the exact same triple speed boost! Carpool the real readings into a half-size transform, apply the three-neighbor Hann fade right in frequency space with zero cosine tables, and compare squared loudness directly without ever taking a single square root!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Stack hundreds or thousands of those turbocharged mini-snapshots side by side, and you can track birdsong, human speech formants, or live hospital brainwaves effortlessly in real time.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why don't we need to take square roots when searching for the loudest frequency in each frame?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Because squaring never changes who wins a race between positive numbers! If one tower is taller than another, its height squared is guaranteed to be bigger too — so comparing squared powers directly saves thousands of expensive square-root steps without ever changing the winner.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "And whether you scale every frame's power up by sixteen or take the square root, the tallest bar is always the exact same note!",
                    },
                ],
            },
            {
                "question": "Wait — why apply the Hann fade in frequency space instead of multiplying each frame in time?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "When you slide a spotlight across two thousand overlapping frames, skipping time-domain window multiplication saves touching every sample in every frame with a cosine table! Instead you pack the raw readings directly into a half-size transform and do three cheap additions per bin at the end.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Less memory bandwidth, zero trig tables, and mathematically identical frame-by-frame ridges!",
                    },
                ],
            },
            {
                "question": "How do music-identification apps use these glowing peak ridges?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "excited",
                        "text": "Even inside a noisy cafe, the loudest melody peaks stick out above the chatter like mountain tops piercing through clouds! Hashing the pattern of where those bright peaks land across time lets an app recognize a song in just a few seconds.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Turning sound into a constellation of mountain peaks — no wonder it works even with clinking coffee cups in the background!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof applies real-signal DFT structure uniformly to every windowed frame $f \in \{0, \ldots, F - 1\}$. "
            r"First, framewise Hermitian symmetry restricts non-DC peak tracking to $\mathcal{K}_W = \{1, \ldots, M\}$. "
            r"Next, combining half-size real-FFT unpacking (with conjugate Nyquist closure $2X_f[M + 1] = \overline{2X_f[M - 1]}$) with Euler's Hann identity produces $4Y_f[k] = 2(2X_f[k]) - (2X_f[k - 1] + 2X_f[k + 1])$, and strict monotonicity of scaling by $16$ and $\sqrt{\cdot}$ proves exact invariance of $k_f^*$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"For each frame $f$, the windowed samples $x[fH + n] w[n]$ are strictly real while $W_W^{(W - k)n} = \overline{W_W^{kn}}$. "
                    r"Conjugating $Y_f[k]$ therefore yields $Y_f[W - k] = \overline{Y_f[k]}$ and equal spectrogram power $P_f[W - k] = P_f[k]$, confirming that $\max_{1 \leq k < W} P_f[k] = \max_{k \in \mathcal{K}_W} P_f[k]$ over $\mathcal{K}_W = \{1, \ldots, M\}$."
                ),
                "why_needed": (
                    r"This confirms that restricting the ridge search to the lower half-spectrum $\{1, \ldots, W/2\}$ never misses a dominant frequency in any frame."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Because each short snapshot frame is still a real-world clip, its frequency chart still splits into mirror-image halves?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Every single frame! So we only ever have to scan the lower half of each snapshot to spot its loudest note.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Packing frame $f$'s even and odd samples into $z_f[j] = x[fH + 2j] + i x[fH + 2j + 1]$ ($0 \leq j < M$) gives $Z_f[k] = E_f[k] + iO_f[k]$ and $\overline{Z_f[M - k]} = E_f[k] - iO_f[k]$. "
                    r"Solving gives $2E_f[k] = Z_f[k] + \overline{Z_f[M - k]}$, $2O_f[k] = -i(Z_f[k] - \overline{Z_f[M - k]})$, and $2X_f[k] = 2E_f[k] + W_W^k (2O_f[k])$ for $0 \leq k \leq M$, closed at Nyquist by $2X_f[M + 1] = \overline{2X_f[M - 1]}$."
                ),
                "why_needed": (
                    r"This reduces every frame's FFT size from $W$ to $M = W/2$ while furnishing every neighbor bin required by the Hann stencil."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Each frame runs our half-size carpool transform and caps the end with that single mirror bin — instantly halving transform work across all two thousand frames!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "All the ingredients for smoothing are now sitting right in place.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Substituting $w[n] = \frac{1}{2} - \frac{1}{4}(W_W^{-n} + W_W^n)$ into $Y_f[k] = \sum_{n=0}^{W-1} x[fH + n] w[n] W_W^{kn}$ produces $Y_f[k] = \frac{1}{2} X_f[k] - \frac{1}{4}(X_f[k - 1] + X_f[k + 1])$ modulo $W$. "
                    r"Multiplying by $4$ gives $4Y_f[k] = 2(2X_f[k]) - (2X_f[k - 1] + 2X_f[k + 1])$ directly in terms of the unpacked array $2X_f[0 \ldots M + 1]$."
                ),
                "why_needed": (
                    r"Applying the Hann window via this three-point spectral stencil eliminates per-frame time-domain window multiplication and scales cleanly without fractional factors."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Then double each center bin, subtract its left and right neighbors, and you have the exact Hann-faded frame spectrum scaled up neatly by four!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Not a single time-domain cosine multiply needed for any of those frames!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Every bin's squared magnitude satisfies $|4Y_f[k]|^2 = 16 |Y_f[k]|^2 = 16 P_f[k]$. "
                    r"Because multiplication by $16 > 0$ and the square root $\sqrt{\cdot}$ are both strictly increasing on $[0, \infty)$, maximizing either $|4Y_f[k]|$ (e.g., vectorized NumPy `abs`) or $|4Y_f[k]|^2$ (square-root-free Rust) yields the exact same ridge index $k_f^*$."
                ),
                "why_needed": (
                    r"This certifies that both magnitude-based and squared-power-based implementations agree bit-for-bit on the entire frequency trajectory $(k_0^*, \ldots, k_{F-1}^*)$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Whether your code compares heights or squared heights, multiplying by sixteen preserves the strict ordering — so the winning ridge bin is guaranteed identical!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Fast, exact, and completely interchangeable across vectorized and streaming implementations.",
                    },
                ],
            },
        ],
    },
    "FM09-T2": {
        "deep_explanation": (
            r"Why can't a spectrogram simultaneously pinpoint the exact millisecond a snare drum hits AND the exact tenth-of-a-hertz pitch of a bass note? "
            r"The Heisenberg-Gabor uncertainty principle gives the fundamental physical law: for any unit-norm analysis window $g \in L^2(\mathbb{R})$, its temporal spread $\sigma_t$ and angular frequency spread $\sigma_\omega$ are locked together by $\sigma_t \sigma_\omega \geq \frac{1}{2}$ — shrinking the time window inevitably smears frequency resolution, and sharpening frequency resolution inevitably blurs time! "
            r"Discretely, a length-$W$ Hann window at sampling rate $f_s$ spans $\Delta t = W / f_s$ in time and has a $\pm 2$-bin main lobe of width $\Delta f = 4 f_s / W$ in frequency, fixing the crisp discrete trade-off product $\Delta t \cdot \Delta f = 4$ regardless of $W$. "
            r"Equally remarkable is the second half of this theorem: hopping a Hann window by exactly $50\%$ overlap ($H = M = W/2$) satisfies the Constant-Overlap-Add (COLA) partition of unity $\sum_{f \in \mathbb{Z}} w[n - fM] \equiv 1$, meaning overlapping bell curves add up to a perfectly flat $1.0$ at every single sample for lossless audio resynthesis!"
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — if a narrow spotlight catches fast drumbeats cleanly and a wide spotlight measures musical pitches cleanly, why can't we just build a super-spotlight that is razor-sharp in both time AND pitch at the exact same moment?",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "Nature itself puts a hard speed limit on that! To tell two very close bass notes apart, you simply have to listen long enough to count several slow cycles of the wave — and listening longer means you lose track of the exact split second something changed. Making your spotlight twice as sharp in time automatically makes it twice as wide in pitch!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "And here is a gorgeous bonus about sliding those bell-shaped Hann windows across a recording! If you start each new hill right at the peak of the previous hill — fifty percent overlap — the falling tail of one hill and the rising front of the next hill fit together like puzzle pieces and add up to a dead-flat table of height one everywhere!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "That flat-table trick is why modern speech enhancers and noise-canceling headphones can slice your voice into overlapping frames, gently clean up the background noise inside each frame, and stitch the frames back together with zero pulsing or bumpy seams!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Is this time-versus-pitch limit just a flaw of our math, or is it baked into sound itself?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "It is baked straight into the physics of waves — the exact same mathematical principle behind Heisenberg uncertainty in quantum physics! A tiny instantaneous click is literally made of all pitches at once, while a pure single pitch has to ring smoothly over time to exist at all.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Whoa — the exact same law governs both music spectrograms and quantum particles! No algorithm can ever cheat it, only pick the right balance for the job.",
                    },
                ],
            },
            {
                "question": "How do audio engineers choose the spotlight width when tuning a spectrogram?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "It depends on what you are listening for! For human speech, twenty to thirty milliseconds hits the sweet spot — short enough to catch quick syllables and long enough to read vowel pitches cleanly. For deep bass music or slow brainwaves, you widen the window to sharpen low pitches.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Think of picking a camera lens: fast sports need a fast shutter, dim stars need a long exposure!",
                    },
                ],
            },
            {
                "question": "Why do two overlapping Hann hills add up to an exact flat line of height one?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Because shifting a cosine wave by exactly half a cycle flips every crest into an equal-sized valley! When you add the two shifted hills together, the two opposite cosines cancel out completely, leaving half plus half equals a rock-solid flat one at every single sample!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Zero wobbles, zero dips, zero bumps — pure seamless stitching!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof establishes the continuous Heisenberg-Gabor bound $\sigma_t \sigma_\omega \geq \frac{1}{2}$ via Plancherel's theorem, integration by parts on $t|g(t)|^2$, and the Cauchy-Schwarz inequality. "
            r"It then computes the exact discrete Hann time-bandwidth product $\Delta t \cdot \Delta f = 4$ from the window span $W / f_s$ and the $\pm 2$-bin main-lobe width $4 f_s / W$. "
            r"Finally, pairing the two active windows covering any sample $n$ at $50\%$ hop $H = W/2$ uses $\cos(\theta + \pi) = -\cos(\theta)$ to prove the exact COLA identity $w[r] + w[r + M] \equiv 1$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Shift $g$ in time and modulate it in frequency so its mean time and mean angular frequency are both zero without changing $\sigma_t$ or $\sigma_\omega$, keeping $\int |g(t)|^2 dt = 1$. "
                    r"Because differentiation in time multiplies the Fourier transform by $i\omega$, Plancherel's theorem identifies the frequency variance directly in the time domain as $\sigma_\omega^2 = \int_{-\infty}^{\infty} |g'(t)|^2 dt$."
                ),
                "why_needed": (
                    r"Expressing both $\sigma_t^2 = \int t^2 |g(t)|^2 dt$ and $\sigma_\omega^2 = \int |g'(t)|^2 dt$ as integrals over the same variable $t$ enables applying Cauchy-Schwarz directly."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Wait — how do we measure how spread out the frequencies are without even leaving the time view?",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Sharp, fast wiggles have steep slopes! Measuring how steep a window's slope is directly measures how wide its frequency spread has to be.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Since $t|g(t)|^2 \rightarrow 0$ as $|t| \rightarrow \infty$, integrating $\int t \frac{d}{dt}|g(t)|^2 dt$ by parts gives $1 = \int |g(t)|^2 dt = -\int t (g'(t)\overline{g(t)} + g(t)\overline{g'(t)}) dt = -2\,\mathrm{Re}\int t g(t)\overline{g'(t)} dt$. "
                    r"Applying the Cauchy-Schwarz inequality yields $1 \leq 2 (\int t^2 |g(t)|^2 dt)^{1/2} (\int |g'(t)|^2 dt)^{1/2} = 2\sigma_t \sigma_\omega$, establishing $\sigma_t \sigma_\omega \geq \frac{1}{2}$."
                ),
                "why_needed": (
                    r"This proves the universal lower bound on simultaneous time-frequency localization for every square-integrable window function."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Squeeze the window tighter in time and its hills get steeper — forcing the frequency spread upward so their product can never sneak below one-half!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Every spectrogram designer on Earth works right inside that ironclad trade-off.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For a discrete length-$W$ periodic Hann frame sampled at rate $f_s$, the physical frame duration is $\Delta t = W / f_s$ and the DFT bin spacing is $f_s / W$. "
                    r"Because Theorem FM03-T2 places the Hann main-lobe nulls at $\pm 2$ bins (total width $4$ bins), the frequency main-lobe width is $\Delta f = 4 f_s / W$, locking their product at $\Delta t \cdot \Delta f = (W/f_s)(4f_s/W) = 4$ independent of both $W$ and $f_s$."
                ),
                "why_needed": (
                    r"This turns the abstract uncertainty bound into an exact engineering sizing formula linking window length $W$ to time and frequency resolution."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Watch the window length cancel cleanly right out of the product: double your window length and your time blur doubles while your pitch blur cuts cleanly in half — their product stays locked at four!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No matter what sampling rate or window size you pick, you are sliding along that exact fixed trade-off curve.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"With $50\%$ overlap ($H = M = W/2$), every time sample $n$ is covered by exactly two adjacent Hann windows at relative offsets $r = n\,\mathrm{mod}\,M \in \{0, \ldots, M - 1\}$ and $r + M$. "
                    r"Summing both weights uses $\frac{2\pi(r + M)}{W} = \frac{2\pi r}{W} + \pi$ and $\cos(\theta + \pi) = -\cos(\theta)$: $w[r] + w[r + M] = 1 - \frac{1}{2}(\cos(2\pi r/W) + \cos(2\pi r/W + \pi)) = 1$ identically."
                ),
                "why_needed": (
                    r"Proving the exact COLA unity partition guarantees that overlapping STFT frames sample every instant with uniform weight and invert back to the time domain without amplitude ripple."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "At every single tick of the clock, the two overlapping hills sit exactly half a cycle out of step — their wavy halves wipe each other out and leave a dead-level floor of height one!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Clean analysis going forward, and seamless flat-gain reconstruction coming back!",
                    },
                ],
            },
        ],
    },
    "FM09-L1": {
        "deep_explanation": (
            r"This lemma certifies both the computational scalability and the floating-point exactness of sliding-frame STFT peak tracking across all $F = \lfloor (N - W)/H \rfloor + 1$ frames. "
            r"Each frame executes a single half-size $M = W/2$ radix-2 FFT, linear unpacking, and three-point Hann convolution in $\Theta(W \log W)$ arithmetic operations, summing to $\Theta(FW \log W)$ total flops — while streaming in just $O(N + W)$ memory in Rust or vectorized $\Theta(FW)$ batch arrays in Python. "
            r"Equally crucial, IEEE-754 double-precision radix-2 FFTs satisfy normwise backward error $\|\hat{Y}_f - Y_f\|_2 \leq c \varepsilon_{\mathrm{mach}} (\log_2 W) \|s_f\|_2$, bounding relative spectral power error below $10^{-13}$ — more than twelve orders of magnitude smaller than the guaranteed $1.8\times$ ridge separation margin ($0.8 / 1.8 \approx 0.444$), certifying zero ridge-index flips on every single frame."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "When we slide a spotlight across two thousand overlapping frames in a row, how fast does the whole spectrogram run — and could tiny rounding errors ever make the ridge jump to the wrong pitch on a single frame?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "Super fast! Even at the tightest hop with over two thousand frames, each tiny half-size transform only takes a handful of butterfly stages — the entire spectrogram finishes in milliseconds! And a streaming version only ever keeps one tiny scratch workspace in memory at a time.",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "And don't worry about the ridge hopping to the wrong note! Even though each frame runs through floating-point butterflies, standard double-precision rounding error is smaller than one part in ten trillion — while the true winning note towers nearly twice as high as every runner-up!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Twelve full orders of magnitude of safety cushion on every single frame means the tracked melody line is guaranteed completely exact from frame zero to the final frame.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Does rounding error accumulate from frame one into frame two thousand?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Not at all! Each frame reads directly from the clean original recording and computes its own independent half-size transform from scratch, so tiny rounding dust from frame one never spills over into frame two.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "Fresh slate on every single frame — zero snowballing error!",
                    },
                ],
            },
            {
                "question": "Why does the Python version use more memory than the Rust version?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "In Python, stacking all frames into one big two-dimensional table lets fast C libraries crunch every frame in a single vectorized sweep! In Rust, native loops are already blazingly fast, so you just reuse one tiny window-sized buffer over and over as you march across the signal.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Both do the exact same number of arithmetic operations — one trades a little RAM for vector throughput, the other streams in near-zero workspace!",
                    },
                ],
            },
            {
                "question": "How tight can a separation margin get before double precision would actually struggle?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "amused",
                        "text": "Two competing peaks would have to be tied to more than twelve decimal places before double-precision haze could possibly confuse them! An eighty-percent lead is like comparing a mountain peak to a coffee table.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Zero chance of a false jump anywhere along the spectrogram!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof tallies per-frame arithmetic across all $F$ complete frames to establish $\Theta(FW \log W)$ time complexity and compare streaming $O(N + W)$ versus batched $\Theta(FW)$ space. "
            r"It then applies standard radix-2 FFT normwise backward stability ($\varepsilon_{\mathrm{mach}} = 2^{-52}$) to bound relative power error below $10^{-13}$, far underneath the $0.8/1.8 \approx 0.444$ relative threshold required to perturb the $1.8\times$ peak separation."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"For each frame $f$, the half-size $M = W/2$ radix-2 FFT performs $\frac{M}{2}\log_2 M = \frac{W}{4}\log_2(W/2)$ complex butterflies, followed by $O(W)$ unpacking, three-point Hann stencil, and linear peak scanning. "
                    r"Consequently, every single frame completes in $\Theta(W \log W)$ floating-point operations."
                ),
                "why_needed": (
                    r"Establishing the per-frame cost $\Theta(W \log W)$ forms the direct building block for total spectrogram complexity."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So inside each individual frame, the half-size fast transform dominates the work, and the smoothing and peak search are just quick linear sweeps?",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Spot on! Fast butterflies followed by two super-cheap linear loops per frame.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Across the $F = \lfloor (N - W)/H \rfloor + 1 \leq 2{,}047$ complete frames (worst case $N = 8{,}192, W = 8, H = 4$), summing per-frame work yields $\Theta(FW \log W)$ total flops. "
                    r"A streaming implementation reuses a single length-$W$ scratch buffer for $O(N + W)$ space, whereas a vectorized batched array holds all frames simultaneously in $\Theta(FW)$ space."
                ),
                "why_needed": (
                    r"Bounding worst-case total flops and memory confirms that both streaming and batched solvers fit effortlessly inside the $2{,}000$ ms and $256$ MB limits."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Even at the busiest possible settings with over two thousand overlapping windows, the total workload stays tiny and memory stays completely under control!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Streaming for tiny embedded footprint, batching for vectorized speed — both rock-solid inside budget.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"By classic radix-2 FFT backward stability in IEEE-754 binary64 ($\varepsilon_{\mathrm{mach}} = 2^{-52} \approx 2.22 \times 10^{-16}$), each computed frame spectrum obeys $\|\hat{Y}_f - Y_f\|_2 \leq c \varepsilon_{\mathrm{mach}} (\log_2 W) \|s_f\|_2$ (where $s_f$ is the frame slice). "
                    r"With $W \leq 256$ ($\log_2 W \leq 8$), relative spectral power perturbation sits well below $10^{-13}$, which is over twelve orders of magnitude smaller than the $(1.8 - 1)/1.8 = 0.8/1.8 \approx 0.444$ relative perturbation needed to invert the $1.8\times$ peak margin."
                ),
                "why_needed": (
                    r"This rigorous perturbation check guarantees that floating-point roundoff can never cause an off-by-one ridge error on any frame."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "To flip the winning pitch when it leads by eighty percent, rounding noise would have to reach over forty percent — instead, our actual rounding noise stays below a ten-trillionth!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "That is twelve zeroes of pure mathematical peace of mind on every single frame!",
                    },
                ],
            },
        ],
    },
    # ==================== FM12 ====================
    "FM12-T1": {
        "deep_explanation": (
            r"An ideal spectral bandpass filter keeps every frequency inside a chosen passband $[k_{\mathrm{lo}}, k_{\mathrm{hi}}]$ at full strength $1$ and erases every frequency outside it to exact $0$. "
            r"Writing this filter in unitary DFT coordinates as $P = F_N^* D_m F_N$ reveals that $P$ is a genuine Hermitian orthogonal projection ($P^2 = P = P^*$) onto the passband subspace $\mathcal{V} = \mathrm{span}\{f_k : m_k = 1\}$: filtering an already-filtered signal a second time changes nothing, and the removed stopband component is strictly orthogonal to the kept passband signal. "
            r"In the time domain, $y = Px$ equals circular convolution $h * x$ with an impulse response $h[n] = \frac{1}{N} \sum_{m_k = 1} \cos(2\pi k n / N)$ that is purely real, perfectly even ($h[-n\,\mathrm{mod}\,N] = h[n]$), and strictly zero-phase! "
            r"Because every passband frequency receives zero phase delay, earthquake seismographs and mastering audio equalizers can isolate target frequency bands without shifting wave arrival times by even a fraction of a sample."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "When an earthquake observatory filters out ocean rumble and power-line hum to isolate a tremor's exact wave arrival, how do they make sure the filter itself doesn't delay the tremor and throw off the arrival clock?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Picture shining a flashlight straight down onto a flat floor to cast a clean shadow! An ideal frequency bandpass filter works just like a pure geometric shadow: it keeps the notes inside your chosen band completely untouched and drops everything outside straight to zero — without nudging any surviving wave forward or backward in time!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "excited",
                "text": "And because every kept note stays paired with its mirror twin spinning the opposite way, all the lopsided sine shifts cancel out! In the time view, that builds a perfectly symmetric, balanced echo pattern — zero tilt, zero lag, pure zero-phase timing!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "playful",
                "text": "Even better, casting a shadow twice gives the exact same shadow! Run an already-filtered signal through the exact same ideal bandpass mask a second time, and not a single number moves.",
            },
        ],
        "interactive_qa": [
            {
                "question": "What does zero-phase mean in plain everyday terms?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Many real-time analog filters push different pitches slightly later in time, which smears sharp drum hits or shifts the exact second an earthquake wave arrives! Zero-phase means every surviving pitch stays locked to its exact original timestamp — zero smearing and zero timing shift.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "So the tremor's peak lands on the exact same millisecond after filtering as before filtering!",
                    },
                ],
            },
            {
                "question": "Why does running the exact same filter a second time leave the signal completely unchanged?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Because the frequency mask is pure ones and zeroes! On the first pass, unwanted bins multiply by zero and vanish while wanted bins multiply by one and stay intact. On the second pass, zeroes stay zero and ones stay one — like sifting flour twice through the exact same screen!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "In linear algebra, that clean 'doing it twice equals doing it once' property is the hallmark of an orthogonal projection.",
                    },
                ],
            },
            {
                "question": "Why is the time-domain blending pattern perfectly symmetric left-to-right?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Because we turned on each frequency bin together with its exact mirror partner! Adding opposite-spinning pairs cancels out every lopsided sine piece and leaves pure symmetric cosine hills that read identically forward and backward.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Mirror symmetry in frequency guarantees left-right symmetry in time — and left-right symmetry guarantees zero timing shift!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof checks the orthogonal projection axioms $P^2 = P$ and $P^* = P$ directly from idempotence and self-adjointness of the binary mask $D_m$ combined with unitarity $F_N F_N^* = I_N$. "
            r"It then extracts the circular-convolution impulse response $h[n] = \frac{1}{N}\sum_{k=0}^{N-1} m_k e^{i 2\pi k n / N}$ via the circular convolution theorem. "
            r"Pairing conjugate bins $k$ and $N - k$ (guaranteed by $m_{N - k} = m_k$) cancels all imaginary sine terms, leaving the strictly real, even, zero-phase cosine sum $h[n] = \frac{1}{N}\sum_{m_k = 1} \cos(2\pi k n / N)$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Each diagonal entry of $D_m = \mathrm{diag}(m_0, \ldots, m_{N-1})$ lies in $\{0, 1\}$, satisfying $m_k^2 = m_k$ and $\overline{m_k} = m_k$. "
                    r"Matrix-wise this immediately yields $D_m^2 = D_m$ (idempotent) and $D_m^* = D_m$ (Hermitian)."
                ),
                "why_needed": (
                    r"Idempotence and self-adjointness of the diagonal mask in the frequency basis are the exact algebraic properties that transfer through $F_N$ to the time-domain operator $P$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So because every switch on the frequency mask is strictly either zero or one, squaring it or flipping it does nothing at all?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! Zero times zero is zero, one times one is one, and real switches stay identical when conjugated.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Using unitarity of the normalized DFT matrix ($F_N F_N^* = I_N$), multiply $P$ by itself: $P^2 = (F_N^* D_m F_N)(F_N^* D_m F_N) = F_N^* D_m (F_N F_N^*) D_m F_N = F_N^* D_m^2 F_N = F_N^* D_m F_N = P$. "
                    r"Likewise $P^* = (F_N^* D_m F_N)^* = F_N^* D_m^* F_N = P$, certifying that $P$ is the orthogonal projection onto the subspace $\mathcal{V} = \mathrm{span}\{f_k : m_k = 1\}$."
                ),
                "why_needed": (
                    r"Proving $P^2 = P = P^*$ certifies idempotence (re-filtering has no effect) and orthogonality between the passed signal $Px$ and rejected residual $(I - P)x$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Because the forward and reverse transforms undo each other cleanly, the inner pair cancels away and leaves our simple binary mask squared — proving filtering twice changes nothing!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And matching its own transpose-conjugate proves the cut is cleanly perpendicular, just like dropping a shadow straight onto a floor.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $P$ multiplies the DFT $X[k]$ pointwise by the frequency response $m_k$, the circular convolution theorem states that $y = Px = h * x$ in the time domain. "
                    r"Taking the inverse DFT of the mask gives the exact circular impulse response $h[n] = \frac{1}{N} \sum_{k=0}^{N-1} m_k e^{i 2\pi k n / N}$."
                ),
                "why_needed": (
                    r"Moving to the impulse response $h[n]$ exposes the filter's physical time-domain symmetry and phase behavior directly."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Pointwise masking in frequency always corresponds to sliding a blending kernel across time — and that kernel is just the reverse transform of our ones-and-zeroes mask!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Let's see what that blending kernel actually looks like in time!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Since $f(N - k) = \min(N - k, k) = f(k)$ enforces $m_{N - k} = m_k$ and $k_{\mathrm{lo}} \geq 1$ forces $m_0 = 0$, every active bin $1 \leq k < M$ pairs with its mirror bin $N - k$: $e^{i 2\pi k n / N} + e^{i 2\pi (N - k)n / N} = 2\cos(2\pi k n / N)$, canceling all sine terms identically (while Nyquist $k = M$, if active, adds real $e^{i\pi n} = \cos(\pi n)$). "
                    r"Summing over all active indices yields $h[n] = \frac{1}{N} \sum_{m_k = 1} \cos(2\pi k n / N)$, which is strictly real, circularly even ($h[-n\,\mathrm{mod}\,N] = h[n]$), and zero-phase."
                ),
                "why_needed": (
                    r"This proves the filter introduces zero imaginary part and zero phase distortion across the entire passband, explaining its value in seismology and EEG timing."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Every active bin teams up with its mirror partner so their sine parts cancel dead to zero, leaving nothing but pure symmetric cosines!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Real, symmetric forward-and-backward, and strictly zero-phase — every signal arrives right on time!",
                    },
                ],
            },
        ],
    },
    "FM12-T2": {
        "deep_explanation": (
            r"Whenever a signal-processing pipeline modifies a spectrum and transforms back to the time domain, three physical sanity invariants must hold: a real input must produce a strictly real output ($\mathrm{Im}(y[n]) \equiv 0$), excluding bin $0$ ($k_{\mathrm{lo}} \geq 1$) must strip all DC drift so the output has exact zero mean ($\sum_{n=0}^{N-1} y[n] = 0$), and passive filtering must never fabricate energy ($\|y\|_2^2 \leq \|x\|_2^2$). "
            r"This theorem proves all three invariants rigorously for the symmetric bandpass projection $P = F_N^* D_m F_N$. "
            r"Because the real symmetric mask $m_{N-k} = m_k$ preserves Hermitian conjugate symmetry of $\tilde{X}$, conjugating the inverse DFT confirms $\overline{y[n]} = y[n]$; setting $m_0 = 0$ forces $\sum y[n] = \tilde{X}[0] = 0$; and unitary Parseval conservation shows $\|y\|_2^2 = \|x\|_2^2 - \frac{1}{N}\sum_{m_k = 0} |X[k]|^2$, quantifying the exact energy removed from the stopband."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "If you go into a real recording's frequency chart and slice out a bunch of bins with a pair of scissors, could the rebuilt sound wave accidentally pick up weird imaginary artifacts or suddenly get louder than the original?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Not as long as you cut symmetrically! If you keep or erase each pitch together with its exact mirror twin, the remaining chart stays perfectly balanced — so when you rebuild the wave, every imaginary twist still cancels cleanly to zero and you get a purely real recording back!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And because our bandpass window always starts at bin one or higher, the zero-frequency baseline bin gets sliced right out! That automatically centers your filtered recording around exact zero — wiping out slow sensor drift and steady power offsets for free.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "Finally, energy conservation seals the deal: every erased bin strictly subtracts its slice of energy from the pile, so a passive bandpass filter can never boost or blow up the overall signal energy.",
            },
        ],
        "interactive_qa": [
            {
                "question": "What happens if someone forgets to mirror the cut on the upper half of the frequency chart?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "urgent",
                        "text": "Instant imaginary leakage! If you keep bin three but erase its mirror partner near the top of the array, the opposing waves no longer cancel and your rebuilt audio picks up bogus imaginary leftovers — one of the most common mistakes when hand-coding frequency filters!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Always cut both mirror twins together — never leave a lonely frequency without its partner!",
                    },
                ],
            },
            {
                "question": "Why does zeroing out bin zero force the entire rebuilt signal to average out to zero?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Remember what bin zero literally is: it is just the plain sum of every single reading in the clip! Setting bin zero to zero forces the sum of all rebuilt readings to equal exact zero, meaning the positive swings and negative swings balance out to a dead-even average.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "That is why hospital heart and brain monitors use a bandpass filter to wipe away slow baseline wander automatically!",
                    },
                ],
            },
            {
                "question": "Wait — could a single peak sample still overshoot locally even though total energy shrinks?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Sharp eye! Total squared energy across the whole clip can NEVER increase — it drops by the exact energy of the deleted bins. Individual sharp edges can still show gentle ringing ripples, which is why Parseval bounds total energy cleanly rather than every single instant's height.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "thoughtful",
                        "text": "And in wideband radio receivers and audio equalizers, that strict total-energy bound prevents filter blowup and guarantees numerical stability!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof checks realness, zero mean, and energy contraction directly in the frequency domain. "
            r"Multiplying Hermitian-symmetric $X$ by the real symmetric mask $m_{N-k} = m_k$ preserves Hermitian symmetry of $\tilde{X}$, and conjugating the inverse DFT with $r = (N - k)\,\mathrm{mod}\,N$ proves $\overline{y[n]} = y[n]$. "
            r"Evaluating $\tilde{X}[0] = 0$ immediately gives zero sum, while unitary Parseval conservation expresses $\|y\|_2^2$ as $\|x\|_2^2$ minus the non-negative stopband energy."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because $x \in \mathbb{R}^N$, its spectrum obeys $X[N - k] = \overline{X[k]}$ for $1 \leq k < N$ and $X[0], X[M] \in \mathbb{R}$. "
                    r"Multiplying by the real symmetric mask $m_{N - k} = m_k \in \{0, 1\}$ with $m_0 = 0$ preserves every condition: $\tilde{X}[N - k] = m_{N - k} X[N - k] = m_k \overline{X[k]} = \overline{\tilde{X}[k]}$, $\tilde{X}[0] = 0$, and $\tilde{X}[M] = m_M X[M] \in \mathbb{R}$."
                ),
                "why_needed": (
                    r"Confirming that the masked spectrum $\tilde{X}$ stays inside the Hermitian subspace $\mathcal{H}_N$ is the exact prerequisite for recovering a real time-domain waveform."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So multiplying every pair of mirror bins by the exact same switch — both on or both off — keeps the whole chart mirror-symmetric?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Identically symmetric! Both twins either survive intact or disappear together.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Take the complex conjugate of the inverse DFT $y[n] = \frac{1}{N} \sum_{k=0}^{N-1} \tilde{X}[k] W_N^{-kn}$ to get $\overline{y[n]} = \frac{1}{N} \sum_{k=0}^{N-1} \overline{\tilde{X}[k]} W_N^{kn}$. "
                    r"Substituting $\overline{\tilde{X}[k]} = \tilde{X}[(N - k)\,\mathrm{mod}\,N]$ and reindexing via the bijection $r = (N - k)\,\mathrm{mod}\,N$ (where $W_N^{kn} = W_N^{-rn}$) gives $\overline{y[n]} = \frac{1}{N} \sum_{r=0}^{N-1} \tilde{X}[r] W_N^{-rn} = y[n]$, proving $y \in \mathbb{R}^N$."
                ),
                "why_needed": (
                    r"This guarantees that discarding the imaginary part in $\hat{y}_n = \mathrm{round}(\mathrm{Re}(y[n]))$ discards only numerical roundoff dust, never genuine signal content."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Just like before, flipping the rebuilt wave across the real axis simply shuffles mirror bins back into the exact same sum — proving the rebuilt wave is strictly real!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Zero phantom imaginary components left behind.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"By the definition of the DC bin of the filtered signal $y$, $\sum_{n=0}^{N-1} y[n] = \tilde{X}[0] = m_0 X[0]$. "
                    r"Because the passband constraint $k_{\mathrm{lo}} \geq 1$ forces $f(0) = 0 \notin [k_{\mathrm{lo}}, k_{\mathrm{hi}}]$, we have $m_0 = 0$ and therefore $\sum_{n=0}^{N-1} y[n] = 0$, proving $y$ is strictly zero-mean."
                ),
                "why_needed": (
                    r"This guarantees complete rejection of DC offset and slow baseline drift in seismology, EEG, and power-quality monitoring."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Since the sum of all output readings literally equals bin zero, switching bin zero off forces the entire output clip to balance dead center at zero!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Automatic drift removal built right into the passband rule!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"By unitarity of $F_N$, Parseval's identity gives $\|x\|_2^2 = \frac{1}{N} \sum_{k=0}^{N-1} |X[k]|^2$ and $\|y\|_2^2 = \frac{1}{N} \sum_{k=0}^{N-1} m_k^2 |X[k]|^2 = \frac{1}{N} \sum_{m_k = 1} |X[k]|^2$. "
                    r"Writing this as $\|y\|_2^2 = \|x\|_2^2 - \frac{1}{N} \sum_{m_k = 0} |X[k]|^2$ subtracts a non-negative stopband energy term, proving $\|y\|_2^2 \leq \|x\|_2^2$ (non-expansive attenuation)."
                ),
                "why_needed": (
                    r"Energy non-expansiveness proves that $P$ has operator norm $\|P\|_2 \leq 1$, certifying stability and bounding output magnitudes for downstream rounding and channelizers."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Every muted bin removes a non-negative chunk of energy from the total pile, so the filtered wave can never walk out with more total energy than it walked in with!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Exact energy bookkeeping — clean, passive, and guaranteed stable.",
                    },
                ],
            },
        ],
    },
    "FM12-T3": {
        "deep_explanation": (
            r"Just as a forward real-to-complex FFT packs an even-length real signal into half the size, this theorem proves the exact mirror image for synthesis: given the masked half-spectrum $2\tilde{X}[0 \ldots M]$, we can synthesize the entire real filtered waveform $y[0 \ldots N - 1]$ using a SINGLE half-size $M$-point inverse FFT! "
            r"Forming the packed spectrum $U[k] = (2\tilde{X}[k] + \overline{2\tilde{X}[M - k]}) + i\overline{W_N^k}(2\tilde{X}[k] - \overline{2\tilde{X}[M - k]})$ ($0 \leq k < M$) reconstructs $4(E_y[k] + i O_y[k])$, whose unnormalized $M$-point inverse DFT returns $2N(y[2j] + i y[2j + 1])$ directly — placing even output samples in the real slot and odd output samples in the imaginary slot after scaling by $0.5/N$! "
            r"Finally, normwise radix-2 FFT error analysis bounds every sample's double-precision roundoff under $N \leq 8{,}192$ and $\|x\|_\infty \leq 10^4$ strictly below $10^{-8}$, which sits over seven orders of magnitude smaller than the $0.5 - 10^{-4}$ rounding safety margin and certifies bit-exact integer recovery."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "We already saw how to pack a real recording into a half-size carpool to go forward into frequency land — can you actually drive that exact same carpool in reverse to rebuild the filtered sound wave in half the time too?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Yes! You zip the masked half-spectrum right back into one compact half-size bundle, run a single half-size reverse transform, and when the cars roll back out the exit gate, every even-numbered output sample hops out the driver's door and every odd-numbered output sample hops out the passenger's door!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "No full-length complex array on the way in, and no full-length complex array on the way back out! Both halves of the bandpass filter run at half length, cutting memory and math straight in half across the entire round trip!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "And even after a full forward-mask-and-reverse trip across eight thousand samples, double-precision rounding error stays under one hundred-millionth — millions of times too tiny to nudge a single rounded integer off target!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the reverse packing formula twist with the opposite spin direction?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Going forward, the odd samples picked up a small forward phase twist to merge with the even samples. Coming home, you apply the exact opposite untwist so the odd samples separate cleanly back into the passenger seat!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Unscrewing the bolt in the exact opposite direction you tightened it — totally symmetric!",
                    },
                ],
            },
            {
                "question": "Why do we multiply by zero point five divided by the clip length at the very end?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Three tiny scale factors stack up neatly: our masked input was already doubled, packing the sum and difference doubled it again, and an unnormalized half-length reverse transform multiplies by half the clip length — four times half equals twice the clip length! So one single multiply by half-over-length cleans up all three at once!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "amused",
                        "text": "One final scale step at the exit instead of dividing inside every intermediate loop!",
                    },
                ],
            },
            {
                "question": "How close can a sample get to a true integer before rounding recovers it with one hundred percent certainty?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Here the problem guarantees every true filtered sample sits within a ten-thousandth of a whole number, so error would have to exceed almost one-half to jump to the wrong integer! Since our actual error stays below one hundred-millionth, we have roughly fifty million times of safety margin!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Fifty million times of safety cushion — every single sample snaps onto its exact whole number cleanly!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof inverts the radix-2 real-packing equations on the masked spectrum $\tilde{X}$ to express the $M$-point even and odd output transforms $E_y[k]$ and $O_y[k]$ explicitly from $2\tilde{X}[k]$ and $\overline{2\tilde{X}[M - k]}$. "
            r"Combining $4(E_y[k] + i O_y[k])$ gives $U[k]$, whose unnormalized $M$-point inverse DFT returns $4M(y[2j] + i y[2j + 1]) = 2N(y[2j] + i y[2j + 1])$, immediately yielding $y$ after multiplying by $0.5/N$. "
            r"Applying normwise radix-2 FFT stability bounds every pointwise error $|\hat{y}_n - y_n| < 10^{-8} \ll 0.5 - 10^{-4}$, certifying exact nearest-integer recovery."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Let $E_y$ and $O_y$ be the $M$-point DFTs of the real even and odd filtered subsequences $(y[2j])$ and $(y[2j + 1])$. "
                    r"Radix-2 decimation gives $\tilde{X}[k] = E_y[k] + W_N^k O_y[k]$ and $\tilde{X}[M + k] = E_y[k] - W_N^k O_y[k]$; since $\tilde{X}$ is Hermitian-symmetric and $N - (M - k) = M + k$, we have $\overline{\tilde{X}[M - k]} = \tilde{X}[M + k] = E_y[k] - W_N^k O_y[k]$."
                ),
                "why_needed": (
                    r"Relating $\overline{\tilde{X}[M - k]}$ directly to $E_y[k] - W_N^k O_y[k]$ lets us invert the radix-2 split using only the stored half-spectrum bins $0 \ldots M$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So the masked bin and its flipped partner across the halfway mark hold the exact sum and difference of the filtered even and odd groups?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right! Because the masked spectrum stayed mirror-symmetric, flipping across halfway gives us the minus sign we need without ever storing the upper half!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Adding and subtracting those two equations yields $E_y[k] = \frac{1}{2}(\tilde{X}[k] + \overline{\tilde{X}[M - k]})$ and $O_y[k] = \frac{1}{2}\overline{W_N^k}(\tilde{X}[k] - \overline{\tilde{X}[M - k]})$, since $\overline{W_N^k} W_N^k = 1$. "
                    r"Combining into the $M$-point DFT of the packed real output $y[2j] + i y[2j + 1]$ gives $E_y[k] + i O_y[k] = \frac{1}{4}\left((2\tilde{X}[k] + \overline{2\tilde{X}[M - k]}) + i\overline{W_N^k}(2\tilde{X}[k] - \overline{2\tilde{X}[M - k]})\right) = \frac{1}{4} U[k]$."
                ),
                "why_needed": (
                    r"This derives the exact half-size synthesis spectrum $U[k]$ directly from the scaled masked bins $2\tilde{X}[0 \ldots M]$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Add to recover the even piece, subtract and untwist to recover the odd piece, and pack them into real and imaginary slots — ready for one single half-size reverse transform!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And keeping the factor of four avoids dividing inside the loop before the inverse transform runs.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $U[k] = 4 \mathcal{F}_M(y[2j] + i y[2j + 1])[k]$, applying an unnormalized $M$-point inverse DFT ($\sum_{k=0}^{M-1} U[k] W_M^{-jk}$, which equals $M \mathcal{F}_M^{-1}(U)[j]$) outputs $4M(y[2j] + i y[2j + 1])$. "
                    r"Substituting $M = N/2$ gives $4(N/2) = 2N$, so multiplying both real and imaginary parts by $0.5 / N$ recovers the exact even samples $y[2j]$ and odd samples $y[2j + 1]$."
                ),
                "why_needed": (
                    r"Tracking the exact composite scale $4M = 2N$ prevents off-by-two amplitude bugs and collapses all normalizations into one final multiplication by $0.5 / N$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Out roll the even and odd samples sitting neatly side by side, just scaled up by twice the clip length — one quick divide by twice the length restores exact original amplitude!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Even samples from the real column, odd samples from the imaginary column — zipped cleanly back into the finished sound wave!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Normwise backward stability of radix-2 FFT/IFFT in IEEE-754 binary64 ($\varepsilon_{\mathrm{mach}} = 2^{-52}$) bounds total round-trip error by $\|\hat{y} - y\|_2 \leq c \varepsilon_{\mathrm{mach}} (\log_2 N) \|x\|_2$. "
                    r"For $N \leq 8{,}192$ ($\log_2 N \leq 13$) and $\|x\|_\infty \leq 10^4$, we have $\|x\|_2 \leq \sqrt{8192} \cdot 10^4 \approx 9.05 \times 10^5$, bounding every sample error $|\hat{y}_n - y_n| \leq \|\hat{y} - y\|_2 < 10^{-8} \ll 0.5 - 10^{-4}$ and certifying exact nearest-integer recovery."
                ),
                "why_needed": (
                    r"Because the output is rounded to integers, proving $|\hat{y}_n - y_n| < 10^{-8}$ guarantees that numerical noise can never push a single sample across a half-integer rounding boundary."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Worst-case error stays strictly under one hundred-millionth across every single sample — nowhere near the half-unit threshold where rounding could flip!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Half the transform size, zero timing lag, and exact whole-number recovery certified end to end.",
                    },
                ],
            },
        ],
    },
}
