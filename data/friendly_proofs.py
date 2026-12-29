"""Friendly everyday explanations, interactive Q&A, and step-by-step proof guides for all 10 Proof Pillars."""

from __future__ import annotations

FRIENDLY_PROOFS: dict[str, dict] = {
    "PRF-LOG-INEQ": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Samir, how can one tiny rule about a curve and a straight line be the secret behind four different compression laws?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Picture resting a flat wooden yardstick across the rounded top of a garden bridge arch right at the center peg. Everywhere except that one exact spot where they kiss, the arch bends underneath the straight stick.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "That is why it works so cleanly in software audits! Whenever a file compressor guesses the wrong mix of letter habits, that bend guarantees you pay extra bits, and the only way to break even is to match reality perfectly.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "It is amazing how one simple picture — a straight board always hovering above a rounded arch — quietly anchors the speed limit of lossless compression, mismatch penalties, and the value of learning from context.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do the curve and the straight line touch in only one place?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because the arch never stops curving downward. Imagine balancing a flat ruler on top of a smooth beach ball: it rests cleanly at one contact point, and moving even a hair left or right opens a visible gap.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Oh, that makes instant sense — a truly rounded dome cannot go flat for an inch just to hug the ruler!",
                    },
                ],
            },
            {
                "question": "What does that gap mean in real-world file compression?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Think of packing a suitcase using a checklist written for a winter ski trip when you are actually heading to the beach. Every mismatch between your guess and what actually shows up costs wasted space.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "And because the gap only vanishes at that one exact touch point, the only way to pay zero waste is when your compression table mirrors the true pattern of the data.",
                    },
                ],
            },
            {
                "question": "Why does this single trick show up in four different compression rules?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "excited",
                        "text": "All four rules are really comparing two competing budgets that each add up to one hundred percent. Slide their ratios under the straight board, and the two full budgets neatly cancel out to zero!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "Like comparing two pie charts cut from the exact same pie — once you line them up, any extra slice on one side has to come out of another.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "This proof pillar establishes the tangent-line bound ln(u) ≤ u − 1 for every positive real number u by showing that the gap function f(u) = u − 1 − ln(u) reaches its unique global minimum of zero at u = 1. "
            "Whenever two probability distributions P and Q are compared across Shannon's lower bound (M18-T3), Gibbs' inequality (XM07-T1), conditional entropy reduction (XM06-T1), or codebook mismatch excess (XE09-T2), "
            "substituting probability ratios u_i = q_i / p_i into this one inequality cancels every denominator p_i and collapses the weighted sum directly to ∑ q_i − ∑ p_i ≤ 0."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Instead of comparing ln(u) and u − 1 separately, we combine them into a single gap function f(u) = u − 1 − ln(u) defined for every positive number u > 0. "
                    "Showing that f(u) is always greater than or equal to zero is algebraically identical to proving that ln(u) never rises above the straight line u − 1."
                ),
                "why_needed": (
                    "Turning an inequality into a single nonnegative function lets us use standard calculus minimization tools to find its lowest possible value. "
                    "Restricting to u > 0 is also essential because the natural logarithm is only defined for strictly positive inputs."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So instead of eyeing the board and the curved arch separately, we just hold up a tape measure between them?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! If the measured space between the board and the arch is never negative anywhere, the board never dips below the arch.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Taking the first derivative gives f'(u) = 1 − 1/u, which measures the slope of the gap function at every point u > 0. "
                    "When 0 < u < 1 the fraction 1/u is larger than 1 so the slope is strictly negative, at u = 1 the slope is exactly zero, and for u > 1 the slope is strictly positive."
                ),
                "why_needed": (
                    "The sign change from strictly downhill before 1 to strictly uphill after 1 proves the gap shrinks all the way down to u = 1 and climbs away on the other side with no hidden dips. "
                    "Without checking the sign on both sides, a zero derivative alone could mark a hilltop or flat shelf rather than a true valley."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "It is like walking down into a smooth bowl-shaped valley: before the center you are always heading downhill, right in the middle your feet sit flat, and after that every step goes uphill.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No surprise sinkholes hiding off to the side — you can tell right away where the bottom has to be.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Because f(u) strictly decreases up to u = 1 and strictly increases afterward, u = 1 is the unique global minimum across all positive numbers. "
                    "Plugging in u = 1 gives f(1) = 1 − 1 − ln(1) = 0, so u − 1 − ln(u) ≥ 0 everywhere, meaning ln(u) ≤ u − 1 with equality if and only if u = 1."
                ),
                "why_needed": (
                    "Confirming that the minimum height is zero and that it occurs uniquely at u = 1 establishes both the inequality and its strict equality condition. "
                    "That uniqueness is what later proves zero KL divergence forces two distributions to be identical."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "At the very bottom of the valley, the gap reads zero — the straight board just kisses the arch at that single spot.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And move even a tiny nudge left or right, and real daylight opens up between them.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "For any positive probability weights p_i and comparison values q_i summing to at most 1, applying ln(q_i / p_i) ≤ (q_i / p_i) − 1 term by term and multiplying by p_i cancels every p_i in the denominator. "
                    "Summing over all symbols yields ∑ p_i ln(q_i / p_i) ≤ ∑ q_i − ∑ p_i ≤ 1 − 1 = 0, immediately proving non-negativity of KL divergence, mutual information, and Shannon's coding lower bound."
                ),
                "why_needed": (
                    "This weighted substitution is the bridge from a plain calculus fact to information theory. "
                    "Without multiplying by p_i to cancel the denominators, the individual ratios would stay tangled inside separate logarithms instead of collapsing cleanly to 1 − 1 = 0."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Here is the magic moment: you slip your real proportions and your guessed proportions into the gap rule, and both full hundred-percent totals wipe each other out to zero.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No wonder four big compression rules all borrow this same tool — it clears the messy bookkeeping in one swoop!",
                    },
                ],
            },
        ],
    },
    "PRF-MCMILLAN": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "skeptical",
                "text": "Wait — even if we stop banning prefix overlaps and allow clever tricky codes that still decode cleanly at the end, we still cannot squeeze out shorter lengths?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Not even by a tiny sliver! Think of a slow tortoise walking at a steady pace while a snowball rolls downhill growing by even one percent every foot — give the race enough distance, and the snowball blows past the tortoise every time.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "The clever trick is to glue copies of your message together into longer and longer trains. If your codebook cheated the budget by even a hair, the number of distinct trains snowballs faster than the available parking slots can hold!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "And once you stretch the train long enough, that steady-pace ceiling shrinks right down to one — proving that even the sneakiest code that still unpacks cleanly obeys the exact same space budget as a simple prefix tree.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does gluing many copies of a message together help the proof?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Looking at just one short word leaves too much wiggle room — like judging whether a bucket has a pinhole leak after watching it for half a second. Glue a million words end to end, and even the tiniest budget cheat snowballs into an impossible traffic jam.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "So repeating the code turns a whisper of an error into a giant alarm bell nobody can ignore!",
                    },
                ],
            },
            {
                "question": "What does unique decodability actually forbid during the count?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "It forbids two different shopping lists from turning into the exact same barcode when you stick their labels side by side. Every distinct sequence of symbols needs its own private parking spot in the bitstream.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "And since there are only so many bit patterns of a given length, you immediately cap how many message sequences can share that length.",
                    },
                ],
            },
            {
                "question": "Why does the longest codeword length completely disappear at the end?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "awe",
                        "text": "Because raising a number bigger than one to a huge power compounds violently, whereas multiplying by the longest word length only inches upward in a straight line. When you take the giant root at the end, the straight-line factor melts all the way down to one.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "It is like adding one extra penny to a billion-dollar pile and asking what the average coin is worth — that extra weight basically vanishes.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "McMillan's tensor-power proof shows that even non-prefix uniquely decodable codes cannot beat the Kraft budget K(L) = ∑ 2^(−ℓ_i) ≤ 1 (M17-T1). "
            "Raising K(L) to an arbitrary power m converts the sum into a count over all m-symbol messages, where unique decodability caps each length bucket by 2^k and produces K(L)^m ≤ mD; "
            "sending m → ∞ crushes the linear factor mD down to 1 and forces K(L) ≤ 1, while Kraft's greedy depth allocation constructs an explicit prefix tree whenever K(L) ≤ 1."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Raising the Kraft sum K(L) = ∑ 2^(−ℓ_i) to any positive integer power m multiplies out every ordered tuple of m codewords, contributing 2^(−(ℓ_1 + ... + ℓ_m)) for each tuple. "
                    "Grouping all tuples that share the same combined bit length k (between m and mD, where D is the longest codeword length) rewrites K(L)^m as ∑ A_k · 2^(−k), where A_k counts m-tuples of total length k."
                ),
                "why_needed": (
                    "A single-word check (m = 1) only gives the uselessly loose bound K(L) ≤ D. "
                    "Expanding to m-tuples introduces an exponential power K(L)^m on the left that will amplify any violation above 1 while grouping terms cleanly by total bit length k."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Instead of testing one code word at a time, we string a whole train of words together and sort every possible train by its total length?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right — imagine sorting freight trains into separate sidings depending on how many feet long the whole train is.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Because the code is uniquely decodable, concatenating two different m-tuples of symbols can never produce the exact same k-bit output string. "
                    "That injective mapping means the count A_k of m-tuples of total length k cannot exceed 2^k, the total number of distinct binary strings of length k."
                ),
                "why_needed": (
                    "This is the exact spot where unique decodability enters the proof. "
                    "If two distinct m-tuples were allowed to collide on the same k-bit string, A_k could exceed 2^k and the entire cancellation in the next step would fail."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Since the receiver has to unpack the train back into the exact original cargo, no two different trains can ever share the same parking slot.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And a parking lot of a given length only holds so many distinct slots — you simply cannot park more trains than spaces!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Substituting A_k ≤ 2^k into each term of ∑ A_k · 2^(−k) makes 2^k and 2^(−k) cancel cleanly to 1 for every possible length k. "
                    "Since k runs from m to mD, there are at most mD terms in the sum, yielding the uniform upper bound K(L)^m ≤ mD for every integer m ≥ 1."
                ),
                "why_needed": (
                    "The cancellation removes all dependence on the individual codeword lengths and leaves a simple linear bound mD on the right-hand side. "
                    "Crucially, this inequality holds for every choice of m simultaneously, letting us pick m as large as we please."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Every siding's weight cancels right down to one, so the entire tally is no bigger than the number of length buckets.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "So the ceiling only creeps up in a straight line as we build longer trains, even though the left side is compounding!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Taking the positive m-th root of both sides gives K(L) ≤ (mD)^(1/m) for every m ≥ 1. "
                    "As m → ∞, the m-th root of any fixed linear growth mD converges strictly to 1, which forces K(L) ≤ 1 because no fixed number above 1 can remain below a limit approaching 1."
                ),
                "why_needed": (
                    "Sending m to infinity completely eliminates the arbitrary maximum length D from the bound. "
                    "Without taking this limit, we would never reach the sharp threshold 1 that matches Kraft's prefix-tree inequality."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Now step back and stretch the train longer and longer: any tiny cheat above one snowballs wildly, yet that steady straight-line roof barely creeps up.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Taking that giant per-car average squeezes the roof flat onto one — case closed for every code that unpacks cleanly!",
                    },
                ],
            },
        ],
    },
    "PRF-EXCHANGE": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "How can a simple step-by-step rule — always pairing the two tiniest items right now — guarantee the best answer overall without testing every possible tree?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Picture organizing a kitchen pantry. Suppose a friend claims they found the absolute best layout, yet they stuck the salt shaker you grab ten times a day on the top shelf and put the holiday turkey platter right at arm's reach.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "playful",
                "text": "You do not have to throw out their whole kitchen! You just swap the salt shaker and the turkey platter — one tiny trade that saves effort right away — and now their layout matches your smart rule.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Once the two rarest pieces sit neatly together at the very bottom, you tape them into a single combined box and repeat on the smaller shelf — proving greedy coding, length-limited coins, and live adaptive trees are all unbeatable.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does swapping just two pieces prove a whole greedy strategy works?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "You are not trying to guess the entire winning puzzle in one leap. You just show that any supposed champion layout that breaks your rule can be nudged into obeying your rule without ever raising the bill.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "So you never miss out on the best possible answer by making your greedy move first!",
                    },
                ],
            },
            {
                "question": "Why do we bundle the two matched pieces together after swapping?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Think of merging two quiet cousins onto one shared invitation card. Once you know they belong side by side at the bottom of the seating chart, treating them as one combined guest shrinks the party by one person.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Do that again and again until only one big bundle is left, and every single step along the way stays locked to the lowest possible total cost.",
                    },
                ],
            },
            {
                "question": "Where else does this exact swap-and-shrink trick show up?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Everywhere in smart coding! Classic fixed coding swaps deep rare symbols, length-capped coding trades coins across shelves, and live updating trees tidy up their lightest bottom pair in the exact same way.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Three totally different compression tools all standing on the exact same everyday pantry-swap logic.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "The exchange argument proves a greedy algorithm reaches a global optimum without brute-forcing exponentially many configurations. "
            "Starting from any hypothetical optimal solution T* that breaks the greedy rule, you perform a valid local swap whose cost change is ΔCost ≤ 0 (or < 0 for contradiction), "
            "then contract the correctly matched pair into one smaller (N − 1)-item instance and finish by induction — powering static Huffman (M01-T1), Package-Merge (V02-T1), and Gallager's Sibling Property (XH08-T1)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Begin by letting an adversary hand you any globally optimal solution T* that fails to exhibit your desired greedy or monotone property. "
                    "Assuming T* is already optimal lets us test whether transforming it toward our greedy choice can ever hurt its cost."
                ),
                "why_needed": (
                    "Because we do not yet know what the global optimum looks like, starting with an arbitrary optimal solution covers every conceivable competitor at once. "
                    "If we only analyzed our own greedy output, we would never know whether some clever non-greedy tree secretly beat it."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So we actually invite a friendly rival to bring their absolute best pantry layout to the table first?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yep! We say, show me the best layout in the world — even if it breaks my rule, we will work right from yours.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Pinpoint a concrete pair of misplaced elements inside T* that witness the violation — such as a light leaf sitting shallower than a deepest leaf in Huffman, an unchosen cheaper coin in Coin Collector, or a non-leaf at the bottom of an FGK tree. "
                    "Identifying these exact elements ensures the upcoming local modification is well-defined and directly repairs the violation."
                ),
                "why_needed": (
                    "An exchange proof cannot wave its hands over the whole structure at once; it must isolate the exact structural mismatch. "
                    "For example, in Huffman you also check that the optimal tree is full so the deepest leaf actually has a sibling to pair with."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Then we scan their shelves until we spot two items clearly out of place — like the everyday coffee mug hiding way in the back while a dusty fondue pot hogs the front.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Once you point right at those two items, the fix is staring you in the face!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Swap the misplaced elements to build a modified valid solution T' and compute the exact change in total cost, verifying that ΔCost ≤ 0 (or strictly < 0 when proving by contradiction). "
                    "In Huffman this takes the exact factored form (f_u − f_x)(d(x) − d_max) ≤ 0, where a nonnegative weight difference multiplies a nonpositive depth difference."
                ),
                "why_needed": (
                    "Two checks are mandatory here: the swapped structure must remain legally valid (still prefix-free or meeting the coin total), and its cost must never increase. "
                    "If the swap broke validity or raised the cost even slightly, we could no longer claim T' stays globally optimal."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Trade the mug and the fondue pot: every morning trip gets shorter, the shelf still closes cleanly, and the total effort can only stay the same or drop.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "You just turned their champion layout into one that follows your rule without paying a single extra penny.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Once an optimal solution contains the greedy pairing (for instance, the two lightest leaves sitting as siblings), contract that pair into a single combined element of summed weight, reducing the problem size from N to N − 1. "
                    "Because every tree with those two siblings shifts cost by the exact constant f_x + f_y upon contraction, induction on N proves the entire recursive greedy algorithm achieves the global optimum."
                ),
                "why_needed": (
                    "The swap alone only validates the very first greedy decision; contraction plus induction carries that guarantee cleanly across all N − 1 merges. "
                    "Without showing that cost changes by the exact same offset during contraction, an optimal smaller solution might not expand back into an optimal full solution."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Now tape those two rarest items into one labeled crate so the pantry has one fewer piece to sort, and run the exact same trick again!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Each round shrinks the pile by one until the whole shelf snaps into the best possible order.",
                    },
                ],
            },
        ],
    },
    "PRF-DYADIC": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Why do compression engineers suddenly start drawing rectangles along a measuring tape whenever they talk about zeros and ones?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Take a single one-yard ribbon and keep folding it cleanly in half. Every zero picks the left half of your piece, every one picks the right half, so every codeword turns into a crisp ribbon tile of its own exact width!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And here is the best part: one codeword is a prefix of another if and only if the smaller ribbon tile sits right on top of the bigger tile. Lay your tiles side by side from widest to narrowest, and overlaps become flat-out impossible.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "That one visual switch — turning fiddly bit strings into flush countertop tiles — explains why code lengths have a strict budget, how tidy sorted codebooks work, and how fast byte decoders zip right through files.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why can two half-cut ribbon tiles never partially overlap?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Imagine slicing a sheet cake strictly down the middle, then slicing each piece strictly down its middle, and so on. Any smaller slice lives completely inside one of the bigger cuts — it can never straddle a previous knife line!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Right! Because every new slice respects all the earlier cuts, two pieces either share zero crumbs or one is a piece of the other.",
                    },
                ],
            },
            {
                "question": "Why do we line the tiles up from widest to narrowest?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Think of packing wooden blocks along a shelf from left to right. Putting the big half-yard blocks first guarantees every smaller quarter-yard or eighth-yard block lands cleanly on an exact grid mark with zero awkward gaps.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "If you put a tiny tile before a big half-yard block, the big block would land off-grid and snag on a seam. Sorting widest-first keeps every single tile flush!",
                    },
                ],
            },
            {
                "question": "How does this help real formats like ZIP or PNG decode faster?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Because the tiles are packed neatly edge to edge in order, the sender never has to transmit a messy drawing of the whole tree — just the list of widths! Any receiver packs the same tiles from left to right and rebuilds the exact same codebook.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "Tiny headers and identical tables on both ends, just from tiling a strip neatly from left to right!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Dyadic interval geometry maps every binary codeword of length ℓ and integer value c to a half-open tile [c / 2^ℓ, (c + 1) / 2^ℓ) inside the unit strip [0, 1). "
            "Under this exact correspondence, prefixing becomes simple tile containment and prefix-freeness becomes pairwise disjointness of tiles. "
            "This geometric lens unifies the canonical Huffman prefix-sum identity (M02-L1, M02-T1), contiguous byte-table decoding blocks (XM08-T1), and constructive Kraft code generation (XE08-T2)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Map each binary string w of length ℓ and unsigned integer value c to the half-open dyadic interval I(w) = [c / 2^ℓ, (c + 1) / 2^ℓ) inside [0, 1). "
                    "Appending a 0 bit selects the left half of I(w) while appending a 1 bit selects the right half, so every codeword claims a tile of width exactly 2^(−ℓ)."
                ),
                "why_needed": (
                    "This bijection turns abstract string prefixes into measurable 1D lengths that add up linearly on the number line. "
                    "Using half-open intervals [left, right) ensures adjacent tiles touching at a shared boundary point do not accidentally count as overlapping."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So every extra bit in a codeword simply chops our piece of ribbon cleanly in half again?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Spot on — one bit gets half the ribbon, two bits get a quarter, three bits get an eighth, each sitting at its exact numbered slot.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Verify that codeword w_a (length ℓ_a, integer c_a) prefixes longer codeword w_b (length ℓ_b, integer c_b) if and only if right-shifting c_b by ℓ_b − ℓ_a bits equals c_a. "
                    "Dividing that floor identity by 2^(ℓ_a) shows it holds if and only if c_a / 2^(ℓ_a) ≤ c_b / 2^(ℓ_b) < (c_a + 1) / 2^(ℓ_a), which is precisely tile containment I(w_b) ⊆ I(w_a)."
                ),
                "why_needed": (
                    "This equivalence is the dictionary translating bit-level prefix rules into geometric nesting. "
                    "Without proving both directions of this bridge, disjoint tiles would not be guaranteed to yield a prefix-free binary code."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Chopping the tail bits off a longer code drops you back into the exact bigger tile it was cut from.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Which means saying one code starts with another is literally the same as saying the smaller tile sits inside the bigger tile.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Because every dyadic interval of depth ℓ is formed by repeatedly bisecting [0, 1), any two dyadic intervals are either completely disjoint or nested one inside the other — they can never partially overlap. "
                    "Combining this laminar property with Step 2 proves that a collection of codewords is prefix-free if and only if their dyadic tiles are pairwise disjoint."
                ),
                "why_needed": (
                    "General intervals on [0, 1) can overlap partially without nesting, which would break the equivalence. "
                    "The dyadic grid structure rules out partial overlap completely, making non-overlapping tile placement both necessary and sufficient for prefix-freeness."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "No two half-cut tiles can ever overlap halfway like roof shingles — they either live completely apart or one lies completely inside the other.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "So keeping every tile in its own separate space automatically guarantees zero prefix mix-ups!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Sort the target lengths from shortest to longest (widest tiles to narrowest) and pack each tile flush against the right edge of the previous one starting from 0, which is exactly canonical Huffman's recurrence c_i = (c_{i−1} + 1) · 2^(ℓ_i − ℓ_{i−1}). "
                    "Because each running sum is an exact multiple of the next smaller tile width, every tile aligns cleanly on the dyadic grid, stays strictly disjoint in lexicographic order, and fits inside [0, 1) whenever ∑ 2^(−ℓ_i) ≤ 1."
                ),
                "why_needed": (
                    "Sorting from widest to narrowest is critical so the cumulative starting coordinate is always an integer multiple of the new tile's width 2^(−ℓ_i). "
                    "Without that non-increasing width order, a wide tile placed after a narrow tile would misalign with the dyadic grid and fail to correspond to any single binary codeword."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Slide the biggest tiles in first from the left edge, then snug each smaller tile flush against the last one — zero gaps, perfect alphabetical order, and everything fits as long as the total width stays under one yard.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "I can literally see the whole sorted codebook sitting flush right there on the workbench!",
                    },
                ],
            },
        ],
    },
    "PRF-JENSEN": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Why does a perfectly even fifty-fifty coin flip always feel more unpredictable than a loaded coin — and how do we prove evenness really hits the ceiling?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Picture a smooth upside-down bowl or a stone arch bridge. Put two marbles at different heights along the curved rim: their average height always sits down in the air below the bridge's curve right above their midpoint!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "The only way to push that average all the way up to the arch is to slide every marble to the exact same spot! That is why an even mix maximizes unpredictability and why evenly split tree leaves hit the worst-case overhead in universal coding.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "And flip that bowl right-side up instead of upside down, and the exact same shape rule proves that blending two coding tasks together never makes their mismatch penalty worse than doing them separately.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does an arch-shaped curve pull averages downward?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Stretch a taut string between any two points on an arch bridge: because the arch bulges upward, the straight string always sags underneath the stone walkway. The weighted average sits right on that lower string!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Oh! Pulling a tight string under an arch makes it obvious — the middle of the string is always lower than the stone right above it.",
                    },
                ],
            },
            {
                "question": "What happens if you mix a lopsided source to make it more balanced?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Imagine a jar with ninety red jellybeans and ten blue ones versus fifty of each. As you balance the jar closer to fifty-fifty, every pull becomes harder to guess, climbing steadily toward the arch's peak.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "And once every color has an equal share, you hit the absolute top — no pattern can ever pack more raw surprise per symbol than a flat uniform draw.",
                    },
                ],
            },
            {
                "question": "How does the same arch idea help when a file is split across many buckets?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "When a file is split across several context buckets, each bucket pays a small learning fee that grows like a downward-curving arch. To find the worst total fee across all buckets, we do not have to guess how the file splits — the arch rule says equal-sized buckets are the heaviest possible case.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "One handy arch ceiling collapses a whole forest of separate learning bills into one neat upper cap!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Jensen's inequality shows that for any strictly concave (downward-curving) function φ, the weighted average of function values never exceeds the function evaluated at the weighted average: ∑ λ_i φ(x_i) ≤ φ(∑ λ_i x_i), with equality only when all x_i match. "
            "This single curvature principle simultaneously proves Shannon entropy reaches its maximum log₂(m) at the uniform distribution (M18-T1), "
            "bounds multi-leaf Context Tree Weighting redundancy cleanly by (k/2) log₂(N/k) (XH07-T2), and—via convex t log t—proves joint convexity of KL divergence (XM07-T3)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Differentiate twice to verify that the curve bends strictly downward everywhere on positive numbers: (−t log₂ t)'' = −1 / (t ln 2) < 0 and (log₂ t)'' = −1 / (t² ln 2) < 0 for all t > 0. "
                    "A strictly negative second derivative guarantees the slope steadily decreases from left to right, so the graph forms a strict downward-opening arch with no flat stretches."
                ),
                "why_needed": (
                    "Jensen's inequality only points in the desired ≤ direction when the function is genuinely concave over the entire domain of inputs. "
                    "Confirming strict negativity (< 0 rather than merely ≤ 0) is also essential to guarantee that equality can happen only when all inputs are equal."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "First we check that the stone bridge really arches downward everywhere and does not suddenly dip into a skate ramp?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! If the curve ever bent upward even in one little patch, the whole average-stays-below rule would flip upside down.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Let x̄ = ∑ λ_i x_i be the weighted mean and draw the straight tangent line resting on top of the curve at x̄. "
                    "Because a strictly concave curve never rises above any of its tangent lines, every point satisfies φ(x_i) ≤ φ(x̄) + φ'(x̄)(x_i − x̄), with equality only at x_i = x̄."
                ),
                "why_needed": (
                    "Replacing the curved function φ(x_i) by a straight linear ceiling at the mean turns a nonlinear sum into an easy linear combination. "
                    "Centering the tangent specifically at the weighted mean x̄ is the key choice that will make the extra slope term vanish in the next step."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Picture laying a flat plank right across the arch directly above the balance point of your marbles. Every single marble on the arch sits at or underneath that plank.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "No matter how scattered the marbles are, none of them can poke above that straight ceiling.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Multiply each tangent inequality by its positive weight λ_i (where ∑ λ_i = 1) and add all terms together: ∑ λ_i φ(x_i) ≤ φ(x̄) + φ'(x̄) ∑ λ_i (x_i − x̄). "
                    "By the definition of the weighted mean, the signed deviations ∑ λ_i (x_i − x̄) sum to exactly zero, leaving ∑ λ_i φ(x_i) ≤ φ(x̄), with strict equality if and only if every x_i equals x̄."
                ),
                "why_needed": (
                    "The cancellation of ∑ λ_i (x_i − x̄) = 0 eliminates the unknown slope φ'(x̄) completely and delivers the final universal bound. "
                    "Because every weight λ_i is strictly positive, any single point x_i ≠ x̄ creates a strict drop below the tangent line, proving uniform equality is the unique maximizer."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Because the plank is balanced right on the center of gravity, the marbles leaning left and the marbles leaning right cancel out completely.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "So the average height stays trapped beneath the balance point — and only tying every marble right together lets you touch the ceiling!",
                    },
                ],
            },
        ],
    },
    "PRF-DOUBLE-COUNT": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Hannah, how can a program compute the exact bit size of a compressed file without even building the whole coding tree in memory?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "By counting the exact same checklist in two different ways! Imagine tallying every time a package changes hands at a post office: you can add up the total weight weighed at each sorting desk, or add up each box's weight times how many desks it visited — exact same sum!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "And this idea has a twin sibling where all the middle numbers cancel out. Picture walking along a fenced street where each neighbor's front gate is the previous neighbor's back gate — even if one house has a huge yard, the whole block still fits inside the length of the street!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Together, those two clever ways of adding numbers let tree builders skip bulky pointers completely and slash slow table searches by hundreds of times on big files.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does adding merge weights equal each symbol's frequency times its code length?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Think of a tournament bracket where every time two teams merge into a bigger round, you toss a pebble for each fan watching. Every fan drops one pebble per round they survive, so counting pebbles round-by-round matches counting each fan times the number of rounds they played!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Oh, that is brilliant — you never even need to draw the final bracket to know the total pebble count!",
                    },
                ],
            },
            {
                "question": "How can one slow step not ruin the overall speed of a whole diagonal?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "Imagine a relay team sharing one hundred yards of track: if the first runner sprints seventy yards, the remaining runners only have thirty yards left between them. One greedy neighbor automatically shrinks the fences for everyone else!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "When you add up every runner's stretch, all the handoff lines cancel out, leaving just the start line to the finish line.",
                    },
                ],
            },
            {
                "question": "What does pointerless coding save in real programs?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Allocating millions of left-and-right tree nodes burns memory and bounces the processor all over RAM. Keeping a flat running total of merge weights runs straight through cache at top speed with almost zero memory overhead.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Doing less bookkeeping and getting the exact same answer faster — that is my favorite kind of shortcut.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "This proof pillar combines two classic combinatorial summation techniques: reversing the order of a double sum (double counting) and cancelling shared interior boundaries (telescoping). "
            "Double counting proves that the sum of all internal merged node weights equals the total weighted path length ∑ f_i d_T(i), enabling pointerless linear-time cost calculation in Huffman (M01-L1) and Garsia–Wachs (V19-T2), "
            "while diagonal telescoping collapses Knuth–Yao dynamic programming split windows from O(N³) down to Θ(N²) (V19-T1)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Count every pair (v, i) where internal node v is a proper ancestor of leaf i, weighting each pair by leaf frequency f_i. "
                    "Summing first over internal nodes v gives the sum of all internal merged weights ∑ w(v), whereas summing first over leaves i counts each leaf's depth d_T(i) once per ancestor and gives ∑ f_i d_T(i)."
                ),
                "why_needed": (
                    "Counting the exact same finite set of ancestor-leaf pairs in two orders establishes an exact algebraic identity without tracking tree shapes or depths explicitly. "
                    "Without this identity, computing optimal Huffman or Garsia–Wachs bit cost would require constructing the entire binary tree first and traversing every leaf."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "We are counting the exact same grocery receipt either aisle-by-aisle or item-by-item, so the grand total has to match?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yes! Every time a leaf gets bundled into a higher merge, its weight gets tallied once — and the total number of times it gets bundled is literally its final code length.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Along any fixed-length diagonal of Knuth–Yao dynamic programming, the optimal split boundaries satisfy a monotone chain r_1 ≤ r_2 ≤ ... ≤ r_m ≤ N. "
                    "When summing the number of candidate splits checked across the entire diagonal, ∑ (r_{i+1} − r_i + 1), every interior boundary r_i cancels out (added once and subtracted once), collapsing the whole sum to r_m − r_1 + m ≤ 2N."
                ),
                "why_needed": (
                    "Analyzing a single cell in isolation only yields a pessimistic O(N) bound per cell and O(N³) overall. "
                    "Telescoping reveals the global budget conservation across the whole diagonal, proving that wide search windows in a few cells force narrow windows everywhere else."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Every handoff marker gets added on one leg of the relay and subtracted on the next, so all the middle handoffs vanish cleanly!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And what stays behind is just the last marker minus the first, plus one check per cell — capping the whole diagonal neatly.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Putting these two identities into code yields pointerless O(N) cost accumulation after sorting in Huffman (M01) and Garsia–Wachs (V19-T2), since only the N − 1 merged weights need to be summed. "
                    "Likewise, summing the ≤ 2N work bound across all N − 1 diagonal lengths drops Knuth–Yao optimal alphabetic tree construction cleanly to Θ(N²) total time."
                ),
                "why_needed": (
                    "This closing step translates pure summation identities into tight, provable algorithmic complexity bounds. "
                    "It explains why both techniques deliver dramatic speedups in real implementations — cutting hundreds of millions of checks down to a couple million at N = 1,500."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So just by being clever about how we add things up, a painfully slow computation turns snappy and uses barely any memory!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "That is the magic of smart counting — the machine does hundreds of times less work while guaranteeing the exact same optimal result.",
                    },
                ],
            },
        ],
    },
    "PRF-INDUCTION": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Whenever a compression algorithm has lots of layers or nested lookups, how can anyone be sure it never quietly glitches on a giant file?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Think of setting up a mile-long line of dominoes. You never have to watch every single domino by hand — you just verify that the first domino tips over and that every domino stands close enough to knock down the next one.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "The real craft in tricky software proofs is picking which end of the line to start from! Sometimes you walk forward bit by bit, sometimes you climb upward from the leaves of a tree, and sometimes you work backward from the emergency fallback rule.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "Pick the right ladder rung to start on, and four crisp lines of reasoning can certify a model that blends more trees than there are atoms in the universe.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the direction you climb matter so much?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Imagine building a house of cards or untangling a necklace: if you pull from the anchored end, each piece depends cleanly on what is already settled. Pull from the wrong end, and everything depends on pieces you have not checked yet!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Like reading a mystery novel backward versus forward — picking the right direction makes every clue snap neatly into place.",
                    },
                ],
            },
            {
                "question": "What happens if you forget to check the starting domino?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "dramatic",
                        "text": "Then the whole proof collapses into thin air! You could prove that if one flying pig exists, two flying pigs must exist — sounds airtight step-by-step, except the first domino never actually tipped.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "playful",
                        "text": "Good reminder — always check the empty message, single bit, or bottom leaf first before celebrating!",
                    },
                ],
            },
            {
                "question": "How can one short domino chain verify trillions of blended models at once?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "excited",
                        "text": "Because every bigger branch is built by joining two smaller branches using the exact same fifty-fifty recipe. Once you confirm the recipe works at a single fork, it automatically scales across every fork all the way up to the root!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "triumphant",
                        "text": "One checked fork repeated ten layers deep covers an astronomical number of combinations with zero guesswork.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Structural, strong, and backward induction certifies recursive decoders, multi-order fallback models, hierarchical mixtures, and multi-level coin reductions across arbitrary sizes and depths. "
            "By selecting the right structural clock — bit length (XE09-T1, M03-T1), doubling round (M03-T2, XM08-T2), fallback order (V16-T1), tree height (XH07-T2), or coin level (V02-T2) — "
            "each proof verifies a concrete base anchor and shows one local transition preserves the exact invariant untouched to the next level."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Choose the exact discrete structural parameter that shrinks or grows by a clean step at every transition — such as total encoded bit length |Λ(S)|, table doubling round r, active PPM context order j, tree height h = D − depth(s), or Package-Merge coin level d. "
                    "Matching the induction axis to the algorithm's real dependency flow ensures every larger object rests strictly on already-proven smaller pieces."
                ),
                "why_needed": (
                    "Picking the wrong parameter makes the inductive hypothesis too weak to bridge the next step, causing the proof to stall. "
                    "For example, PPM-C escapes move downward in order, so its probability conservation must induct backward from order −1 up to order K rather than top-down."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So step one is deciding whether to climb the ladder from the floor up, from the roof down, or length by length?",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Right — find the one measurement where every new layer builds strictly on layers you have already finished.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Prove the base case directly and completely at the starting anchor — the empty bitstring ε, the 1-bit Mealy transition table, the order −1 uniform fallback, a leaf node at height h = 0, or the finest coin denomination d = L_max. "
                    "Because this starting object has no sub-pieces beneath it, the invariant must be verified straight from the definitions with zero shortcuts."
                ),
                "why_needed": (
                    "The base case anchors the entire chain of reasoning to reality; without a verified base rung, an inductive step proves nothing at all. "
                    "Edge bugs in real codecs (empty files, first-ever unseen bytes, single-leaf trees) almost always live right at this base case."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "In software testing, this is where we check the empty file, the very first character, or a one-bit lookup table before trusting anything bigger.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Make sure that very first domino actually falls cleanly — everything else rides on it.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Assume the invariant holds for all strictly smaller or prior levels and prove that one local operation — peeling a prefix codeword, composing two nibble tables, combining an escape branch, taking a 1/2 + 1/2 CTW blend, or pairing coins — transports the invariant intact to the next level. "
                    "Once this single local transfer is established, the invariant automatically holds across every finite size, depth, or message length."
                ),
                "why_needed": (
                    "This step bridges local code logic to global correctness across unbounded inputs. "
                    "Without verifying that every side condition (such as disjoint symbol sets in PPM-C or even parity in Package-Merge) survives the step, errors could accumulate quietly across deeper layers."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Now we verify the domino gap: if everything up to rung nine holds solid, our single step locks rung ten in place without dropping a stitch.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And once that single step works anywhere on the ladder, it holds whether the tree is three layers tall or a thousand!",
                    },
                ],
            },
        ],
    },
    "PRF-LEX-SANDWICH": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Hannah, if I have ten thousand codewords and want to check whether any word starts with another word, do I really have to compare every pair?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Not at all! Just sort them alphabetically like a dictionary and scan neighboring pairs once. Every word starting with 'cat' camps together in one unbroken neighborhood — 'dog' can never sneak between 'cat' and 'caterpillar'!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Think of a sandwich: put the short word on the left slice of bread and its longer extension on the right slice. Whatever word gets caught in the middle has to start with that exact same short word too!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "That three-line dictionary sandwich replaces bulky pointer trees with one clean sort-and-scan — and the very first clashing pair you trip over is even guaranteed to be the earliest conflict in the entire codebook.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why can't an unrelated word slip between a prefix and its longer version?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Open any paper dictionary between 'pre' and 'prefix'. If a word started with a different letter before the end of 'pre', it would either come before 'pre' or jump past 'prefix' altogether — there is nowhere inside the sandwich for it to hide!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Haha, right — 'apple' lands way earlier and 'zebra' lands way later, so the middle belongs strictly to the 'pre' family!",
                    },
                ],
            },
            {
                "question": "What if two codewords are exact duplicates of each other?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Sorting pushes identical copies right next to each other side by side! So your neighbor check catches both exact duplicates and shorter-prefix collisions in the exact same single pass.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Zero special cases needed — just check whether each entry starts with the entry right before it.",
                    },
                ],
            },
            {
                "question": "Why is the first clash we find guaranteed to be the globally smallest one?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "excited",
                        "text": "Because any clash hiding anywhere in the sorted list creates an adjacent clash starting at that exact same earlier word. So if you scan from the front and stop at the very first collision, no earlier clashing pair can exist anywhere!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "Fast to run AND deterministic error reports — everybody gets the exact same first bug to fix.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "The lexicographic sandwich contradiction proves that once binary codewords are sorted alphabetically, any prefix collision anywhere in the list forces a collision between two immediate neighbors (XE10-T1) and makes the very first adjacent clash the globally lexicographically smallest witness (XE10-T2). "
            "By trapping the next neighbor c_{i+1} between a prefix c_i and its extension c_j, the proof rules out every way c_{i+1} could fail to start with c_i by inspecting the first differing bit position r."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Assume the sorted sequence contains a proper prefix conflict c_i ≺ c_j, which forces i < j because a shorter prefix always sorts strictly before any string extending it. "
                    "Sortedness immediately sandwiches the immediate next element c_{i+1} between them: c_i ≤_lex c_{i+1} ≤_lex c_j."
                ),
                "why_needed": (
                    "Setting up this three-way ordering bounds c_{i+1} from both the left (by c_i) and the right (by c_j). "
                    "Without sorting the list first, unrelated strings could sit between c_i and c_j and hide the collision from an adjacent neighbor scan."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So once the shelf is alphabetized, the book right next to our shorter word is trapped between that short word and its longer cousin?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Pinned right in the middle! Now let us check every way that middle book could try to escape being a match.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "First, check whether the neighbor c_{i+1} could be a strictly shorter prefix of c_i. "
                    "In lexicographic order, any proper prefix comes strictly before the string it prefixes, which would imply c_{i+1} <_lex c_i and directly contradict the left half of our sorted sandwich c_i ≤_lex c_{i+1}."
                ),
                "why_needed": (
                    "For c_i to prefix c_{i+1}, two things must hold: c_{i+1} must be at least as long as c_i, and it must agree on every bit of c_i. "
                    "This step cleanly shuts the door on c_{i+1} running out of bits too early."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Could the next word in the dictionary be even shorter and cut off early, like 'ca' sitting after 'cat'?",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No way — 'ca' always comes before 'cat', so that escape hatch is bolted shut!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Next, suppose c_{i+1} disagrees with c_i at some earliest bit position r within the length of c_i. "
                    "Because c_i ≤_lex c_{i+1}, we must have c_i[r] = '0' < '1' = c_{i+1}[r]; yet since c_i prefixes c_j, c_j agrees with c_i through position r and also has c_j[r] = '0', forcing c_j <_lex c_{i+1} and contradicting the right half of the sandwich!"
                ),
                "why_needed": (
                    "Inspecting the very first differing bit position r is the heart of the contradiction. "
                    "Because c_j inherits every bit of c_i up to |c_i|, any bit that pushes c_{i+1} ahead of c_i automatically pushes c_{i+1} past c_j as well."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Now suppose the middle word switches to a later letter before finishing 'cat' — say 'cb'. Because 'caterpillar' still starts with 'cat', 'caterpillar' would actually sort BEFORE 'cb'!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Boom — you just smashed straight through the right wall of the sandwich!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "With both escape routes ruled out — c_{i+1} cannot end before |c_i| and cannot differ from c_i at any position r ≤ |c_i| — we must have |c_{i+1}| ≥ |c_i| and c_{i+1}[1..|c_i|] = c_i. "
                    "Therefore c_i prefixes its immediate neighbor c_{i+1}, proving that an O(M) single pass over adjacent sorted neighbors catches every prefix violation."
                ),
                "why_needed": (
                    "This conclusion completes the equivalence between global prefix-freeness and adjacent-pair checking. "
                    "It is also the exact lemma reused in XE10-T2 to prove that halting at the first adjacent hit always returns the globally minimal conflict."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Both exit doors are locked, so the very next neighbor HAS to start with the exact same bits.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "One quick sort, one neighbor scan, zero messy tree pointers — so clean!",
                    },
                ],
            },
        ],
    },
    "PRF-EXACT-INT": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "skeptical",
                "text": "Wait — computers are built to do math, right? Why would normal decimal numbers on a modern laptop ever silently get a compression calculation wrong?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "urgent",
                "text": "Standard decimal numbers only keep a fixed number of significant digits — like trying to weigh a single feather on a highway truck scale! Past a big threshold, subtracting one single byte gets quietly rounded right back to zero.",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "dramatic",
                "text": "Five different papers in this collection catch those silent traps red-handed: erasing a real saved byte, approving an impossible codebook header, nudging a whole-number bit count up by one, printing creepy negative zero, and vanishing to flat zero on long files!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "And every single time, proving where the approximation snaps lets us swap in exact wide whole-number ledgers or safe step-counting scales that never drop a penny.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why can't a regular 64-bit integer handle every compression total?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Think of an old car odometer that only has six dials: drive one mile past nine hundred ninety-nine thousand nine hundred ninety-nine, and it rolls over to all zeros! When we multiply huge file sizes by ten thousand to keep crisp hundredths of a percent, the tally briefly rolls right past a standard odometer.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "So bumping up to a wider counter gives the odometer plenty of extra dials so it can never wrap around!",
                    },
                ],
            },
            {
                "question": "How can a computer ever print negative zero?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "amused",
                        "text": "Computers store a separate plus-or-minus flag alongside every decimal number. When a formula multiplies minus one by zero on a flat constant file, the answer is zero, yet the little minus sticker stays glued on the front!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Once we prove that any genuinely non-constant file stays far away from zero, safely snapping tiny dust near zero to clean positive zero wipes out that bug with zero false alarms.",
                    },
                ],
            },
            {
                "question": "Why do long chains of tiny chances disappear to zero unless we count steps instead?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Picture halving a dollar bill eight thousand times in a row. Long before you finish, the remaining fraction is too microscopic for standard decimal memory to write down, so the computer shrugs and stores flat zero.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Whereas tracking the count of halvings instead of the microscopic number itself just writes down an ordinary everyday number!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Across five papers (E19-T1, XE08-T1, M17-T2, M18-T2, and XH07-C1), this proof pillar audits exact bit widths and exposes silent IEEE 754 binary64 and 64-bit integer failure modes using concrete constructive counterexamples. "
            "By proving tight worst-case dynamic ranges and precision gaps, it replaces fragile floating-point arithmetic with provably exact 128-bit integer scaling, hardware bit-length counting, safe zero-clamping, and max-shifted log-domain arithmetic."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Calculate the exact worst-case bit width of every intermediate product before writing code — for example, scaled basis-point numerators reaching 10²¹ ∈ (2⁶⁹, 2⁷⁰) in E19 and fixed-scale Kraft totals reaching 1025 · 2⁵⁹ < 2⁷⁰ in M17. "
                    "Comparing those exact ceilings against 2⁶⁴ − 1 and 2¹²⁸ − 1 immediately flags where 64-bit unsigned integers silently wrap around and certifies how many bits of headroom 128-bit integers retain."
                ),
                "why_needed": (
                    "Even when final inputs and outputs fit comfortably inside 64 bits, intermediate multiplications can explode past 2⁶⁴ − 1 and wrap modulo 2⁶⁴ without raising an exception in release builds. "
                    "Checking worst-case bit widths mathematically guarantees zero silent overflows across the entire valid input specification."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Before trusting any formula in production, check how tall the biggest intermediate tally can get — just like making sure your mixing bowl is big enough before you pour everything in!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Even if the baked cake fits in a small pan, the batter can still spill over a bowl that is too tight.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Construct explicit valid test cases aimed squarely at each binary64 boundary: 53-bit significand rounding at 10¹⁶ − 1 (E19) and lengths (1, 1, 55) (M17), power-of-two ceiling drift (XE08), signed −0.0 on constant strings (M18), and subnormal underflow below 2^(−1074) on 8,192-bit sequences (XH07). "
                    "Each constructive witness proves that naive floating-point implementations do not merely risk theoretical error — they actually return wrong answers on legitimate inputs."
                ),
                "why_needed": (
                    "Without concrete failing inputs, engineers often assume 64-bit floats are 'accurate enough' for everyday compression tools. "
                    "Exhibiting exact valid inputs that break binary64 proves why exact integer or log-domain reformulations are mathematically necessary rather than premature optimization."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Instead of vaguely warning that decimal approximations might slip someday, we hand over real test files that trip the scale right in front of your eyes.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Once you see a single saved byte vanish or an impossible header get stamped 'approved', nobody argues for guesswork anymore.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Replace each fragile floating-point operation with a provably exact alternative: 128-bit integer scaling (u128 basis points and 2⁶⁰ Kraft sums), integer bit-length counting bl(floor((N − 1) / f)), a proven 10⁻¹² zero clamp separated by seven orders of magnitude from any true positive entropy, or max-shifted logaddexp in log space. "
                    "Each replacement comes with a formal proof showing it reproduces the true real-number mathematical result on every valid input with zero rounding drift or underflow."
                ),
                "why_needed": (
                    "Swapping out floats is only half the job — you must also prove the replacement never introduces its own edge-case errors (such as clamping a real tiny positive entropy to zero or overflowing the shifted exponential). "
                    "This final verification seals exact correctness across all valid inputs."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Whole-cent ledgers, direct bit counts, safe dust sweeps, and step-counting scales — every sneaky bug gets swapped for an airtight tool.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No tiny rounding surprises sneaking into the results at midnight — that is peace of mind!",
                    },
                ],
            },
        ],
    },
    "PRF-COUNTING-SERIES": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Owen, a lot of math rules say 'this works once your file gets super huge.' Are there guarantees that already work cleanly on tiny files — even a file with just one letter?",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "Yes, and that is what makes this final pillar so special! No hand-waving about 'eventually' or 'for big enough files' — every rule here holds sharply starting from size one.",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Take coat hooks in a small hallway: if you have a hundred coats and only twenty hooks, you do not need a million guests to prove most coats cannot fit! Exact brick-by-brick counting settles it immediately.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "triumphant",
                "text": "Add an all-negative infinite series that always stays safely under a clean ceiling and an exact whole-number halving rule for coin lists, and you get rock-solid guarantees on every real file size from byte one upward.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does 'no universal compressor exists' work even on tiny files?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because shorter files simply have far fewer possible binary labels than longer files! Even for a tiny eight-bit file, adding up every shorter label still leaves more than ninety-nine percent of files with nowhere shorter to go.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Too many coats, not enough short hooks — even in a tiny coat closet!",
                    },
                ],
            },
            {
                "question": "Why avoid big-file approximations when proving a learning bound?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Classic big-number shortcuts leave behind messy error crumbs that can wobble on short sequences of one, two, or ten bits. Using an exact series where every extra piece only pushes you further below the ceiling leaves zero room for wobble.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "So our adaptive bit estimator is guaranteed to stay inside its tiny extra-bit budget right from the very first bit it sees!",
                    },
                ],
            },
            {
                "question": "Why do exact whole-number rounding rules matter for coin lists?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "When a coin-packing method pairs coins up across shelves, an odd leftover coin gets set aside at each level. Tracking exact whole-number halving tells us down to the single slot how much memory to reserve — never off by one!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "triumphant",
                        "text": "Being exact down to the single slot beats crossing your fingers and hoping a rough estimate holds.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Rather than relying on asymptotic O(·) approximations that hide unknown constants and only activate for huge N, this proof pillar collects exact non-asymptotic finite tools valid for every N ≥ 1. "
            "Exact geometric string counting establishes universal pigeonhole incompressibility (E19-T3), an all-negative logarithmic power series separates the Krichevsky–Trofimov induction step without Stirling error terms (XH07-T1), "
            "and an exact floor-halving identity solves Package-Merge's list cardinalities down to the last integer slot (V02-L1)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Sum the geometric series of all binary strings shorter than L by at least k bits: ∑_{j=0}^{L−k} 2^j = 2^(L−k+1) − 1. "
                    "Because a lossless compressor must map distinct L-bit inputs to distinct outputs, at most 2^(L−k+1) − 1 of the 2^L files can shrink by k bits, yielding an exact fraction strictly below 2^(−(k−1)) for every finite L ≥ 1."
                ),
                "why_needed": (
                    "Using the exact closed-form geometric sum avoids vague asymptotic claims and delivers a hard numeric cap even on small files. "
                    "Setting k = 8 (saving a single byte) immediately proves strictly fewer than 1/128 (< 0.79%) of uniform L-bit files can ever shrink under any lossless algorithm."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "We literally add up every possible shorter label — one, two, four, eight — and see right away that they are vastly outnumbered?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! Even saving just one single byte wipes out over ninety-nine percent of all possible files before the race even starts.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Substitute u = 1 / (2x + 1) ∈ (0, 1) into the logarithmic Taylor expansion ln((1 − u) / (1 + u)) = −2 ∑_{m=0}^∞ u^(2m+1) / (2m + 1) to rewrite (x + 1/2) ln(x / (x + 1)) as −∑_{m=0}^∞ u^(2m) / (2m + 1). "
                    "Because the m = 0 term is −1 and every higher term is strictly negative, the entire expression stays strictly below −1 for every x > 0, cleanly separating g(a) > e^(−1) > h(n) in the KT induction for every finite n ≥ 1."
                ),
                "why_needed": (
                    "Asymptotic tools like Stirling's formula carry approximation remainders that require tedious case-checking for small n. "
                    "This single all-negative series gives a clean, strict separation across all integers n ≥ 1 in one stroke with zero edge-case patching."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Picture starting at minus one and stacking extra negative weights on top — you never have to wonder whether the needle might sneak back above minus one!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "That clean barrier locks in the learning bit budget for every single file length, from one bit all the way to a billion.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Verify the exact integer floor-halving identity −floor((−1 − u) / 2) = floor(u / 2) by checking even u = 2q and odd u = 2q + 1 directly. "
                    "Applying this identity turns Package-Merge's shifted list-size recurrence directly into u_{t+1} = floor(u_t / 2), solving the exact number of items at every level in closed form."
                ),
                "why_needed": (
                    "Rough real-number bounds like u_t / 2 ignore odd-count truncation and can drift by several slots over many levels. "
                    "Keeping exact integer floors yields exact memory allocation sizes and proves Package-Merge's linear-per-level runtime without off-by-one ambiguity."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Whether a shelf holds an even or odd stack of coins, checking both cases nails down the exact leftover count after pairing.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Zero guesswork, zero off-by-one surprises — every single slot accounted for!",
                    },
                ],
            },
        ],
    },
}
