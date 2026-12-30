"""Friendly everyday explanations, interactive Q&A, and step-by-step proof guides for all 10 Fourier & FFT Proof Pillars."""

from __future__ import annotations

FRIENDLY_FOURIER_PROOFS: dict[str, dict] = {
    "FPRF-ORTHO": {
        "deep_explanation": (
            "Almost every identity in Fourier analysis rests on one astonishing cancellation law: "
            "equally spaced roots of unity around the unit circle—or in the multiplicative group $\\mathbb{F}_p^\\times$—balance to **exact zero** "
            "whenever their step exponent $d = n - m$ is not a multiple of $N$, and stack constructively to $N$ when $d \\equiv 0 \\pmod{N}$. "
            "Plug that single Kronecker delta $\\sum_{k=0}^{N-1} \\omega^{kd} = N\\delta_{d \\equiv 0}$ into a double sum and watch seven flagship results collapse on sight: "
            "exact DFT inversion, discrete Parseval AC energy (`FE01-T1`), mean-removal DC invariance (`FE14-T1`), period-folded single-bin reduction (`FE18-T1`), "
            "DCT-II and DST-II matrix orthonormality (`FM20-T1`, `XM17-T1`, `FH11-T1`), and exact prime-field NTT inversion (`FM02-T1`)."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Samir, how can a Fourier transform take a messy audio clip, slice it into separate musical notes, and then put the exact original sound back together without losing a single crumb?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Picture four friends holding ropes tied to the same metal ring in the middle of a yard, spaced evenly north, east, south, and west. If everyone pulls outward at once, the ring sits dead still in the center because every pull cancels its opposite!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "That tug-of-war cancellation is the secret behind exact recovery! Whenever two mismatched notes interact, their pulls spread evenly around the circle and cancel down to zero, while a matching note pulls straight in the same direction and stands right up.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "Even better, the exact same balanced-circle cancellation works for whole-number modular arithmetic, cosine image blocks, and exact power metering — one clean balance law powering half the signal map.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do mismatched pulls around a circle always add up to exact zero?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Imagine walking in equal-length steps while turning the exact same angle at every corner until you loop back to your starting spot. Because you draw a perfectly balanced regular polygon and land right where you began, your net movement is zero.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Of course! Whether you walk around a square, a star, or a twelve-sided clock face, closing a symmetric loop puts you right back on your own doorstep.",
                    },
                ],
            },
            {
                "question": "What happens when the two frequencies actually match instead of canceling?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "When they match, the turning angle shrinks to zero! Instead of walking in a loop, every single step marches straight ahead in lockstep, stacking up to the full length of the signal.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "And dividing by that known signal length at the end scales the exact original sample right back to life with zero leftover cross-talk from any other note.",
                    },
                ],
            },
            {
                "question": "Does this same balance rule work without decimals or trigonometry?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "triumphant",
                        "text": "Yes! Inside clock-face modular arithmetic built around a special prime, you can find whole-number multipliers that spin through a closed cycle just like clock hands, canceling mismatched terms to exact zero with zero rounding.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "So the circle-balance trick does not even depend on smooth angles — it is pure symmetry!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "This proof pillar establishes the root-of-unity orthogonality relation ∑_{k=0}^{N−1} ω^{k(n−m)} = N·δ_{n,m}, "
            "valid both for complex roots ω = e^{−i2π/N} and for primitive N-th roots inside finite fields F_p. "
            "Using only the closed-form geometric series identity (1 − ζ)∑ ζ^k = 1 − ζ^N, it proves diagonal terms stack to N while every off-diagonal term cancels to exact zero, "
            "delivering exact DFT/IDFT inversion, Parseval's identity (FE01-T1), DC removal invariance (FE14-T1), period folding (FE18-T1), DCT/DST orthonormality (FM20-T1, XM17-T1, FH11-T1), and exact NTT inversion (FM02-T1)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "For any two indices n and m between 0 and N − 1, set the ratio ζ = ω^{n−m}. "
                    "Because ω is an N-th root of unity satisfying ω^N = 1, raising ζ to the N-th power immediately gives ζ^N = (ω^N)^{n−m} = 1^{n−m} = 1."
                ),
                "why_needed": (
                    "Collapsing the two-index exponent into a single base ζ turns the orthogonality inner product into a standard geometric series ∑_{k=0}^{N−1} ζ^k whose N-th power always closes back to 1."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So no matter which two positions we compare, repeating the step N times always lands us right back at the starting mark?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! Every full lap closes cleanly to one, which sets up the cancellation trap in the very next move.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "When n = m, the exponent difference n − m is zero, so ζ = ω^0 = 1. "
                    "Every one of the N terms in the sum equals 1^k = 1, producing the exact diagonal total N."
                ),
                "why_needed": (
                    "Separating n = m prevents dividing by zero (1 − ζ = 0) in the geometric series formula and identifies the exact scaling factor N needed to normalize the inverse transform."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "When both frequencies match, nobody turns at all — every person walks straight forward together and adds up to the full group size.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And knowing that exact total is why dividing by the sample count brings the original numbers right back!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "When n ≠ m, the gap satisfies 0 < |n − m| < N. Because ω is a primitive N-th root of exact multiplicative order N, no smaller positive power can equal 1, guaranteeing ζ ≠ 1. "
                    "Multiplying the sum by the nonzero factor (1 − ζ) telescopes cleanly to 1 − ζ^N = 1 − 1 = 0, forcing the entire sum to equal exact zero."
                ),
                "why_needed": (
                    "Primitivity of ω (order exactly N, not a smaller divisor) is indispensable here: if ω had smaller order, some off-diagonal ζ would accidentally equal 1 and create false nonzero cross-talk instead of canceling."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Think of that balanced tug-of-war ring: as long as the ropes actually point in different directions around the circle, the net tug cancels completely to zero.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And requiring a truly full-cycle root makes sure none of those mismatched ropes accidentally line up and pull the same way.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Writing the orthogonality result in matrix form gives (F_N* F_N)_{m,n} = (1/N) ∑_{k=0}^{N−1} ω^{k(n−m)} = δ_{n,m}, proving F_N* F_N = I_N over the complex numbers. "
                    "In a finite field F_p where N is invertible modulo p, replacing 1/N by N^{−1} mod p and conjugation by ω^{−1} proves exact lossless NTT inversion."
                ),
                "why_needed": (
                    "Converting the scalar sum into a matrix identity proves that every Fourier and NTT transform is strictly invertible with an explicit one-line inverse formula rather than needing expensive matrix elimination."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Put all those zeros and ones into a grid and you get a spotless diagonal — meaning running the transform backward undoes the forward pass down to the last bit.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Same exact proof for smooth sound waves and whole-number modular arithmetic — that is seriously tidy!",
                    },
                ],
            },
        ],
    },
    "FPRF-BUTTERFLY": {
        "deep_explanation": (
            "Why does the Fast Fourier Transform run in $O(N \\log N)$ instead of $O(N^2)$? "
            "Because the $N$-th roots of unity satisfy two twin symmetries: **halving** ($W_N^{2r} = W_{N/2}^r$) and **negation** ($W_N^{k + N/2} = -W_N^k$). "
            "Separating even and odd samples computes both halves $X[k]$ and $X[k + N/2]$ from a single twiddle multiply $W_N^k O[k]$ plus one addition and one subtraction! "
            "Recursively applying that parity split routes sample $x_{\\mathrm{rev}_m(i)}$ to leaf $i$ (`FE02-T2`), enabling contiguous in-place radix-2 stages (`FE10-T1`, `FE10-T2`), "
            "radix-4 quarter-turn NTT passes (`FM02-T2`), bit-reversal-free DIF/DIT pairing (`XM18-T2`), Kronecker radix-4 FWHT (`FM08-T3`), AAN 8-point DCT butterflies (`FH11-T2`), and Yates subset butterflies (`FH14-T2`)."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Everyone calls the Fast Fourier Transform one of the most important algorithms ever invented, yet it computes the exact same numbers as the slow version. Where does all that massive speedup come from?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Imagine tallying receipts for a thousand customers by starting over from scratch for every single question, versus splitting the stack into even-numbered and odd-numbered tickets and reusing the same subtotals twice!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "That reuse is called a butterfly step: once you spin the odd subtotal into place, adding it gives you one frequency answer and simply subtracting the exact same piece gives you the partner answer halfway across the spectrum for free.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Repeat that even-odd split down to single samples and a neat shuffle puts every pair right next to its neighbor in memory, turning a million slow multiplications into just a few thousand crisp passes.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why is the core combine step called a butterfly?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Draw two numbers entering on the left and two outputs leaving on the right, with crisscrossing arrows where the top adds them and the bottom subtracts them. Those crossed lines look just like a pair of butterfly wings!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Oh, I can picture that immediately — two inputs swooping together and fanning back out as a sum and a difference.",
                    },
                ],
            },
            {
                "question": "Why do iterative fast transforms shuffle the data into bit-reversed order first?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Every time you split a deck into even cards on the left and odd cards on the right, the card's final slot is decided by reading its original ticket number backward. Doing that one quick swap pass up front lets every later stage pair up neighbors right in place!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Zero extra scratch arrays and clean sequential sweeps through memory — modern processors love that layout.",
                    },
                ],
            },
            {
                "question": "Does the butterfly trick only work on standard complex Fourier transforms?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "excited",
                        "text": "Not at all! The exact same divide-and-combine butterfly pattern accelerates modular whole-number transforms, four-way passes, cosine image blocks, exclusive-or transforms, and even subset counting!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "One single splitting blueprint driving fast algorithms across audio, images, and discrete logic alike.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "The Danielson–Lanczos butterfly factorization proves that an N-point transform (N = 2^m) splits cleanly into two half-size (N/2)-point transforms on even and odd indices whose outputs combine via X[k] = E[k] + W_N^k O[k] and X[k + N/2] = E[k] − W_N^k O[k]. "
            "By induction over m = log₂ N stages, every stage executes N/2 disjoint in-place butterflies after bit-reversing the input (FE02-T2, FE10-T1, FE10-T2), "
            "generalizing directly to radix-4 NTT (FM02-T2), bit-reversal-free DIF/DIT pairing (XM18-T2), radix-4 Walsh–Hadamard (FM08-T3), 5-multiply AAN DCT (FH11-T2), and Yates subset butterflies (FH14-T2)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Split the N-term DFT summation into its N/2 even indices n = 2r and its N/2 odd indices n = 2r + 1. "
                    "Factoring the shared odd offset W_N^k out of the second sum writes X[k] = ∑_{r=0}^{N/2−1} x_{2r} W_N^{2rk} + W_N^k ∑_{r=0}^{N/2−1} x_{2r+1} W_N^{2rk}."
                ),
                "why_needed": (
                    "Separating even and odd samples decouples the N-point problem into two structurally identical half-size sums without dropping or approximating any terms."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So step one is literally just sorting the guest list into even-numbered seats and odd-numbered seats?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yep! And pulling one shared rotation factor out in front of the odd group makes both halves look identical inside.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Use the halving identity W_N^{2rk} = e^{−i2π(2rk)/N} = e^{−i2πrk/(N/2)} = W_{N/2}^{rk} (which holds identically for finite-field primitive roots too). "
                    "This reveals that the even sum E[k] and odd sum O[k] are genuine (N/2)-point DFTs, which are automatically (N/2)-periodic: E[k + N/2] = E[k] and O[k + N/2] = O[k]."
                ),
                "why_needed": (
                    "Periodicity of E[k] and O[k] is what lets us reuse the exact same half-size outputs for both the lower half k and the upper half k + N/2 of the spectrum."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Because doubling the step size around the circle simply walks a half-sized clock face, each smaller group repeats itself cleanly on the back half!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That repetition means you never have to compute the back half from scratch.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Evaluate the formula at frequency k + N/2: E and O repeat unchanged, while the twiddle factor flips sign because W_N^{N/2} = −1, giving W_N^{k+N/2} = −W_N^k. "
                    "Therefore X[k] = E[k] + t and X[k + N/2] = E[k] − t share the single product t = W_N^k O[k], updating both slots in place with one butterfly."
                ),
                "why_needed": (
                    "The half-turn sign flip W_N^{N/2} = −1 is the exact algebraic miracle that cuts multiplications in half at every single recursion level."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Go halfway around a clock and your arrow points dead opposite — so instead of multiplying again, you just subtract the piece you already computed!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Two final frequency bins unlocked from a single multiplication — no wonder this saves so much work!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Apply the even/odd split recursively m = log₂ N times down to trivial 1-point transforms, placing each input x_{rev_m(i)} at leaf i via bit reversal P_m. "
                    "Summing N/2 disjoint butterflies across m stages totals exactly (N/2) log₂ N complex multiplications (or half as many passes when two stages fuse into radix-4 butterflies using W_4 = −i or j_NTT)."
                ),
                "why_needed": (
                    "Inducting across all log₂ N stages closes the recurrence T(N) = 2T(N/2) + Θ(N) to Θ(N log N) and justifies iterative in-place hardware schedules without recursion overhead."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Stack those half-splits all the way down to individual samples, do one bit-reversal shuffle at the start, and every stage sweeps straight across memory in place.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "From a million sluggish multiplications down to a few thousand neat sweeps — pure algorithmic craftsmanship!",
                    },
                ],
            },
        ],
    },
    "FPRF-CONV": {
        "deep_explanation": (
            "Convolution—sliding one reversed signal or polynomial across another—is the workhorse of signal processing and computer algebra, "
            "yet direct evaluation costs $\\Theta(L_1 L_2)$ operations. "
            "In the frequency domain, modular index shifts turn into pure multiplicative factors $\\omega^{kj}$, separating the coupled double sum into two independent transforms multiplied bin by bin! "
            "Because finite-length DFTs operate on $\\mathbb{Z}_M$, tail indices $n \\ge M$ wrap onto $n - M$ (`FE06-T1`); zero-padding past $L_1 + L_2 - 1$ opens an alias-free runway that powers "
            "FIR/polynomial rings (`FE09-T1`), Wiener–Khinchin autocorrelation (`FE16-T2`, `FM16-T1`), two-FFT complex squaring (`FM01-T1`, `FM06-T1`), "
            "Hann 3-point spectral stencils (`FM03-T1`), wildcard string matching (`FM14-T2`), 2D image registration (`FH02-T2`), circular DNA alignment (`FH09-T1`), and base-100 big-integer multiplication (`FH17-T1`)."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Why do people multiply giant numbers, match DNA strands, and blur photos by jumping into frequencies first instead of just sliding one list across the other directly?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Imagine two long conveyor belts of dominoes sliding past each other so every piece on belt A bumps every piece on belt B — that takes forever! Stepping into the frequency world untangles the entire slide into simple side-by-side pairs that multiply in one quick pass.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "urgent",
                "text": "There is just one famous catch! Fast transforms naturally run on a circular turntable, so if your conveyor belt is too short, the tail spills off the end and crashes back onto the front.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Adding enough empty zero spaces at the end acts like an extra runway buffer so nothing ever wraps around — turning fast circular blending into spotless linear multiplication across ten different papers!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does jumping to frequencies untangle a sliding blend?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "In the time view, every output spot mixes together dozens of shifted copies of the input. Pure waves behave way simpler: shifting a pure wave never changes its pitch, only nudges its phase, so every frequency stays in its own private lane!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Aha! Since the lanes never cross each other, you just multiply matching lanes one by one and hop right back!",
                    },
                ],
            },
            {
                "question": "How many empty zeros do we need to stop tail wrap-around?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "If one strip has length A and the second has length B, their full straight-line blend stretches to A plus B minus one slots. Give the circular table at least that many total slots, and the tail lands safely in empty padding instead of colliding with the start.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Not even one slot shorter, or the last value sneaks around the circle and bumps the first slot!",
                    },
                ],
            },
            {
                "question": "Wait — how does sliding signals help with wildcards in text or rotating DNA?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "excited",
                        "text": "Turn each letter or DNA base into a row of ones and zeros, flip the pattern backward, and sliding it across the text literally counts how many letters line up at every single shift simultaneously!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "One fast transform scores a hundred thousand candidate alignments in milliseconds instead of checking them one offset at a time.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "The Convolution–Multiplication Duality theorem proves that the M-point DFT (or NTT) maps cyclic convolution (a *_M b)[n] = ∑ a[j] b[(n−j) mod M] directly to pointwise spectral multiplication A[k]·B[k]. "
            "Combining this algebraic diagonalization with exact support-length analysis shows that cyclic convolution equals exact linear convolution for all inputs if and only if the transform length satisfies M ≥ L₁ + L₂ − 1 (FE06-T1), "
            "powering polynomial/FIR filtering (FE09-T1, FM01-T1), Wiener–Khinchin correlation (FE16-T2, FM16-T1, FM06-T1), Hann spectral stencils (FM03-T1), wildcard matching (FM14-T2), 2D registration (FH02-T2), and DNA rotation scoring (FH09-T1)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Start from the definition of the k-th DFT bin of the cyclic convolution c = a *_M b: "
                    "C[k] = ∑_{n=0}^{M−1} (∑_{j=0}^{M−1} a[j] b[(n − j) mod M]) W_M^{kn}."
                ),
                "why_needed": (
                    "Writing out the nested finite sum explicitly exposes the coupled index (n − j) mod M that we need to decouple in the next step."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Right now the two lists are tangled together because every spot depends on the gap between positions?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly — they are locked in a double loop, and our goal is to separate them into two clean, independent pieces.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Swap the finite sums over n and j, then re-index the inner sum by r = (n − j) mod M. "
                    "As n sweeps once around Z_M for fixed j, r also sweeps every value 0, ..., M − 1 exactly once, and M-periodicity of W_M splits W_M^{kn} = W_M^{kj} W_M^{kr}."
                ),
                "why_needed": (
                    "Periodicity of the root of unity W_M^{k(j+r)} = W_M^{kj} W_M^{kr} is the exact algebraic hinge that untangles the shift (n − j) mod M into a clean product."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Because stepping around a full circle never misses a slot, shifting the index lets you split the wave factor cleanly into one piece for the first list and one piece for the second!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "That split breaks the knot right down the middle!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Pull a[j] W_M^{kj} out of the r-sum to factor the double sum into (∑_{j=0}^{M−1} a[j] W_M^{kj})(∑_{r=0}^{M−1} b[r] W_M^{kr}) = A[k] · B[k]. "
                    "Applying the exact inverse transform (FPRF-ORTHO) to the pointwise product A[k] B[k] recovers a *_M b in O(M log M) time."
                ),
                "why_needed": (
                    "This completes the cyclic convolution theorem, proving that three fast transforms plus M pointwise products compute the exact same result as M² direct multiply-adds."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Now each list finishes its own transform separately, you multiply matching frequency bins straight across, and hop right back to the answer.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "All that slow sliding work just vanished into a single straight-line multiply pass!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "For finite-support sequences of lengths L₁ and L₂, the true linear convolution can be nonzero up to index L₁ + L₂ − 2, while cyclic convolution adds any tail at n + M back onto slot n. "
                    "Thus wrap-around aliases vanish for every possible input if and only if M > L₁ + L₂ − 2, i.e., M ≥ L₁ + L₂ − 1 (typically rounded up to the next power of two)."
                ),
                "why_needed": (
                    "Without padding to at least L₁ + L₂ − 1, circular FFT multiplication silently corrupts leading output slots with folded-over tail energy."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Padding with zeros up to the combined length minus one gives the tail its own private landing strip so it never loops back and clobbers the beginning.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Exact circular speed with zero wrap-around surprises — now I see why zero-padding shows up everywhere!",
                    },
                ],
            },
        ],
    },
    "FPRF-HERMITIAN": {
        "deep_explanation": (
            "Real-world measurements—audio waveforms, power-grid voltages, seismic traces, DNA indicators, grayscale images—have zero imaginary part, "
            "so feeding them into a full complex $N$-point FFT wastes half its bandwidth! "
            "Hermitian conjugate symmetry (`FE11-T1`, `FE11-T2`) locks the upper spectrum to the conjugate mirror of the lower spectrum, leaving exactly $N$ real degrees of freedom. "
            "Two algebraic packing tricks exploit that exact symmetry to slice FLOP counts in half across eleven papers: "
            "**dual-real packing** ($z = a + ib$) transforms two signals in one FFT for 2D registration (`FH02-T3`), spectral deconvolution (`FH07-T2`), DNA rotation (`FH09-L1`), and half-sample delay (`XH17-T2`); "
            "while **half-size even/odd packing** ($u_j = x_{2j} + i x_{2j+1}$) runs a single $(N/2)$-point complex FFT/IRFFT for carrier search (`FE14-T2`), Hann windowing (`FM03-L1`), STFT (`FM09-T1`), bandpass filtering (`FM12-T3`), and real cepstra (`FH15-T3`)."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — if an audio recording or a black-and-white photograph only contains ordinary real numbers, why do standard fast transforms treat every sample as a two-part pair and double the work?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Great catch! When you feed plain real measurements into a full two-part transform, the back half of the spectrum turns out to be an exact mirror twin of the front half, just flipped upside down on the side channel.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And engineers refuse to waste half a truckload of empty cargo space! Either you ride two separate real signals together in one transform, or you fold one signal's even and odd samples together and run a transform half the size!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Using mirror symmetry to unpack them afterward recovers every single value with zero loss — cutting memory and compute cleanly in half across everything from satellite telemetry to 2D photo alignment.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does a real signal always create a mirror-image spectrum?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Think of two clock hands spinning at the same speed in opposite directions, one clockwise and one counterclockwise. Their sideways motions cancel out completely, leaving a pure up-and-down real motion — so real waves always come in matched opposite-spinning pairs!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "So keeping both mirror twins around is like mailing both halves of a folded paper snowflake when one half tells you the whole shape!",
                    },
                ],
            },
            {
                "question": "How can you separate two different real signals after packing them together?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Put signal A in the front seat and signal B in the side seat, run one transform, then compare each bin with its mirror twin. Adding the bin and its flipped twin cancels B completely to hand you A, while subtracting cancels A to hand you B!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Two transforms for the price of one, and all it takes is a couple of quick additions and subtractions at the finish!",
                    },
                ],
            },
            {
                "question": "What about folding a single real signal into a half-size transform?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "You tuck the even samples into the front seat and the odd samples into the side seat of a half-length array. Unpack them with that exact same mirror trick, do one final butterfly combine, and you get the complete spectrum in half the time.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "And running the trick in reverse builds filtered real audio or echo cepstra back out in a single half-size inverse pass too.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Hermitian conjugate symmetry proves that a length-N sequence x is strictly real-valued if and only if its DFT obeys X[(N − k) mod N] = conj(X[k]) for all k, forcing DC and Nyquist bins to be real and conserving exactly N real degrees of freedom (FE11-T1, FE11-T2). "
            "Combining linearity with this mirror identity isolates two packed real spectra from a single complex FFT Z = F(a + ib), "
            "and packing even/odd samples into length N/2 halves both forward real FFTs and inverse real IFFTs across FE14-T2, FM03-L1, FM09-T1, FM12-T3, FH02-T3, FH07-T2, FH09-L1, FH15-T3, and XH17-T2."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Take the complex conjugate of X[k] = ∑_{n=0}^{N−1} x_n W_N^{kn} assuming x_n is real (conj(x_n) = x_n). "
                    "Because conj(W_N^{kn}) = W_N^{−kn} = W_N^{(N−k)n}, we get conj(X[k]) = X[(N − k) mod N]; running the exact same conjugation on the inverse DFT proves the converse."
                ),
                "why_needed": (
                    "Establishing both directions (if and only if) guarantees both that real inputs always yield mirror spectra and that maintaining mirror symmetry during filtering (like bandpass masking in FM12) guarantees strictly real output."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So real numbers in automatically give a mirrored spectrum out — and keeping the mirror intact guarantees real numbers come back out?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Both ways, guaranteed! Break the mirror symmetry when editing frequencies and unwanted imaginary ghosts sneak right back into your audio.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Plug k = 0 into the symmetry law to get X[0] = conj(X[0]), forcing the DC bin to be strictly real; when N is even, k = N/2 similarly satisfies X[N/2] = conj(X[N/2]). "
                    "Counting real numbers gives 2 real endpoints plus (N/2 − 1) complex conjugate pairs (2 real numbers each) = N total real degrees of freedom (and 1 + 2·(N−1)/2 = N for odd N)."
                ),
                "why_needed": (
                    "Verifying exact dimension conservation explains why the unique half-spectrum length H = floor(N/2) + 1 loses zero information and never creates extra hidden parameters."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Count up all the independent numbers before and after the transform: N plain measurements in, exactly N independent pieces out — nothing created, nothing lost.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And since the two endpoints have zero side channel, you only ever need to store or transmit the first half plus one bin.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Pack two real signals a and b into z = a + ib so linearity yields Z[k] = A[k] + iB[k]. "
                    "Taking the conjugate at mirror bin N − k and applying Hermitian symmetry of A and B gives conj(Z[N − k]) = conj(A[N − k]) − i·conj(B[N − k]) = A[k] − iB[k], so adding yields 2A[k] and subtracting yields 2iB[k]."
                ),
                "why_needed": (
                    "Without Hermitian symmetry of A and B individually, conj(Z[N − k]) would not relate back to A[k] and B[k], making it impossible to unmix two real signals packed into one complex array."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Look at how cleanly the two signals separate: one formula adds the mirror twins to erase B, and the other subtracts them to erase A!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No extra transform needed — just one fast pass and two quick lines of arithmetic to split the passengers at the door!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "For a single even-length real signal x of length N = 2M, pack even and odd samples as u_j = x_{2j} + ix_{2j+1} of length M and compute one M-point FFT U. "
                    "Step 3 extracts E[k] and O[k] from U[k] and conj(U[M − k]), and one radix-2 butterfly X[k] = E[k] + W_N^k O[k] recovers the entire half-spectrum X[0..M] using half the butterflies."
                ),
                "why_needed": (
                    "Combining dual-real unpacking with one Danielson–Lanczos butterfly stage turns any complex FFT routine into an optimal half-size real FFT (and its exact inverse IRFFT) with zero loss of accuracy."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Pack the evens and odds into a half-size array, unpack them with the mirror trick, and snap them together with one last butterfly — half the work, identical exact answer!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No wonder almost every real-world audio and imaging paper in this collection leans right on this trick.",
                    },
                ],
            },
        ],
    },
    "FPRF-PARSEVAL": {
        "deep_explanation": (
            "Knowing a formula holds over $\\mathbb{C}$ is only half the battle—real IEEE DSP pipelines run in finite 53-bit `binary64` or 64-bit integer hardware! "
            "Parseval's theorem (`FE01-T1`, `FE01-T2`) says the DFT preserves Euclidean energy rigidly: noise injected in the frequency domain cannot blow up uncontrollably upon inversion (`FM12-T2`, `XE18-T1`). "
            "Coupling Parseval with Cauchy–Schwarz and Schatzman's $\\ell_2$ FFT backward-error bound delivers hard numerical certificates: "
            "proving two-FFT squaring stays within $3.27 \\times 10^{-4}$ of exact integers (`FM01-T2`) and deconvolution within $10^{-3}$ (`FH07-C1`), "
            "while exposing exact dynamic-range thresholds past $2^{53}$ where `binary64` fails silently (`XE17-T3`, `XE18-T2`) and motivating carry-free 64-bit / base-$2^{36}$ Kronecker packing (`FE09-T2`, `FM01-T3`, `FM16-L1`)."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "skeptical",
                "text": "Hold on — if a fast Fourier transform uses rounded computer decimals under the hood, how can engineers trust it to round back to the exact right whole number every single time?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Think of a rigid steel measuring frame that rotates a shape without ever stretching or squishing it! Energy conservation guarantees that tiny rounding dust picked up along the way can never blow up into a snowstorm when you flip back.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "urgent",
                "text": "And we do not guess — we calculate the strict worst-case rounding dust! When that bound stays way below half a unit, rounding to the nearest whole number is mathematically infallible; and when numbers grow past standard decimal precision, we catch the danger early!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "Whenever standard decimals run out of fine tick marks, exact wide whole numbers or carry-free limb packing step right in so silent precision drift never ruins a measurement.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does preserving total energy stop rounding errors from exploding?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Picture pouring water between two identical pitchers: rotating a rigid container cannot magically multiply the splashes. Because the transform preserves total energy rigidly, tiny rounding nudges stay tiny all the way back to the finish line.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "So instead of magnifying dust like a funhouse mirror, the transform holds its shape like a flat piece of glass!",
                    },
                ],
            },
            {
                "question": "What is the magic cutoff for trusting rounded decimal results on whole-number data?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Half a unit! If you prove the worst possible rounding smudge is less than one thousandth of a unit — hundreds of times smaller than one half — then rounding to the nearest whole number snaps onto the exact right integer every single time.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "On the other hand, once totals climb past nine quadrillion, standard computer decimals stop marking odd numbers altogether, so no rounding trick can save them.",
                    },
                ],
            },
            {
                "question": "How does Kronecker packing avoid floating-point decimals completely?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "You space all your list entries far apart inside one giant whole number with wide empty lanes between them, multiply once with exact whole-number arithmetic, and slice each lane right back out with zero carries spilling over!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "Wide lanes keep every product quarantined in its own neat compartment — zero decimals, zero drift!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "This proof pillar pairs unitary Parseval energy conservation (||X||₂² = N||x||₂²) with Cauchy–Schwarz and Schatzman's l₂ FFT roundoff bound to certify numerical exactness across floating-point and integer DSP pipelines. "
            "It proves L² non-expansiveness of spectral filtering (FM12-T2), exact integer recovery via rounding when max error sits far below 0.5 (FM01-T2, FH07-C1), exact variance and Gaussian-norm energy duality (FE01-T2, XE18-T1), "
            "and sharp dynamic-range bounds proving when binary64 fails past 2⁵³ (XE17-T3, XE18-T2) and when carry-free Kronecker integer packing guarantees exactness (FE09-T2, FM01-T3, FM16-L1)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Because F_N* F_N = I_N (FPRF-ORTHO), multiplying by the unitary DFT preserves Euclidean inner products and norms exactly: "
                    "∑_{k=0}^{N−1} |X[k]|² = N ∑_{n=0}^{N−1} |x_n|² (Parseval's theorem), so no energy is created or lost across domains."
                ),
                "why_needed": (
                    "Norm preservation ensures that spectral projections never amplify signal energy and that l₂ roundoff errors incurred in the frequency domain translate rigidly without hidden amplification."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So whether we measure the signal's strength in time or in frequency, the total energy gauge reads the exact same value?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Down to the last drop — it is a rigid rotation of energy, never a stretch or distortion.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Let ΔC = C_hat − C be any spectral perturbation before the inverse DFT. "
                    "By the triangle inequality and Cauchy–Schwarz, every individual time-domain sample error obeys |Δc_n| ≤ (1/N) ∑_k |ΔC[k]| ≤ (1/√N) ||ΔC||₂."
                ),
                "why_needed": (
                    "This bridge converts an average l₂ spectral error bound into a worst-case pointwise l_∞ guarantee on every single output entry c_n."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Knowing the total error budget across all bins lets us put a hard ceiling on the single worst individual output slot.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Not just accurate on average — guaranteed accurate on every single number in the array!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Substitute Schatzman's radix-2 backward error bound ||ΔX||₂ ≤ c · u · √(log₂ N) · ||X||₂ (with IEEE-754 binary64 machine epsilon u = 2^{−53}) into Step 2. "
                    "Whenever input magnitudes and condition numbers (such as |H[k]| > 0.5 in FH07-C1) keep max_n |c_hat_n − c_n| ≪ 0.5, rounding to the nearest integer is provably exact."
                ),
                "why_needed": (
                    "Floating-point FFTs always carry nonzero roundoff; proving the worst-case error stays strictly below 0.5 turns an approximate decimal algorithm into a mathematically exact integer solver."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "As long as the worst-case wobble stays well under half a step from the true whole number, snapping to the nearest integer cannot ever miss.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "That turns a decimal shortcut into a hundred-percent certified exact answer!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Conversely, when true integer outputs exceed 2⁵³ ≈ 9.0 × 10¹⁵ (as in XE17-T3 and XE18-T2), binary64 loses unit resolution and fails silently. "
                    "In those regimes, bounding max |c_n| < B/2 via the triangle inequality certifies exact 64/128-bit integer arithmetic or carry-free extraction from base-B Kronecker big-integer packing."
                ),
                "why_needed": (
                    "Knowing exactly where binary64 breaks protects against silent rounding bugs and quantifies the exact limb width B needed for zero-error integer packing."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "And when numbers get too massive for standard decimals to tell neighbors apart, our exact size limits tell us the exact lane width for zero-error integer packing.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Either way, you know the exact truth before you ever run a single line of code.",
                    },
                ],
            },
        ],
    },
    "FPRF-NTT": {
        "deep_explanation": (
            "What if your convolution coefficients are exact integers and you refuse to accept even $10^{-16}$ of floating-point drift? "
            "Replace the complex circle $\\mathbb{C}$ with a **Proth prime field** $\\mathbb{F}_p$ whose multiplicative group $\\mathbb{F}_p^\\times$ is cyclic of order $p - 1 = c \\cdot 2^k$! "
            "Proth's criterion and prime-divisor order checks certify $p = 998{,}244{,}353$ with primitive root $g = 3$ (`FM02-L1`), supplying exact $2^m$-th roots up to $N = 2^{23}$. "
            "Because the $N$ powers $1, \\omega, \\ldots, \\omega^{N-1}$ are pairwise distinct roots of $x^N - 1$, the ideals $(x - \\omega^j)$ are pairwise coprime and the **Chinese Remainder Theorem** (`XM18-T1`) proves that evaluating a polynomial at all $\\omega^j$ turns cyclic polynomial multiplication modulo $x^N - 1$ into exact coordinatewise multiplication in $\\mathbb{F}_p^N$—anchoring wildcard NTT matching (`FM14-T2`), base-100 big-integer multiplication (`FH17-T1`), and causal CDQ accumulation (`FH19-T1`)."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "I keep seeing the bizarrely specific prime number nine hundred ninety-eight million, two hundred forty-four thousand, three hundred fifty-three show up in fast multiplication. Why that exact prime?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Because subtract one from that prime and you can divide it cleanly in half twenty-three times in a row! That makes its clock-face arithmetic act just like a giant circular dial that splits into clean powers of two for fast butterflies.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "Instead of using decimals, sines, and cosines that slowly accumulate rounding fuzz, the Number Theoretic Transform runs purely on whole-number remainders modulo that prime — so every single output digit is exact down to zero error!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "Even deeper, evaluating a polynomial at all those special clock-face steps acts like breaking one giant remainder puzzle into independent tiny pieces via the Chinese Remainder Theorem, letting you multiply giant numbers and match patterns with pure exact arithmetic.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does a normal prime like one billion and seven not work for fast transforms?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "focused",
                        "text": "Subtract one from one billion and seven and you can only divide by two once before hitting an odd number! Without lots of factors of two, you cannot build power-of-two butterfly stages inside that prime's clock face.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Aha — you need a prime whose clock face has twenty-plus clean halvings built right into its gears!",
                    },
                ],
            },
            {
                "question": "What role does the small generator number three play?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Multiplying by three over and over visits every single nonzero number on the giant prime clock face before returning to one. Raising three to the right power immediately hands you an exact step size for any power-of-two butterfly length you need.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Including an exact whole-number quarter-turn multiplier whose square equals minus one modulo the prime — letting four-way butterflies run without any complex numbers at all!",
                    },
                ],
            },
            {
                "question": "How do you guarantee the remainder arithmetic does not wrap your true integer answer?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "You check the biggest value any final slot can possibly reach — for example, packing two decimal digits per slot keeps big-number products under two hundred million, comfortably below our nearly-one-billion prime ceiling!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "Stay strictly under the prime ceiling and the clock never wraps around, so the modular answer IS the exact everyday answer!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "This proof pillar constructs the algebraic foundation of the Number Theoretic Transform (NTT) inside a Proth prime field F_p (p = c·2^k + 1, notably 998,244,353 = 119·2²³ + 1 with primitive root g = 3). "
            "Certifying primality and generator order (FM02-L1) supplies exact primitive N-th roots ω for every N = 2^m ≤ 2^k, splitting x^N − 1 completely into distinct linear factors so the Chinese Remainder Theorem makes the length-N NTT a ring isomorphism F_p[x]/(x^N − 1) ≅ F_p^N (XM18-T1), "
            "powering exact wildcard matching (FM14-T2), base-100 big-integer products (FH17-T1), and causal CDQ accumulation (FH19-T1)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Verify that p = c·2^k + 1 is prime (e.g. via Proth's test) and confirm g^{(p−1)/q} ≢ 1 (mod p) for every distinct prime factor q dividing p − 1 (for 998,244,353 − 1 = 2²³ · 7 · 17, only q ∈ {2, 7, 17} need checking). "
                    "This proves from first principles that g = 3 generates the entire cyclic multiplicative group F_p^× of order p − 1."
                ),
                "why_needed": (
                    "If p were composite, F_p would contain zero divisors and break division by N; if g were not a full primitive root, powers of g might fail to produce exact order-2^m roots."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So checking just three prime divisors proves that multiplying by three visits every single nonzero spot on a billion-slot clock?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yep! If it never hits one early on any major checkpoint, it has to walk the full grand loop.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "For any power-of-two length N = 2^m ≤ 2^k, define ω = g^{(p−1)/N} mod p. "
                    "Then ω^N ≡ g^{p−1} ≡ 1 (mod p), while ω^{N/2} ≡ g^{(p−1)/2} ≡ −1 ≢ 1 (mod p), proving ω has exact multiplicative order N and all N powers 1, ω, ..., ω^{N−1} are pairwise distinct."
                ),
                "why_needed": (
                    "Exact order N guarantees both root-of-unity orthogonality (FPRF-ORTHO) and the half-turn sign flip ω^{N/2} = −1 required for Cooley–Tukey butterflies inside F_p."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Landing squarely on minus one at the halfway point is the exact finite-field mirror of turning halfway around a circle!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That single minus-one checkpoint unlocks every fast butterfly trick inside pure whole-number math.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Because each of the N distinct field elements ω^j satisfies (ω^j)^N = 1, the degree-N polynomial x^N − 1 splits completely into distinct monic linear factors: "
                    "x^N − 1 = ∏_{j=0}^{N−1} (x − ω^j) over F_p[x], making the ideals (x − ω^j) pairwise coprime."
                ),
                "why_needed": (
                    "Complete splitting into distinct linear factors is the exact prerequisite for applying the Chinese Remainder Theorem to the quotient ring F_p[x]/(x^N − 1)."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Every single root slices off its own clean linear factor with zero repeats and zero leftovers.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No stubborn tangled chunks left behind — everything splits neatly down to single points!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "By the Chinese Remainder Theorem, reducing a polynomial A(x) modulo each (x − ω^j) (which equals evaluating A(ω^j)) gives a ring isomorphism F_p[x]/(x^N − 1) ≅ F_p^N. "
                    "Hence cyclic polynomial multiplication corresponds identically to coordinatewise multiplication in F_p^N, and whenever exact integer answers stay strictly below p, the modular result recovers the exact integer convolution with zero rounding error."
                ),
                "why_needed": (
                    "The ring isomorphism explains why NTT multiplication preserves both addition and cyclic multiplication identically—and tells us the exact ceiling p required for wrap-free integer recovery."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Evaluating at those special points breaks one hard polynomial multiplication into N independent tiny remainders, then snaps them right back together!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Fast as a butterfly, exact down to the last integer — zero rounding fuzz allowed!",
                    },
                ],
            },
        ],
    },
    "FPRF-CHIRP": {
        "deep_explanation": (
            "Cooley–Tukey butterflies need $N$ to factor into small radices—so what happens when $N = 9{,}973$ is a large prime or a cycle-locked hardware frame? "
            "Leo Bluestein noticed a single high-school algebra gem: replace the product $kn$ in the Fourier exponent with $\\frac{1}{2}(k^2 + n^2 - (k - n)^2)$! "
            "Instantly the $n^2$ term attaches to the input $x_n$, the $k^2$ term factors outside the sum, and the remaining $(k - n)^2$ term depends **only on the difference $k - n$**—meaning the arbitrary-length DFT has transformed into a **linear convolution**! "
            "Evaluating that convolution with a standard power-of-two FFT gives universal $O(N \\log N)$ speed across prime-length spectrum analysis (`FH01-T1`, `FH01-L1`), "
            "dominant non-DC carrier detection (`FE14-T3`), and arbitrary-length Makhoul DCT-II / DST-II transforms (`FM20-T2`, `XM17-T2`)."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "skeptical",
                "text": "Wait a second — if fast Fourier butterflies need your signal length to split cleanly into halves over and over, are you completely stuck with the slow method whenever your length is an awkward prime number?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "You would think so, right? A big prime like nine thousand nine hundred seventy-three cannot even be divided by two! Yet Leo Bluestein pulled off a gorgeous algebra sleight of hand that turns ANY prime length into a sliding blend.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "By twisting your input with a rising-pitch sweep — a chirp — and sliding it past a matching chirp wave, you can pad that blend up to any friendly power-of-two size and feed it right into a regular fast butterfly transform!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "One final untwist at the end hands you the exact prime-length spectrum with zero leakage, letting audio frames, radio astronomy, and arbitrary-length cosine transforms all run at top speed!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why can you not just add zeros to a prime-length signal and run a regular fast transform?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "urgent",
                        "text": "Adding zeros directly to the raw signal actually changes the frequency grid! Instead of measuring your exact original spacing, you get interpolated bins that can blur sharp pitches or misalign cycle-locked sensors.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Bluestein's chirp rewrite lets you pad the helper blend safely to a power of two while recovering the exact, untouched prime-length bins!",
                    },
                ],
            },
            {
                "question": "Why is the helper wave called a chirp?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "playful",
                        "text": "Because its angle grows with the square of the step number, its pitch speeds up steadily from slot to slot — just like a bird chirp sweeping quickly upward in frequency!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Twist by a bird chirp, blend on a comfy power-of-two table, and untwist — that is pure mathematical magic!",
                    },
                ],
            },
            {
                "question": "Does shrinking the squaring angle keep precision sharp for huge prime lengths?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Yes! Squaring ten thousand gives a hundred million, which can lose tiny angle accuracy in standard trig functions. Taking the remainder modulo twice the length first keeps every angle snug inside one clean circle while staying mathematically identical.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "Trim the extra full laps before calling sine and cosine, and you even cut the setup table in half by mirror reflection!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Bluestein's Chirp Z-Transform factorization rewrites the bilinear DFT exponent product using the completing-the-square identity 2kn = k² + n² − (k − n)², "
            "expressing any arbitrary-length N-point DFT (including large primes) as chirp pre-modulation, linear convolution with a quadratic chirp kernel w_m = e^{+iπm²/N}, and chirp post-demodulation (FH01-T1). "
            "Combined with modular phase reduction modulo 2N and chirp reflection symmetry (FH01-L1), embedding the convolution into a power-of-two FFT guarantees universal O(N log N) evaluation for arbitrary-length DFT (FE14-T3, FH01-T2), DCT-II (FM20-T2), and DST-II (XM17-T2)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Rewrite the exponent product kn using the elementary identity kn = (1/2)(k² + n² − (k − n)²). "
                    "Multiplying by −i2π/N splits the DFT kernel cleanly into e^{−i2πkn/N} = e^{−iπk²/N} · e^{−iπn²/N} · e^{+iπ(k−n)²/N}."
                ),
                "why_needed": (
                    "A direct DFT mixes k and n multiplicatively as k·n, which is not a shift-invariant convolution. Completing the square converts the product k·n into a difference term (k − n)² plus purely separate k² and n² weights."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So one quick high-school algebra rewrite turns a tangled product into a clean gap between positions?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! Once the middle piece only cares about the distance between output and input, you have unlocked convolution!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Set the unit-modulus quadratic chirp w_m = e^{+iπm²/N} (so conj(w_m) = e^{−iπm²/N}) and pull conj(w_k) outside the summation over n: "
                    "X[k] = conj(w_k) · ∑_{n=0}^{N−1} (x_n · conj(w_n)) · w_{k−n}. Notice that if only magnitudes |X[k]| are needed (FE14-T3, FH01-T2), |conj(w_k)| = 1 drops post-demodulation completely."
                ),
                "why_needed": (
                    "Factoring out conj(w_k) reveals the exact three-stage pipeline: multiply input by conj(w_n), convolve linearly with w_j, and multiply output by conj(w_k)."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "And because a pure rotation has length one, if you only care how loud each pitch is, you can skip the final untwist step altogether!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Less work, fewer multiplications, and the exact same peak height.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Since e^{+iπ(m² + 2qN)/N} = e^{+iπm²/N} · e^{+i2πq} = e^{+iπm²/N}, reducing m² modulo 2N in integer arithmetic before computing cos/sin eliminates trigonometric range-reduction drift. "
                    "Moreover, expanding (N − m)² = N² − 2Nm + m² gives w_{N−m} = (−1)^N w_m, halving the number of chirp trig evaluations."
                ),
                "why_needed": (
                    "For N ≈ 16,000, m² reaches 2.6 × 10⁸, where naive floating-point trig calls lose low-order bits; integer modulo-2N reduction keeps every angle strictly in [0, 2π) with full accuracy."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Spinning a compass dial two hundred million times introduces tiny angle wobble, so we peel off all the full laps with exact whole-number remainders first.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Smart! One clean turn is way sharper than a million sloppy spins.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Embed a[n] = x_n conj(w_n) (0 ≤ n < N) and the wrapped chirp kernel b[j] = w_j (0 ≤ j ≤ K) and b[M − j] = w_j (1 ≤ j < N) inside a power-of-two array of size M ≥ N + K "
                    "(K = N − 1 for all bins, or K = floor(N/2) for real half-spectra in FH01-T2). By FPRF-CONV, the cyclic FFT convolution (a *_M b)[k] equals the exact linear chirp sum for all 0 ≤ k ≤ K in O(M log M) = O(N log N) time."
                ),
                "why_needed": (
                    "Choosing M ≥ N + K guarantees the negative-lag tail wrapped at M − j stays completely disjoint from positive lags 0..K, delivering universal O(N log N) speed via ordinary radix-2 FFTs."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Park the twisted signal and wrapped chirp inside the next comfy power-of-two buffer, run standard fast butterflies, and read off the exact prime-length bins!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Prime lengths defeated — no length on earth can force us back to the slow loop now!",
                    },
                ],
            },
        ],
    },
    "FPRF-EIGEN": {
        "deep_explanation": (
            "Step back across the entire Fourier & FFT canvas and one unifying structural theme illuminates every seemingly separate transform: "
            "**every fast transform diagonalizes the natural symmetry operator of its domain!** "
            "Cyclic shifts $S_d$ and circulant convolutions $C_h$ share the complex exponential eigenbasis (`FE16-T1`, `FH07-T1`, `FM12-T1`, `FH02-T1`); "
            "imposing even or odd half-sample boundary reflections shifts the discrete Laplacian's eigenbasis from DFT to **DCT-II** (Neumann, asymptotically KLT-optimal, `FM20-T3`) or **DST-II** (staggered Dirichlet, `XM17-T3`); "
            "replacing the cyclic group $\\mathbb{Z}_N$ with the Boolean hypercube $\\mathbb{Z}_2^k$ replaces roots of unity with parity characters $(-1)^{\\langle u, x \\rangle}$ in the **Walsh–Hadamard Transform** (`FM08-T1`, `FM08-T2`); "
            "and replacing groups with the subset lattice $(2^{[n]}, \\subseteq)$ yields the **ranked Zeta/Möbius transform** (`FH14-T1`) for disjoint subset convolution!"
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Okay, why do we have so many cousin transforms on this map — Fourier, cosine, sine, Walsh-Hadamard, and even subset Zeta-Mobius? Are they all totally separate inventions?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "awe",
                "text": "Actually, they are all the exact same grand idea wearing different outfits! Picture tuning a musical instrument: a circular drumhead, a guitar string pinned at both ends, and a free-edge xylophone bar each have their own natural vibration shapes.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Once you rewrite a problem in its own natural vibration shapes, messy coupled operations snap straight into independent single-number multiplications! Circular shifts love Fourier waves, photo edges love cosine waves, and bit-flips love plus-minus square waves.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "That single change-of-viewpoint principle turns giant deblurring grids into simple division, explains why JPEG packs image energy so tightly, and even cracks hard subset-matching puzzles!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does JPEG image compression prefer cosine blocks over regular Fourier transforms?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "A regular Fourier transform assumes the right edge of an image wraps directly back onto the left edge, creating a sharp cliff whenever brightness differs. Cosine waves mirror the edge smoothly like a flat reflection, eliminating that fake cliff and packing energy into just a few bins!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "And sine waves are the opposite twin — ideal whenever a signal is pinned flat to zero right at the walls!",
                    },
                ],
            },
            {
                "question": "What kind of operation does the Walsh-Hadamard transform simplify?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Instead of sliding numbers forward along a circle, think of toggling binary light switches with exclusive-or. Square plus-one and minus-one parity waves respond cleanly to switch flips, turning tangled switch-combining blends into straight-across products!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "amused",
                        "text": "And because it only ever adds and subtracts — zero multiplications — it runs blazingly fast in exact whole numbers.",
                    },
                ],
            },
            {
                "question": "How does this same viewpoint help combine disjoint subsets?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Gathering totals over all sub-collections turns union combinations into simple pointwise multiplications, and a clean inclusion-exclusion undo pass subtracts the overlaps right back out. Grouping by subset size makes sure two merged sets never share an element!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Same recipe every single time: step into the natural shapes, multiply straight across, and step right back!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "This proof pillar unifies five major transforms as exact eigenbases of their underlying symmetry operators: "
            "DFT exponentials diagonalize circular shifts and circulant matrices (FE16-T1, FM12-T1, FH02-T1, FH07-T1); "
            "DCT-II and DST-II diagonalize the discrete Neumann and staggered Dirichlet Laplacians (FM20-T3, XM17-T3); "
            "Sylvester–Hadamard parity characters diagonalize Boolean XOR convolution on Z_2^k (FM08-T1, FM08-T2); "
            "and the incidence-algebra Zeta/Möbius transform diagonalizes subset union on (2^[n], ⊆), enforcing disjointness via cardinality ranking (FH14-T1)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Apply the circular shift operator S_d directly to the Fourier basis vector v_k[n] = W_N^{−kn}: "
                    "(S_d v_k)[n] = W_N^{−k(n−d)} = W_N^{kd} v_k[n]. Because every circulant matrix is a linear combination C_h = ∑_d h_d S_d, all circulants share the exact unitary eigenbasis F_N with eigenvalues H[k] = ∑_d h_d W_N^{kd}."
                ),
                "why_needed": (
                    "Simultaneous diagonalization proves that circulant inversion (FH07-T1), ideal bandpass projection (FM12-T1), and 2D Kronecker separable registration (FH02-T1) all collapse from O(N³) matrix algebra to O(N) pointwise eigenvalue operations."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So shifting a pure wave never bends its shape — it just nudges its angle by a fixed factor?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right! That means ANY circular blur filter becomes a simple bin-by-bin volume knob once you switch to Fourier waves.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Replace periodic wrap-around with half-sample even reflection (u_{−1} = u_0, u_N = u_{N−1}) or odd reflection (u_{−1} = −u_0, u_N = −u_{N−1}) on the discrete second-difference Laplacian L. "
                    "Applying the sum-to-product trig identity verifies L c_k = (2 − 2 cos(πk/N)) c_k for DCT-II (Neumann, asymptotically diagonalizing AR(1) covariance in FM20-T3) and L s_k = (2 − 2 cos(π(k+1)/N)) s_k for DST-II (Dirichlet in XM17-T3)."
                ),
                "why_needed": (
                    "Proving exact Laplacian eigenvector structure explains why DCT-II approaches optimal Karhunen–Loève energy compaction for smooth images and why DST-II solves zero-boundary PDEs in O(N log N) time."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Change how the boundary behaves at the two edges — looping, mirroring smoothly, or pinned at zero — and the exact matching wave family pops right out!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That is why image codecs and physics solvers pick cosine or sine transforms instead of forcing periodic wrap-around.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "On the Boolean hypercube Z_2^k, define parity characters χ_u(x) = (−1)^{pop(u ∧ x)}, which satisfy the exact homomorphism χ_u(x ⊕ y) = χ_u(x) χ_u(y) and involution H_k² = 2^k I. "
                    "Substituting this homomorphism into XOR convolution collapses (f ⊕ g)^hat[u] = f^hat[u] · g^hat[u] identically (FM08-T1, FM08-T2)."
                ),
                "why_needed": (
                    "Seeing Walsh–Hadamard as the Fourier transform on the abelian group Z_2^k proves immediately why XOR convolution diagonalizes without complex roots of unity."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Swap out circular addition for binary switch-toggling, and the exact same frequency trick works using nothing but plus one and minus one!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Same melody, totally different keyboard — that is awesome.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "On the subset lattice (2^[n], ⊆), define the Zeta transform (Z f)(S) = ∑_{T ⊆ S} f(T), which converts subset-union (OR) convolution into pointwise multiplication: Z(f *_OR g) = Z(f) ⊙ Z(g). "
                    "Its exact Möbius inverse recovers g(S) = ∑_{T ⊆ S} (−1)^{|S ∖ T|} (Z g)(T), and stratifying by subset size k = |T| guarantees A ∪ B = S with |A| + |B| = |S| holds iff A ∩ B = ∅ (FH14-T1)."
                ),
                "why_needed": (
                    "Plain OR convolution allows overlapping subsets; adding the cardinality rank layer turns algebraic Zeta/Möbius inversion into exact disjoint subset convolution in O(n² 2^n) time instead of O(3^n)."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "If two team rosters merge to form a six-person squad and their individual sizes add up to six, nobody could possibly be on both rosters at once!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Tracking team size alongside the Zeta-Mobius undo pass nails disjoint combinations in a fraction of the brute-force time.",
                    },
                ],
            },
        ],
    },
    "FPRF-NEWTON": {
        "deep_explanation": (
            "How do you divide two degree-$10^5$ polynomials or solve a linear causal recurrence without paying $O(N^2)$ long-division steps? "
            "Lift **Newton's root-finding method** from real calculus into the $x$-adic formal power series ring $\\mathbb{F}_p[[x]]$! "
            "Because the error residual $R_k = 1 - A B_k$ is divisible by $x^k$, squaring it gives $R_k^2 \\equiv 0 \\pmod{x^{2k}}$—doubling the number of exact coefficients at **every single step** (`FH04-T1`, `FH04-T2`)! "
            "Since doubling sizes $1, 2, 4, \\ldots, N$ form a geometric series dominated by its final term, total runtime matches a single $O(N \\log N)$ NTT (`FH04-T3`). "
            "Reversing coefficients turns Euclidean polynomial division into one reciprocal multiply (`XH18-T1`, `XH18-T2`), and writing a causal self-convolution as $F(x) = (1 - G(x))^{-1} \\bmod x^N$ slashes $O(N \\log^2 N)$ CDQ down to $O(N \\log N)$ (`FH19-C1`)!"
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait — fast transforms already let us multiply huge polynomials in a blink. Can you also divide them just as fast, or are we stuck doing slow schoolbook long division term by term?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "No slow long division needed! Picture finding a reciprocal by starting with just one right digit, then feeding your guess into a quick refinement step that doubles your accurate digits every single round — one, two, four, eight, sixteen, all the way up!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "Because each round doubles the length, all the tiny early rounds barely cost a drop compared to the final pass! So computing a hundred-thousand-term reciprocal takes only a small constant multiple of a single fast multiplication.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Flip a polynomial's coefficients backward and that exact same reciprocal engine handles full quotient-and-remainder division — and even collapses heavy recursive pipelines into one blazing-fast inverse!",
            },
        ],
        "interactive_qa": [
            {
                "question": "How can one update step double the exact number of matching terms every time?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Suppose your leftover error starts way out at slot k. When the refinement formula squares that leftover error, every nonzero piece gets pushed twice as far out to slot two k — locking in twice as many exact front terms in one shot!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Squaring the error pushes it twice as far down the line — from one correct term to sixty-five thousand in just sixteen steps!",
                    },
                ],
            },
            {
                "question": "Why do all those sixteen rounds together not slow the algorithm down by sixteen times?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "Think of paying one dollar, then two, then four, then eight, up to a final bill of a hundred. All the smaller bills put together add up to less than one extra copy of the last bill!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "That geometric sum means the entire chain of doublings costs only about twice the single final pass.",
                    },
                ],
            },
            {
                "question": "Why do we reverse the coefficients when doing polynomial long division?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "excited",
                        "text": "Long division starts from the highest powers while our reciprocal doubler starts from the constant term. Flipping both polynomials backward puts the highest powers right at the front and shoves the annoying remainder past the cutoff so it disappears completely!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "Reverse, multiply by the fast reciprocal, flip back for the exact quotient, and subtract once for the remainder — goodbye slow long division!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Quadratic Hensel–Newton lifting adapts Newton's iteration to the formal power series ring F_p[[x]], computing the unique reciprocal B(x) ≡ A(x)^{−1} (mod x^N) whenever A(0) ≠ 0 (FH04-T1). "
            "Each step B_{2k} ≡ B_k(2 − A B_k) (mod x^{2k}) squares the x-adic residual 1 − A B_k to double accuracy from x^k to x^{2k} via alias-free length-2k NTTs (FH04-T2), summing geometrically to O(N log N) total time (FH04-T3). "
            "Reversing coefficients converts Euclidean polynomial division into one Newton reciprocal (XH18-T1, XH18-T2), and expressing linear causal self-convolution as (1 − G(x))^{−1} collapses O(N log² N) CDQ to O(N log N) (FH19-C1)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Check invertibility modulo x^N: comparing constant terms in A(x)B(x) ≡ 1 (mod x^N) gives a_0 b_0 ≡ 1 (mod p), which is solvable iff a_0 ≠ 0. "
                    "Once b_0 = a_0^{−1} mod p is fixed, each higher coefficient b_m = −a_0^{−1} ∑_{j=1}^m a_j b_{m−j} is uniquely determined by strong induction (FH04-T1)."
                ),
                "why_needed": (
                    "Establishing existence and uniqueness proves the inverse problem is well-posed and supplies the exact length-1 seed B_1 = a_0^{−1} that starts Newton doubling."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So the whole question of whether an inverse even exists boils down to checking that the very first constant number is not zero?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yep! As long as that opening piece is nonzero, every later slot locks into one unique answer like dominoes.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Assume A(x) B_k(x) ≡ 1 (mod x^k), so the residual R_k(x) = 1 − A(x) B_k(x) is divisible by x^k. "
                    "Squaring gives (1 − A B_k)² = 1 − A · B_k(2 − A B_k) ≡ 0 (mod x^{2k}), proving B_{2k} ≡ B_k(2 − A B_k) (mod x^{2k}) matches the exact inverse to double precision using alias-free length-2k NTTs (FH04-T2)."
                ),
                "why_needed": (
                    "Quadratic precision doubling (k → 2k) cuts the number of iterations from O(N) down to merely ceil(log₂ N), which is the entire engine behind fast algebraic inversion."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Squaring an error that already starts past slot k shoves every nonzero error past slot two k — instant precision doubling in a single formula!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And knowing the first k slots are already exact lets a clever middle-product pass save half the transform work too.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Each doubling step from k to 2k runs a constant number of length-2k NTTs costing C · 2k log₂(2k). "
                    "Summing over k = 1, 2, 4, ..., N/2 gives at most C log₂(2N) · (2 + 4 + ... + 2N) < 4C · N log₂(2N) = O(N log N) (FH04-T3)."
                ),
                "why_needed": (
                    "If work stayed the same at every round, log₂ N rounds would cost O(N log² N). Geometric shrinking of earlier rounds proves total inversion cost matches a single O(N log N) multiplication."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Every earlier round is half the size of the next one, so the entire warmup adds up to less than one copy of the final round.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Sixteen rounds of doubling for roughly the price of two — now that is a bargain!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Apply coefficient reversal A^{rev}(x) = x^n A(1/x) to Euclidean division A = Q B + R (deg R < m): "
                    "A^{rev} = Q^{rev} B^{rev} + x^{n−m+1} R^{rev}, annihilating R modulo x^{n−m+1} so Q^{rev} ≡ A^{rev} (B^{rev})^{−1} (mod x^{n−m+1}) (XH18-T1). "
                    "Similarly, linear causal CDQ F = 1 + G·F solves directly as F = (1 − G)^{−1} mod x^N in O(N log N) time (FH19-C1)."
                ),
                "why_needed": (
                    "These algebraic reductions show why fast power-series inversion is the universal master key unlocking fast polynomial division, remainder extraction, and linear generating-function recurrences."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Flip the terms backward to push the remainder past the cutoff, multiply by the fast reciprocal, and you have your exact quotient in O of N log N!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And the exact same inverse collapses an entire divide-and-conquer recurrence down to one clean power-series step.",
                    },
                ],
            },
        ],
    },
    "FPRF-PHASE": {
        "deep_explanation": (
            "While magnitude spectra tell you **how much** energy lives at each frequency, **phase** encodes timing, alignment, echoes, and spectral leakage! "
            "Four fundamental phase mechanisms connect our Fourier signal-processing papers: "
            "(1) discrete sampling identifies frequencies modulo $f_s$ and reflects negative cosines across $f_s/2$ into the Nyquist triangle wave (`FE05-T1`, `FE05-T2`), while a single-pole phase resonator computes exact bin power via Goertzel's recurrence (`FE18-T2`); "
            "(2) multiplying by a cosine window splits Dirichlet tails into cancelling shifted lobes ($O(|\\nu|^{-3})$ roll-off, `FM03-T2`) while balancing time-frequency spread under the Heisenberg–Gabor bound and 50% overlap COLA (`FM09-T2`); "
            "(3) taking the logarithm of a power spectrum homomorphically turns multiplicative comb-filter echo interference into an alternating rahmonic cosine train peaking at delay $q = d$ (`FH15-T1`, `FH15-T2`); and "
            "(4) continuous linear phase ramps $e^{-i 2\\pi k \\delta / N}$ resolve fractional sub-sample shifts $\\delta \\in [0, N)$ via safeguarded secant refinement (`XH17-T1`, `XH17-T3`)."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "When we look at a music equalizer, we usually only watch the height of the bars — how loud each pitch is. What hidden secrets live inside the timing, or phase, of those waves?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Phase is where almost all the real-world magic hides! Picture watching a spinning wagon wheel in an old movie: if the camera snaps too slowly, the wheel appears to spin backward — that is discrete phase folding past the Nyquist limit.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "Phase also explains why tapering a window smoothly cancels noisy leakage ripples, how taking the log of a spectrum turns a hidden room echo into a crisp unmistakable spike, and how radar measures shifts down to a hundredth of a single sample!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "Height tells you which notes are playing, while phase tells you exactly when they arrived, whether they bounced off a canyon wall, and whether your sampler got fooled by a fast spin.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does sampling too slowly make a high pitch masquerade as a lower pitch?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Suppose a strobe light flashes ten times a second while a wheel spins nine times a second. Between flashes the wheel falls just one tenth short of a full turn, so your eye sees it drifting slowly backward at one turn per second — a classic folded alias!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Like catching a clock's minute hand once every fifty-five minutes and swearing it is ticking slowly counterclockwise!",
                    },
                ],
            },
            {
                "question": "How does taking a logarithm reveal an echo buried inside a recording?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "An echo multiplies the spectrum by a wavy comb ripple whose spacing depends directly on the echo delay. Taking the logarithm turns that multiplication into simple addition, so a second inverse transform pulls the echo right out as a clean tall spike at the exact delay time!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Audio engineers even flip the syllables around and call it the cepstrum and quefrency — a clever pun on taking the spectrum of a log spectrum!",
                    },
                ],
            },
            {
                "question": "How can you measure a time shift smaller than the gap between two recorded samples?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Even a tiny fractional delay tilts the phase angle of every frequency bin smoothly in proportion to its pitch. Fitting the smooth wave built from those cross-spectrum phases lets a bracketed search zoom right onto the true peak to a hundredth of a sample!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "So phase lets you read right between the dots on the ruler without needing a faster recorder!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "This proof pillar unifies four phase-driven analytical results across discrete Fourier signal processing: "
            "(1) cosine 2π-periodicity and evenness establish exact Nyquist-zone aliasing folding (FE05-T1, FE05-T2) alongside Goertzel's z-domain single-bin phase resonator (FE18-T2); "
            "(2) Euler decomposition of the Hann window cancels O(|ν|^{−1}) Dirichlet sidelobes to O(|ν|^{−3}) (FM03-T2) while balancing time-frequency localization via Heisenberg–Gabor and 50% overlap COLA (FM09-T2); "
            "(3) Maclaurin expansion of ln|1 + α e^{−i2πkd/N}|² converts multiplicative comb-filter echoes into alternating rahmonic cepstral spikes (FH15-T1, FH15-T2); and "
            "(4) continuous linear phase ramps locate unique sub-sample shifts δ via safeguarded secant refinement (XH17-T1, XH17-T3)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Because cos(2πfn/f_s) is 2π-periodic and even, every frequency f ≥ 0 produces identical integer-n samples to A_{f_s}(f) = min(f mod f_s, f_s − (f mod f_s)) ∈ [0, f_s/2] (FE05-T1). "
                    "Meanwhile, writing the Hann taper (1 − cos(2πn/N))/2 as a three-point frequency stencil superposes three shifted Dirichlet kernels whose opposite-sign O(|ν|^{−1}) tails cancel to O(|ν|^{−3}) (FM03-T2)."
                ),
                "why_needed": (
                    "Both aliasing and sidelobe suppression spring from the exact same cosine symmetry: identifying mirror frequencies across f_s/2 and superposing opposing complex exponentials ±e^{±i2πn/N} to cancel slow leakage tails."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So the same wave symmetry that folds fast pitches back into range also helps a smooth window cancel out ugly leakage ripples?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Spot on — one sharp edge rings loudly, while blending three gentle phase-shifted neighbors cancels those noisy tails right down to a whisper.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Apply Plancherel's identity, integration by parts, and Cauchy–Schwarz to prove the Heisenberg–Gabor time-frequency uncertainty bound (forcing a strict trade-off between narrow time windows and crisp frequency bins). "
                    "For 50%-overlapped Hann frames, adjacent windows shift cosine phase by π, so cos(θ) + cos(θ + π) = 0 cancels identically and sums to constant unity (COLA, FM09-T2)."
                ),
                "why_needed": (
                    "The uncertainty bound governs STFT window sizing so spectrogram peaks stay separated, while exact COLA guarantees overlapping frames stitch back into artifact-free audio."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Shrink your snapshot too short and the pitch blurs out; stretch it too long and quick notes smear together — you always balance both!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And overlapping Hann frames by fifty percent makes the rising edge of one window fill the falling edge of the last to a perfectly flat line.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "An echo y[n] = x[n] + α x[(n − d) mod N] (|α| < 1) multiplies the power spectrum by |1 + α W_N^{kd}|². "
                    "Taking the regularized logarithm converts that product into ln|X[k]|² + 2 ∑_{r=1}^∞ ((−1)^{r−1} α^r / r) cos(2πrkd/N), whose inverse DFT produces an alternating rahmonic impulse train with dominant positive peak at quefrency q = d (FH15-T1, FH15-T2)."
                ),
                "why_needed": (
                    "Without the homomorphic logarithm, the echo stays multiplicatively entangled with the unknown source spectrum |X[k]|²; the log separates them additively so the delay spikes cleanly regardless of the source voice or earthquake waveform."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Taking the logarithm unglues the echo comb from the original voice, turning a messy ripple across every pitch into one tall signpost pointing straight at the delay time!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And because each higher echo fades away fast, the very first positive spike towers over every later harmonic!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "A bandlimited circular fractional shift by δ multiplies each bin X[k] by the linear phase ramp e^{−i2πkδ/N}, so the cross-spectrum C[k] = conj(X[k]) Y[k] equals |X[k]|² e^{−i2πkδ/N}. "
                    "The continuous correlation R(τ) = ∑_k |X[k]|² cos(2πk(τ − δ)/N) attains its unique global maximum at τ = δ iff the active frequency indices are coprime with N (Bézout's identity, XH17-T1), enabling superlinear bracketed secant convergence (XH17-T3)."
                ),
                "why_needed": (
                    "Proving uniqueness via coprimality guarantees there are no twin false peaks at sub-periods of N, ensuring that 2×-Nyquist sampling brackets the single true sub-sample delay cleanly."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Because every active wave peaks together only at the true shift — and nowhere else when the pitches share no common cycle — our half-sample grid traps the exact peak inside one tiny valley.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Then a few quick zoom steps nail the delay down to a fraction of a single sample!",
                    },
                ],
            },
        ],
    },
}
