"""Friendly, plain-English dialogues, interactive Q&As, and step-by-step proof guides
for all 29 Huffman nodes."""

from __future__ import annotations

FRIENDLY_HUFFMAN: dict[str, dict] = {
    # ==================== XE09 ====================
    "XE09-T1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Samir, if you squish shortened codes for letters right next to each other with zero spaces in between, how does anyone read the message back without guessing where each letter stops?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Think about dialing phone numbers! You can dial nine-one-one without pressing send because no regular seven-digit phone number starts with nine-one-one. The phone system knows the instant you finish.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Yes! That is why zip files and compressed web pages do not need spaces or commas between symbols. As long as no short code hides at the start of a longer code, the very first letter always pops right off the front.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Once the first letter is unmistakable, you peel it away and face a shorter string with the exact same guarantee. From start to finish, only one message in the whole world could ever produce that stream.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why not just put a space between every code?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "Honestly, would adding a tiny separator mark between every letter really hurt that much?",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "It hurts huge! A separator is like mailing every word in its own separate envelope—you would spend almost as much space on envelopes as on the letter itself. Avoiding overlapping starts gives you invisible boundaries for free.",
                    },
                ],
            },
            {
                "question": "What goes wrong if one code starts with another?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "dramatic",
                        "text": "Imagine naming your dog Bo and your cat Bob, then shouting Bobo across the park! Nobody can tell whether you called the cat plus an extra syllable, or called the dog twice.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "In a compressed file, that ambiguity is fatal—two completely different files turn into the same stream of ones and zeros, so the original can never be safely recovered.",
                    },
                ],
            },
            {
                "question": "Does this rule work for messages of any length?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "skeptical",
                        "text": "Sure it works for three letters, but what about a whole novel glued together without a single break?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Length makes no difference at all! You peel off the first character cleanly, then the second, then the third—like unclipping linked paperclips one by one from the front until the whole chain is gone.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "The proof uses strong induction on the total encoded bit length m to show that if two messages S and T "
            "produce the exact same concatenated bitstream, then S and T must be identical. The prefix-free rule forces "
            "their first codewords—and therefore their first symbols—to match, allowing us to strip that shared front "
            "and finish on the strictly shorter remaining stream."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "We assume two messages S and T encode to the same bitstream of total length m, and set up strong "
                    "induction on m. Strong induction lets us assume the claim already holds for every strictly shorter "
                    "bitstream length, not just m − 1."
                ),
                "why_needed": (
                    "Because codewords can have different lengths, peeling off the first codeword shrinks the stream by "
                    "some unknown amount ≥ 1 rather than always by 1, so ordinary induction would be too weak."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Why do we need to know the trick works for all shorter messages instead of just one step shorter?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Because the first piece we peel off might be one bite long or five bites long! Either way, what is left over is strictly shorter, so knowing the rule works for every smaller size lets us finish cleanly.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "When the encoded bitstream has length m = 0, neither message can contain any symbols because every "
                    "valid codeword has length at least 1. Therefore both S and T must be the empty message, so S = T."
                ),
                "why_needed": (
                    "Every induction needs a rock-solid anchor at zero, and forbidding empty codewords prevents a "
                    "message of zero-length symbols from masquerading as an empty stream."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "If every real letter takes at least one beep on the wire, then total silence can only mean nobody sent a single letter!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "That makes total sense—an empty recording has to come from an empty message, giving our chain of logic a firm starting floor.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "When m > 0, neither message can be empty because an empty message produces zero bits. Thus we can "
                    "split each message into its first symbol and its tail, writing C(s₁) followed by the encoded tail "
                    "of S equal to C(t₁) followed by the encoded tail of T."
                ),
                "why_needed": (
                    "Exposing the leading codeword of each message lets us compare the very start of both bitstreams "
                    "directly against the prefix-free condition."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "If the recording is not silent, both messages must have at least a first word! So we hold the two tapes side by side and inspect their opening sounds.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Breaking a big problem into 'very first piece plus everything after it' is one of the cleanest moves in everyday problem-solving.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Because both concatenated strings agree bit for bit starting from bit zero, whichever leading "
                    "codeword is shorter (or equal in length) must match the beginning of the other. Prefix-freeness "
                    "forbids distinct symbols from prefixing each other, forcing s₁ = t₁ and C(s₁) = C(t₁)."
                ),
                "why_needed": (
                    "This is the decisive hinge of the entire theorem: without prefix-freeness, two different starting "
                    "symbols could overlap at the front and derail the two parses onto completely different paths."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Since both recordings sound identical from the first instant, one opening nickname has to sit right inside the start of the other!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "And because our phone-book rule bans any nickname from hiding inside another, the only way they can agree at the start is if they are the exact same nickname.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Deleting the identical non-empty prefix C(s₁) = C(t₁) from both bitstreams leaves two matching "
                    "encoded tails whose bit length is m − |C(s₁)| < m. By the strong induction hypothesis, the two "
                    "tails are identical, so reattaching s₁ = t₁ proves S = T."
                ),
                "why_needed": (
                    "Strictly shrinking the length guarantees termination and transfers uniqueness from the first "
                    "symbol all the way through the remainder of the message."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Now snip that matching first word off both tapes! What remains is a shorter twin recording, which we already know can only come from one unique message.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Stick the matching first letter back on the front, and both full messages are proven identical down to the very last character.",
                    },
                ],
            },
        ],
    },
    "XE09-T2": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "skeptical",
                "text": "Wait—can a compression codebook ever make a text file BIGGER than just typing it out normally? That sounds completely backwards!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "amused",
                "text": "It sure can! Imagine giving your best friend a twelve-syllable nickname and saving the short one-syllable nickname for a cousin you see once a decade. Every text you send gets longer instead of shorter.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "focused",
                "text": "That happens in real software too! If you compress a Spanish email or a weird log file with a table tuned for English novels, common symbols get stuck with huge codes and the file balloons.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "The beauty of this theorem is that it acts like an itemized bill: every single wasted bit comes either from a poorly matched nickname table or from leaving empty slots unused in your code tree.",
            },
        ],
        "interactive_qa": [
            {
                "question": "What are the two ways a codebook wastes space?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "You mentioned an itemized bill—what are the exact two charges on it?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Charge one is mismatch: giving short codes to rare letters and long codes to frequent ones. Charge two is leaving unused branches sitting empty in your tree instead of tightening codes to fill the space.",
                    },
                ],
            },
            {
                "question": "What do real zip tools do when a file grows instead of shrinking?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Smart compressors check the bill before saving! If the compressed version turns out heavier than the original, tools like zip and web compression just shrug and store the plain uncompressed bytes instead.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "playful",
                        "text": "It is like folding clothes for a suitcase—if your fancy origami fold somehow takes up more room than laying the shirt flat, just lay it flat!",
                    },
                ],
            },
            {
                "question": "How close can a good codebook get to the absolute best limit?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "When your table actually matches the message well, how much overhead is still left?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "triumphant",
                        "text": "Less than one tiny extra bit per letter! Because you have to pick whole-number code lengths, you might round up slightly, but an optimal tree always hugs the theoretical floor within a single bit.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "First, adding individual codeword lengths shows that savings versus 8-bit ASCII turn negative precisely "
            "when average codeword length exceeds 8. Next, normalizing the Kraft weights 2^(−ℓ_a) into a valid "
            "probability distribution Q decomposes the excess L_avg − H(P) cleanly into two non-negative terms—KL "
            "mismatch D_KL(P ∥ Q) plus incomplete-tree waste log₂(1/Z)—establishing both the Shannon lower bound and "
            "the H(P) + 1 upper bound."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Because concatenating codewords adds their lengths directly, total encoded bits equal ∑ f_a · ℓ_a, "
                    "and savings compared to 8-bit ASCII equal 8N − L_tot = ∑ f_a(8 − ℓ_a). Dividing by N shows that "
                    "savings go negative if and only if the average codeword length exceeds 8 bits."
                ),
                "why_needed": (
                    "This gives an exact algebraic criterion for when compression expands a file, showing why signed "
                    "savings tracking is essential in production codecs."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Checking whether you beat plain text is just like comparing grocery receipts—add up what each letter costs now versus its flat eight-bit sticker price.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "So if your average letter ends up costing more than eight bits, your savings dip into the red and the file actually got heavier!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "By Kraft's inequality, the code's Kraft sum Z = ∑ 2^(−ℓ_a) is at most 1, so dividing each term by Z "
                    "creates a genuine probability distribution q_a = 2^(−ℓ_a)/Z that sums to 1. Taking negative base-2 "
                    "logarithms rewrites each codeword length exactly as ℓ_a = −log₂(q_a) − log₂(Z)."
                ),
                "why_needed": (
                    "Rewriting lengths in terms of a true probability distribution Q and a leftover slack factor Z is "
                    "the key bridge that exposes hidden mismatch and unused tree capacity."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Every codebook secretly describes the kind of message it was expecting—short codes mean 'I expect this letter a lot.' Here we turn those code lengths back into the codebook's secret guess, while noting any leftover unused slots.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Once you see what the codebook was expecting, you can compare its guess head-to-head against the real message!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Substituting ℓ_a = −log₂(q_a) − log₂(Z) into L_avg − H(P) = ∑ p_a(ℓ_a + log₂ p_a) separates the "
                    "sum into ∑ p_a log₂(p_a / q_a) plus log₂(1/Z). The first piece is by definition the KL divergence "
                    "D_KL(P ∥ Q), and the second is the tree-incompleteness penalty."
                ),
                "why_needed": (
                    "This exact algebraic split turns vague 'overhead' into two crisp, independent sources of wasted "
                    "bits that engineers can diagnose separately."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Ooh, that is where the two-line bill appears! One line for guessing the wrong frequencies, and a second line for leaving empty shelves in the code cabinet.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly—nothing is hidden in fine print! Every single extra bit lands cleanly on one of those two lines.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Using the tangent inequality ln(x) ≤ x − 1 proves D_KL(P ∥ Q) ≥ 0, while Z ≤ 1 ensures 1/Z ≥ 1 "
                    "and thus log₂(1/Z) ≥ 0. Since both pieces of the excess are non-negative, L_avg − H(P) ≥ 0, "
                    "proving no prefix code can beat Shannon entropy H(P)."
                ),
                "why_needed": (
                    "Confirming that neither penalty term can ever go negative seals the fundamental lower bound: you "
                    "cannot cheat entropy with a clever tree."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Because neither line on the bill can ever be a refund—both mismatch and wasted space are always zero or higher—you can never pay less than the true baseline cost.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "You can shrink both penalties right down toward zero, which is what good compression does, but you can never break through the floor.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Choosing integer lengths ℓ_a* = ⌈−log₂ p_a⌉ satisfies Kraft's inequality (since 2^(−ℓ_a*) ≤ p_a "
                    "sums to ≤ 1) and stays strictly below −log₂ p_a + 1 for every symbol, giving average length "
                    "strictly under H(P) + 1. Because Huffman's tree is optimal among all prefix codes, its average "
                    "length is at most this ceiling code's average length."
                ),
                "why_needed": (
                    "Having proved you cannot beat H(P), this final step proves you do not fall far above it either—an "
                    "achievable prefix code always lives inside the narrow 1-bit strip [H(P), H(P) + 1)."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Even a simple 'round every ideal length up to the next whole number' recipe wastes less than one bit per character—and the best possible tree is guaranteed to tie or beat that!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "So our compression cost is squeezed snugly between the theoretical floor and just one bit above it. That feels super reassuring!",
                    },
                ],
            },
        ],
    },
    "XE09-C1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Hannah, once you already have your codebook, encoding a message sounds dead simple—just glue each letter's code onto the end, right? How could anyone mess up the speed of that?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "amused",
                "text": "Oh, programmers fall into that trap all the time! If you keep tacking new bits onto an old string one piece at a time, the computer copies the ENTIRE message built so far over and over again.",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Like copying your whole diary onto a fresh notebook page from page one every single time you add a new sentence! By chapter ten, your hand falls off.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "Instead, if you keep a tiny direct slot for each letter and reserve one clean notebook page sized up front, you write every output bit exactly once—literally as fast as physically possible.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why is adding pieces one by one so slow?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "skeptical",
                        "text": "Wait, why does the computer recopy the whole string instead of just writing at the end?",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "In many languages, text strings are carved in stone once created. Adding one more piece forces the computer to allocate a brand-new block, copy everything old into it, and then append the new tiny piece—turning a quick job into millions of wasted copies.",
                    },
                ],
            },
            {
                "question": "How does a flat lookup table speed things up?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Think of a row of twenty-six cubbyholes labeled A through Z right in front of you. You never flip through pages or search a list—you reach straight into cubby H and grab its code in one motion.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Zero searching, zero pointer chasing—just instant direct access for every single letter in the file.",
                    },
                ],
            },
            {
                "question": "Can any encoder ever run faster than linear time in the output?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "Could a clever algorithm somehow beat writing every bit once?",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "amused",
                        "text": "Not if you actually want the finished file! Even the fastest writer in the world still has to put pen to paper at least once for every bit that needs to appear in the output.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "This corollary tallies every memory read and write performed by a flat-table, preallocated-buffer encoder. "
            "Because indexing the codebook visits each codeword bit once and encoding writes each output bit once into "
            "contiguous memory, total work is Θ(L_Σ + L), matching the unavoidable Ω(L) lower bound for writing an "
            "L-bit result."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Building the lookup array reads each of the K codebook entries once and stores it in its direct "
                    "alphabet slot. Touching every bit across all K codewords takes Θ(L_Σ) time and space, where L_Σ "
                    "is the combined length of the codebook."
                ),
                "why_needed": (
                    "Accounting for setup cost ensures we do not hide expensive preprocessing—even reading the codebook "
                    "scales strictly linearly with its own size."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "First you stock your twenty-six cubbyholes with their labels—you look at each code strip once as you drop it into its slot.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "One quick setup pass, and every letter's code is parked right at your fingertips.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "For each of the N symbols in the input message, the encoder indexes the flat table in O(1) time "
                    "and copies that symbol's ℓ bits once into the next free region of a preallocated contiguous "
                    "buffer. No earlier bits are ever moved or recopied."
                ),
                "why_needed": (
                    "Eliminating repeated string reallocations prevents quadratic O(NL) blowup and ensures every "
                    "character does only work proportional to its own codeword length."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So you just grab each code from its cubby and lay it down neatly at the end of one long roll of paper!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Exactly—nothing already written on the roll ever gets touched again, saving millions of pointless copies on big files.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Summing the copied bits over all N symbols yields exactly L = ∑ ℓ ≥ N total writes, making total "
                    "runtime and space Θ(L_Σ + L). Since any encoder must spend at least Ω(L) operations merely to "
                    "emit the L-bit output stream, this bound is asymptotically unbeatable."
                ),
                "why_needed": (
                    "Comparing our upper bound against the unavoidable output lower bound proves we have reached true "
                    "asymptotic optimality, not merely a fast heuristic."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "If the final message has a hundred thousand bits, you have to write at least a hundred thousand bits—and our method writes each one exactly once.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "You literally cannot beat 'touch every brick once and set it down in place!'",
                    },
                ],
            },
        ],
    },
    # ==================== XE10 ====================
    "XE10-T1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Suppose somebody hands you a giant list of ten thousand codes and asks if any one code secretly starts another. Do you really have to compare every single pair against every other pair?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Not even close! Just put the list in dictionary order first. Think of a real dictionary: if both 'cat' and 'caterpillar' are in the book, could any unrelated word ever sneak between them without also starting with 'cat'?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "awe",
                "text": "Whoa—of course not! Anything sitting alphabetically between 'cat' and 'caterpillar' has to begin with 'cat' too, like 'catch' or 'catalog'. So 'cat' collides right away with its very next neighbor!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "That turns a slow, tangled web of millions of cross-checks into one breezy stroll down a sorted shelf, peeking only at side-by-side neighbors.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does alphabetical order trap collisions next to each other?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "Even if two clashing codes start out far apart in the sorted list, why must there still be a next-door clash?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because every word squeezed between a shorter word and its longer extension gets trapped inside that same starting prefix! So the shorter word is guaranteed to clash immediately with the entry standing right beside it.",
                    },
                ],
            },
            {
                "question": "What if the exact same code appears twice in the list?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Sorting catches duplicates even more easily! Identical words always end up standing shoulder to shoulder in alphabetical order, so checking neighbors catches exact copies right alongside prefix overlaps.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Two birds with one stone—one neighbor check handles both twins and overlapping starts!",
                    },
                ],
            },
            {
                "question": "How does this connect to drawing a branching code tree?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "On a branching tree, a clean codebook puts every single symbol at its own dead-end leaf, with nobody parked at an intersection along the way. A neighbor clash in the sorted list is the exact mirror image of finding someone stopped at a tree fork.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Best part: you get that full tree guarantee without ever building a single tree branch in memory!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "The theorem proves a three-way equivalence among: (1) having no prefix conflict anywhere, (2) every "
            "codeword landing on a unique leaf of the binary trie, and (3) having no prefix conflict between adjacent "
            "entries after lexicographic sorting. The key step is a lexicographic sandwich contradiction showing any "
            "distant prefix pair forces the shorter word to prefix its immediate sorted neighbor."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "To prove (1) ⇔ (2), note that a conflict w_i ⪯ w_j with i ≠ j occurs either when two entries are "
                    "identical (placing multiplicity μ ≥ 2 on one trie node) or when w_i properly prefixes w_j "
                    "(making w_i an internal trie node that still carries a terminal codeword). Conversely, any node "
                    "with multiplicity ≥ 2 or any terminal internal node directly produces a conflicting pair."
                ),
                "why_needed": (
                    "This links the purely string-based definition of prefix-freeness to the geometric binary-tree "
                    "picture where valid codewords live strictly on distinct leaves."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Picture walking down a garden path of forks: a bad codebook either puts two mailboxes on the exact same spot, or puts one mailbox halfway down a path leading to another mailbox.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "So keeping every address cleanly at its own separate dead end is the exact same thing as avoiding overlapping starts!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "The implication (1) ⇒ (3) is immediate: if no pair of distinct entries in the codebook conflicts, "
                    "then in particular no adjacent pair (c_i, c_{i+1}) in the sorted array can conflict either."
                ),
                "why_needed": (
                    "To prove two conditions are equivalent, we must establish both directions—confirming that a valid "
                    "codebook can never trigger a false alarm during an adjacent scan."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "The easy direction first: if nobody in the entire room has a clashing name, then obviously no two people sitting next to each other clash either.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That guarantees our fast neighbor scan will never raise a bogus warning on a healthy codebook.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "For the reverse direction (3) ⇒ (1), first suppose two distinct sorted entries are equal: c_i = c_j "
                    "with p = min(i, j) < q = max(i, j). Because the list is sorted, c_p ≤ c_{p+1} ≤ c_q = c_p squeezes "
                    "c_{p+1} to equal c_p, exposing an immediate adjacent duplicate."
                ),
                "why_needed": (
                    "Handling exact duplicates separately keeps the main prefix-sandwich argument crisp and ensures "
                    "identical codewords can never hide far apart."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "If two cards in an alphabetized recipe box say 'chili', every card wedged between them also has to say 'chili'!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right—so the very next card is guaranteed to be a twin match right away.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Now suppose c_i is a strict prefix of c_j, which in lexicographic order forces i < j and places "
                    "the immediate neighbor c_{i+1} in the sandwich c_i ≤ c_{i+1} ≤ c_j. Note that c_{i+1} cannot be "
                    "a strict prefix of c_i, because a shorter prefix always sorts strictly before its extension."
                ),
                "why_needed": (
                    "Ruling out the case where c_{i+1} is shorter than c_i leaves only two possibilities: either c_i "
                    "prefixes c_{i+1}, or they disagree at some bit position inside c_i."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Look at the word sitting right between 'car' and 'carpet'. It cannot be 'ca', because 'ca' would have appeared BEFORE 'car' in the dictionary!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Nice—so the middle neighbor either starts with 'car' itself, or disagrees with 'car' somewhere inside those first three letters.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Suppose for contradiction that c_{i+1} first differs from c_i at position r ≤ |c_i|. Since "
                    "c_i ≤ c_{i+1}, we must have c_i[r] = '0' and c_{i+1}[r] = '1'; yet c_i prefixes c_j, so c_j "
                    "agrees with c_i through position r and therefore has c_j[r] = '0' < '1' = c_{i+1}[r], forcing "
                    "c_j < c_{i+1} and contradicting sortedness. Hence no such r exists and c_i ⪯ c_{i+1}."
                ),
                "why_needed": (
                    "This contradiction seals the hard direction (3) ⇒ (1): no hidden non-adjacent prefix collision "
                    "can ever slip past a single linear scan of sorted neighbors."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "If that middle word changed a letter early—say turning 'car' into 'cat'—then 'carpet' would belong BEFORE 'cat' in alphabetical order, breaking our sorted shelf!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Aha! So the shelf order traps the next neighbor into starting with 'car' too. No sneaky distant bug can escape!",
                    },
                ],
            },
        ],
    },
    "XE10-T2": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Okay, I buy that scanning sorted neighbors finds a conflict. But what if there are ten different bugs in the list—does the very first one you bump into have anything special about it?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Yes—and this is a lifesaver for testing and error messages! The very first clashing neighbor pair you hit is guaranteed to be the earliest alphabetical conflict in the entire file.",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Picture searching a sorted library shelf from left to right for misfiled overlapping labels. You do not have to inspect the rest of the aisle to wonder if a smaller pair is hiding further down—the first match wins automatically.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "So the checker can stop on the spot, report the exact canonical first culprit, and give every computer on Earth the exact same deterministic error report.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does it matter which conflict you report first?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "In automated tests and compilers, unpredictable error messages drive people crazy! If two computers report different bugs for the same broken file, nobody knows if the tool changed or broke.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Guaranteeing the globally earliest pair gives every user a rock-solid, reproducible diagnosis.",
                    },
                ],
            },
            {
                "question": "Can a word match something much later that beats its immediate neighbor?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "skeptical",
                        "text": "Wait—even if the first word is the smallest possible, could its partner further down the list somehow come alphabetically earlier than its next-door neighbor?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Impossible! Everything further down the sorted shelf is alphabetically larger than the neighbor standing right next door. And if a twin sits just before it, that twin would already have triggered an earlier alarm!",
                    },
                ],
            },
            {
                "question": "Does stopping early actually save work?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Big time! As soon as the scan trips over that very first neighbor clash, it can return right away without wasting time inspecting the rest of the sorted list.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "First match found, case closed—you get the best answer AND get to clock out early!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Let i* be the smallest index where adjacent sorted entries (c_{i*}, c_{i*+1}) conflict. The proof shows "
            "this pair is globally lexicographically minimal in two stages: first proving no conflict can have a "
            "smaller first word than c_{i*}, and then proving that among conflicts starting with c_{i*}, none can "
            "have a smaller second word than c_{i*+1}."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Assuming the codebook is not prefix-free, Theorem XE10-T1 guarantees that at least one adjacent "
                    "conflict exists, so the smallest such index i* is well-defined and (c_{i*}, c_{i*+1}) belongs to "
                    "the conflict set. We then pick an arbitrary conflict (a, b) = (c_p, c_q) with p ≠ q and c_p ⪯ c_q "
                    "to compare against it."
                ),
                "why_needed": (
                    "To prove global minimality, we must confirm our candidate pair exists and pit it against every "
                    "possible competing conflict pair, adjacent or not."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "We pick the very first clashing neighbor pair our scan spots, and invite any other clashing pair from anywhere on the shelf to step up and try to beat it.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "A fair head-to-head match—if no challenger can beat our first hit, it wears the crown!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "For the first coordinate, if c_p = c_q then r = min(p, q) yields an adjacent duplicate "
                    "c_r = c_{r+1}, forcing r ≥ i* and c_{i*} ≤ c_r = a. If instead c_p strictly prefixes c_q, the "
                    "sandwich proof from XE10-T1 gives c_p ⪯ c_{p+1}, forcing p ≥ i* and c_{i*} ≤ c_p = a; hence "
                    "c_{i*} is the unique minimum first coordinate a*."
                ),
                "why_needed": (
                    "Lexicographic comparison checks the first component before the second, so locking down a* = c_{i*} "
                    "immediately eliminates every competitor whose first word is strictly larger."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Any challenger pair automatically creates an adjacent clash right at its own starting word—which cannot appear earlier than our very first alarm!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "So no competing pair can ever have an alphabetically earlier first word than the one we just found.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Next, consider any competing conflict (c_p, c_q) whose first word ties our winner: c_p = c_{i*}. "
                    "If p were strictly less than i*, sortedness between p and i* would force c_p = c_{p+1}, creating "
                    "an adjacent conflict before i* and contradicting minimality of i*; therefore p ≥ i*."
                ),
                "why_needed": (
                    "Pinning p at or after i* restricts where the partner index q can sit relative to i* + 1, setting "
                    "up the second-coordinate comparison."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "What if a challenger ties on the first word? Could it sneak in earlier on the shelf?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "No way—if an identical copy sat earlier on the shelf, it would already have bumped into a twin before we ever reached our first hit!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Finally, compare second words: if q > p, then q ≥ i* + 1 so sortedness gives c_{i*+1} ≤ c_q = b. "
                    "If instead q < p, then c_p ⪯ c_q combined with sortedness c_q ≤ c_p forces exact equality "
                    "c_q = c_p = c_{i*}, which also forces c_{i*+1} = c_{i*} = b; in every case (c_{i*}, c_{i*+1}) ≤ (a, b)."
                ),
                "why_needed": (
                    "This closes the subtle duplicate-index case q < p and proves that halting at the very first "
                    "adjacent conflict always returns the globally minimal witness."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Whether the challenger's second word stands after ours or is an exact twin standing beside it, it can never come alphabetically before our immediate neighbor!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That wraps it up cleanly—stop at the very first clash you see, and you have the exact earliest bug in the entire codebook.",
                    },
                ],
            },
        ],
    },
    "XE10-T3": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "skeptical",
                "text": "Hold on—I keep hearing about this magic budget test where you just check code lengths. If the lengths fit the budget, doesn't that mean my actual codes are automatically safe?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "dramatic",
                "text": "Careful! That is one of the sneakiest traps in the whole subject. Picture two cars pulling into a huge empty parking lot: there is PLENTY of room in the budget—yet one driver can still park right across the other car's bumper!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "amused",
                "text": "Haha, yes! Choosing the codes zero and zero-zero leaves a quarter of the parking lot totally open, yet zero still crashes right into the front of zero-zero.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "The length budget only promises that a conflict-free arrangement EXISTS somewhere—it does not guarantee the specific codes you picked avoided colliding. To verify actual strings, you still need that fast sort-and-scan check.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Then what IS the length budget test good for?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "If the budget test cannot bless my actual codewords, why do engineers use it so much?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Two huge reasons! First, it works as an instant bouncer—if your lengths blow the budget, no arrangement on Earth can save them. Second, if they pass, canonical builders can automatically assign safe, non-overlapping codes for you.",
                    },
                ],
            },
            {
                "question": "Why does a short code eat up more of the tree budget than a long code?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "excited",
                        "text": "Imagine slicing a birthday cake in half, then quarters, then eighths. Claiming a one-bit code claims an ENTIRE half of the cake—nobody else can ever touch any slice inside that half!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Every extra bit you add cuts your slice in half, leaving more room on the plate for everyone else.",
                    },
                ],
            },
            {
                "question": "How fast is sorting and checking the actual strings?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Super fast! Sorting the list takes almost no time even for thousands of codes, and the final neighbor sweep touches every character just once in tight, cache-friendly memory.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "So you get ironclad verification of real codewords at practically no extra cost.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "First, embedding a prefix-free codebook into a full binary tree of depth L counts disjoint leaf "
            "territories to prove Kraft's inequality is necessary. Next, the concrete counterexample {'0', '00'} "
            "proves Kraft's inequality is not sufficient for an arbitrary pre-chosen set of strings, followed by an "
            "exact accounting of the sort-and-scan verifier's runtime and memory."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Place every codeword w_i inside the full binary tree of maximum depth L = max |w_i|, which has "
                    "exactly 2^L leaves at the bottom level. A codeword of length |w_i| sits at depth |w_i| and "
                    "controls a subtree containing exactly 2^(L − |w_i|) leaves at depth L."
                ),
                "why_needed": (
                    "Projecting every codeword down to a common bottom level converts variable-length codes into "
                    "comparable leaf counts that can be added directly."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Imagine every code claiming its own block of apartments on the bottom floor of a branching building—the higher up you claim a hallway, the more bottom-floor doors belong exclusively to you!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Counting everyone in the same bottom-floor units makes it super easy to add up how much building space they used.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "By Theorem XE10-T1, prefix-freeness guarantees that no codeword lies in the subtree of another, "
                    "so the K sets of bottom-level leaves are pairwise disjoint. Their combined leaf count cannot "
                    "exceed the total 2^L leaves available, and dividing ∑ 2^(L − |w_i|) ≤ 2^L by 2^L yields Kraft's "
                    "inequality ∑ 2^(−|w_i|) ≤ 1."
                ),
                "why_needed": (
                    "Disjointness is what prevents double-counting leaves and proves that every valid prefix-free "
                    "codebook must respect the Kraft budget."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Because no two codes can share the same bottom-floor doors, the doors they claim cannot add up to more doors than the building actually has!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Divide by the building size, and out pops the famous budget rule: all claimed shares of the pie add up to at most one whole pie.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "To prove Kraft's condition is insufficient for verifying pre-chosen strings, inspect W = {'0', '00'}. "
                    "Its Kraft sum is 2^(−1) + 2^(−2) = 3/4 ≤ 1, yet '0' is a prefix of '00', so the codebook is "
                    "invalid despite passing the length test."
                ),
                "why_needed": (
                    "A single explicit counterexample decisively separates 'lengths can support a valid code' from "
                    "'these specific strings are prefix-free', preventing buggy validators."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "That tiny pair—just zero and double-zero—only asks for three-quarters of the cake, yet both people grabbed the exact same half!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Never trust a budget check alone to inspect someone else's finished codes—always check for actual overlaps!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Comparing two strings of length at most L costs O(L), so sorting K codewords takes O(KL log K) "
                    "worst-case time. Afterwards, the single adjacent scan compares neighboring strings across total "
                    "input size M = ∑ |w_i| in O(M) time using Θ(M) contiguous memory."
                ),
                "why_needed": (
                    "Pinning down both the sort cost and linear scan cost confirms why sort-and-scan beats quadratic "
                    "O(K²L) pairwise comparison and avoids heavy pointer-based tries."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Sorting the list and walking past each neighbor once stays snappy and lean—no tangled spiderweb of memory pointers needed.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Clean math, simple code, and zero chance of a hidden overlap sneaking through.",
                    },
                ],
            },
        ],
    },
    # ==================== M01 ====================
    "M01-L1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Samir, if I want to know the total size of a compressed file, do I have to build the whole branching code tree first, measure how deep every single letter sits, and multiply everything out?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Nope! There is a delightful accounting shortcut! Imagine packing souvenirs into boxes: first tape two tiny boxes together and weigh the bundle, then tape that bundle to another box and weigh it again, all the way up to one big shipping crate.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "awe",
                "text": "Wait—if you simply add up the scale reading every single time you tape two bundles together, that sum equals the exact total bit cost of the entire file without ever drawing a tree!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "Why? Because every time a souvenir gets taped into a bigger box, its weight gets counted once more—so the number of times it hits the scale is literally how many layers deep it sits!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does adding merge weights give the same answer as counting depths?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "It feels like magic that two totally different sums produce the exact same number—how do they match?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Just count the same items two ways! Suppose a letter gets folded into three combined bundles on its way to the top. Each bundle includes its count once, so it gets tallied three times—the exact same as multiplying its count by a depth of three.",
                    },
                ],
            },
            {
                "question": "Does this shortcut work for ANY binary tree, not just Huffman?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Yes! It holds for every full binary tree ever drawn—whether optimal or terribly lopsided. Every leaf passes through exactly as many parent junctions as steps from the root.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "In software, that means when you only need to score the exact optimal compressed size, you never have to allocate a single tree node or pointer!",
                    },
                ],
            },
            {
                "question": "How many merges happen in total for a given number of symbols?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "If I start with six different letters, how many times do I combine pairs before only one tree is left?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Always one fewer than the number of letters! Every merge turns two piles into one, dropping the pile count by one—just like a six-team knockout tournament always needs five matches to crown one champion.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "The proof uses classic double counting on the ancestor-leaf relationship in a binary tree. Summing the "
            "weights of all internal nodes counts each leaf's frequency once for every proper ancestor above it, and "
            "since a leaf at depth d_T(i) has exactly d_T(i) proper ancestors, swapping the summation order yields "
            "the exact weighted path length W(T)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "For any internal node v in I(T) and any leaf i, leaf i belongs to the subtree leaves(v) if and "
                    "only if v is a proper ancestor of i. This pairs each leaf-frequency contribution inside w(v) "
                    "one-to-one with an ancestor-descendant pair (v, i)."
                ),
                "why_needed": (
                    "Establishing this exact bijection between subtree membership and proper ancestry is what lets us "
                    "regroup the double sum cleanly by leaves instead of by internal nodes."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Think of a family tree: saying 'Maya sits in Grandma's branch' means the exact same thing as saying 'Grandma is an ancestor above Maya.'",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Two ways of describing the exact same connection—which sets us up to tally the room from the opposite angle!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "In a tree there is a unique simple path from the root down to any leaf i, consisting of d_T(i) "
                    "edges. Every vertex along that path except leaf i itself is a proper internal ancestor, so leaf i "
                    "has precisely d_T(i) proper ancestors."
                ),
                "why_needed": (
                    "Counting the exact number of proper ancestors connects a leaf's codeword bit length d_T(i) "
                    "directly to how many internal merge sums include its frequency f_i."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Walk from the top of the tree down to any letter: every single fork you pass through adds one bit to its code AND adds one parent box above it.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "So a letter four steps down sits inside exactly four nested parent boxes—no more, no fewer.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Expanding each internal node weight as w(v) = ∑_{i ∈ leaves(v)} f_i and exchanging the order of "
                    "summation gives ∑_{v ∈ I(T)} w(v) = ∑_{i=1}^N f_i · (number of proper ancestors of i) = "
                    "∑_{i=1}^N f_i d_T(i) = W(T)."
                ),
                "why_needed": (
                    "This single algebraic swap proves the core identity—showing that summing internal weights is "
                    "mathematically identical to computing the full weighted bit length."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Instead of adding up each shipping box one by one, we ask each individual souvenir how many boxes it rode inside—and the grand total cannot change!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Same numbers, just added down the columns instead of across the rows.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Every full binary tree on N leaves contains exactly N − 1 internal nodes, and in Huffman's "
                    "algorithm their weights are precisely the N − 1 merge sums s₁, ..., s_{N−1}. Applying the "
                    "identity directly gives W(T_Huff) = ∑_{k=1}^{N−1} s_k."
                ),
                "why_needed": (
                    "Specializing the general tree identity to Huffman's merge sums allows fast code-cost calculators "
                    "to compute the exact minimum compressed size with pure arithmetic and zero tree construction."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Every time Huffman merges the two lightest symbols, just add that merge sum onto a running tally—when one pile remains, that tally IS the exact optimal bit count!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Zero tree nodes, zero pointers, and the exact right answer down to the very last bit.",
                    },
                ],
            },
        ],
    },
    "M01-T1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "skeptical",
                "text": "Hold on—Huffman's recipe just grabs the two rarest letters, glues them together, and repeats without ever looking ahead! How can such a shortsighted greedy move possibly beat every clever global design?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Imagine organizing a kitchen pantry where the highest, hardest-to-reach top shelf holds two jars. Would you EVER keep your everyday salt and coffee up there while your fancy once-a-year saffron sits on the counter?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "playful",
                "text": "Of course not! Swapping the rare saffron up to the top shelf and pulling the daily coffee down saves climbing the step-stool every morning—it can only help, never hurt!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Once the two rarest symbols sit side-by-side on the deepest shelf, you can tape them into one combined jar and repeat the exact same logic on a smaller pantry until the whole optimal tree builds itself.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why must the deepest shelf always have a pair of siblings?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "What if the single deepest letter in the best tree sits all alone with no twin beside it?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "excited",
                        "text": "That could never be the best tree! If a branch only leads to one letter, you could snip out that pointless extra turn, move the letter one step closer, and immediately make the code shorter for free.",
                    },
                ],
            },
            {
                "question": "What if there is a tie for the two rarest symbols?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Ties do not break anything! If two symbols have the exact same frequency, swapping them leaves the total bit cost completely unchanged—different valid trees can achieve the exact same optimal bit total.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "That is why multiple optimal Huffman trees can exist, all tied for first place on total compressed size.",
                    },
                ],
            },
            {
                "question": "Why does taping two letters into one combined symbol keep the rest optimal?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "After I merge the two rarest letters into one bundle, how do I know the best tree for the smaller list produces the best tree for the original list?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because opening that bundle back up into two twins always adds the exact same fixed cost—one extra bit for each of the two rarest letters—no matter what the rest of the tree looks like! So minimizing the smaller tree automatically minimizes the big tree.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Huffman's optimality theorem rests on two classical pillars: an exchange argument and contraction "
            "induction. First, starting from any optimal tree T, we swap the two rarest symbols x and y onto a "
            "deepest sibling pair without increasing cost; then we contract that sibling pair into a single leaf "
            "of weight f_x + f_y, proving that exact optimality passes down to N − 1 symbols by induction."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "In any optimal tree T, every internal node must have two children—otherwise bypassing a "
                    "single-child node lifts every descendant leaf up by one level and strictly lowers W(T) since "
                    "all frequencies f_i > 0. Consequently, any leaf u at maximum depth d_max must have a sibling v "
                    "that is also a leaf at depth d_max (assume f_u ≤ f_v without loss of generality)."
                ),
                "why_needed": (
                    "This guarantees that a deepest sibling leaf pair (u, v) actually exists in every optimal tree, "
                    "giving us concrete target seats to move x and y into."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "If a hallway only had one door at the end, you would knock down the extra doorway and shorten the walk! So in any truly optimal tree, the very deepest spot always holds a pair of side-by-side neighbors.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Aha—there is always a deepest bunk bed waiting with two spots side by side!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Let x and y be two symbols of minimum frequency (f_x ≤ f_y), and swap x with u to form tree T₁. "
                    "The exact cost change is W(T₁) − W(T) = (f_u − f_x)(d_T(x) − d_max), which is ≤ 0 because "
                    "f_u − f_x ≥ 0 and d_T(x) − d_max ≤ 0."
                ),
                "why_needed": (
                    "Proving the first swap cannot raise the cost lets us place the single rarest symbol x at maximum "
                    "depth while preserving global optimality."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Swap the rarest item up to the highest shelf and bring the busier item down—a lighter weight moves farther while a heavier weight moves closer, so your total effort can only drop or stay tied!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Not a single bit lost—if anything, it is an upgrade!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Next swap y with v inside T₁ to form T*; because x took u's seat, v remained untouched at depth "
                    "d_max, and f_y ≤ f_v while d_{T₁}(y) ≤ d_max. Therefore W(T*) − W(T₁) = (f_v − f_y)(d_{T₁}(y) − "
                    "d_max) ≤ 0, yielding an optimal tree T* in which x and y are deepest siblings."
                ),
                "why_needed": (
                    "Completing the second swap without disturbing x proves the greedy-choice property: there always "
                    "exists an optimal tree that merges the two rarest symbols first."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Now do the exact same harmless swap for the second-rarest item into the bunk right beside the rarest one—leaving our first placement totally undisturbed!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Just like that, we reshaped an unknown optimal tree so the two rarest items sit right together as twins, without paying a single extra bit.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Contracting sibling leaves x and y in any tree T into a single merged leaf z of weight f_x + f_y "
                    "reduces the depth of x and y by exactly 1 while leaving every other leaf's depth unchanged. "
                    "Hence the weighted path lengths satisfy the exact shift W(T) − W(T') = f_x + f_y."
                ),
                "why_needed": (
                    "Showing that the cost gap between the N-symbol tree and the contracted (N − 1)-symbol tree is "
                    "the fixed constant f_x + f_y establishes exact optimal substructure."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "When we glue those two deepest twins into one parent box, every other letter in the tree stays put—only those two move one step closer to the front!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "So the difference in cost is literally just their combined count, every single time.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "For the induction on N, expanding an optimal tree for the reduced frequency list F' proves "
                    "W*(F) ≤ W*(F') + f_x + f_y, while contracting T* proves the opposite inequality W*(F) ≥ W*(F') + "
                    "f_x + f_y. Equality holds at every merge, and induction together with M01-L1 yields W*(F) = ∑ s_k."
                ),
                "why_needed": (
                    "Proving inequalities in both directions confirms that solving the smaller subproblem optimally "
                    "recovers the exact global minimum for all N symbols."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Because shrinking cannot beat the smaller optimum and growing cannot miss the bigger optimum, the two values lock together in exact equality!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Follow that domino chain all the way down to two symbols, and Huffman's simple greedy recipe is crowned unbeatable for any size alphabet.",
                    },
                ],
            },
        ],
    },
    "M01-T2": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Hannah, whenever people build a Huffman tree, they usually reach for a fancy priority queue to keep finding the two smallest items. Is there really an even simpler way once the letters are sorted?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Yes—and it feels like discovering a hidden express lane! Put the sorted original letters in one line, and put every newly merged bundle at the back of a second line.",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "awe",
                "text": "Wait—don't you have to re-sort the second line as new bundles arrive?!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Never! Every new bundle is automatically at least as heavy as the bundle created right before it, so the second line stays neatly sorted all by itself—you just peek at the two front spots and pick the lighter one!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the second line stay sorted automatically?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "skeptical",
                        "text": "How can we be sure a later merge never produces a lighter bundle than an earlier merge?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because at each round you always pick the two lightest items left anywhere! That means every item still waiting—including the brand-new heavier bundle you just made—is at least as heavy as the pair you just used. So the next two winners can only add up to the same or more.",
                    },
                ],
            },
            {
                "question": "How fast is the two-line trick compared to a priority heap?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Once your frequencies are sorted—or if they arrive already sorted—the two-queue merge runs in strict linear time! Instead of sifting items up and down a heap tree every step, each pick is just one quick glance at two front elements.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "playful",
                        "text": "Like checking the front of two checkout lines instead of scanning the entire supermarket!",
                    },
                ],
            },
            {
                "question": "Does it matter whether weights could be zero?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Good catch! Every active symbol in a message appears at least once, so weights are positive and every merged bundle strictly outgrows its pieces. Even non-negative weights still keep the queue non-decreasing, because the sum of two numbers is never smaller than either one.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Simple, rock-solid, and zero extra sorting work along the way.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "The proof establishes that the sequence of Huffman merge sums s₁, s₂, ..., s_{N−1} is automatically "
            "non-decreasing by tracking the lower bound on all remaining pool weights after each step. Because "
            "newly created merged weights always arrive in sorted order, storing them in a plain FIFO queue "
            "replaces the heap with two constant-time front comparisons per merge, achieving Θ(N) merge time."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "At merge step k, the algorithm removes the two minimum weights a_k ≤ b_k from the active pool "
                    "A_{k−1} and forms s_k = a_k + b_k. Because every input frequency is strictly positive, the merged "
                    "sum satisfies s_k = a_k + b_k > b_k ≥ a_k."
                ),
                "why_needed": (
                    "Showing that the newly created sum is larger than both removed weights confirms that inserting "
                    "s_k back into the pool cannot create a new element smaller than b_k."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Take the two lightest boxes in the room and tape them together. Since every box weighs something, the taped pair is automatically heavier than either box was alone!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Of course—combining two positive weights always moves you up the scale, never down.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Every item left untouched in A_{k−1} \\ {a_k, b_k} was not smaller than the second minimum b_k, "
                    "so all leftover elements are ≥ b_k. Combining that fact with s_k > b_k proves that every single "
                    "element in the updated pool A_k is at least b_k."
                ),
                "why_needed": (
                    "Raising the entire floor of the remaining pool to b_k bounds the next round's minimums before we "
                    "even look at which specific items they are."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Since we pulled out the two lightest items in the room, everybody still standing in the room—plus the brand-new heavier bundle—must weigh at least as much as our second pick!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "The floor of the entire room just stepped upward in one clean motion.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "At step k + 1, the algorithm extracts the two smallest weights a_{k+1} ≤ b_{k+1} from A_k. Since "
                    "every element of A_k is at least b_k, we immediately obtain a_{k+1} ≥ b_k ≥ a_k and b_{k+1} ≥ b_k."
                ),
                "why_needed": (
                    "Bounding both of the next round's picks individually from below sets up the direct one-line sum "
                    "comparison against s_k."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So in the next round, even the lightest pick beats our previous first pick, and the second pick beats our previous second pick!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly—both pieces of the next pair are guaranteed to match or outdo the previous pair.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Adding the two inequalities yields s_{k+1} = a_{k+1} + b_{k+1} ≥ a_k + b_k = s_k, proving merged "
                    "weights arrive in non-decreasing order. Hence a simple FIFO queue Q₂ stays sorted automatically, "
                    "each extraction compares at most two queue heads in O(1), and all N − 1 merges finish in Θ(N) time."
                ),
                "why_needed": (
                    "Monotonicity of Q₂ is the exact invariant that makes Van Leeuwen's two-queue algorithm both "
                    "provably exact and strictly linear once the initial weights are sorted."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Put every fresh bundle at the back of queue two, and it lands in sorted order for free—so grabbing the next smallest item just compares the front of queue one against the front of queue two!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "No heap sifting, no sorting after the start—just two tidy lines moving straight forward.",
                    },
                ],
            },
        ],
    },
    # ==================== M02 ====================
    "M02-L1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Samir, I saw that canonical codes are built by a super simple 'add one, then double' rule. What on Earth is that rule actually doing visually?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Picture laying colorful floor tiles along a one-yard wooden ruler from left to right! A length-one code is a half-yard tile, a length-two code is a quarter-yard tile, and a length-three code is an eighth-yard tile.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "Every time you place the next tile flush against the right edge of the previous tile with zero gaps, its starting mark on the ruler is literally the canonical codeword written as a binary fraction!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "That is why that tiny 'add one and shift left' formula works like magic in zip and image decoders—it is just sliding smoothly to the exact right edge of the last tile!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does shifting left match shrinking the tile size?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "When the next code is one bit longer than the last one, why do we double the number after adding one?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Think of switching from quarter-inch ruler marks to eighth-inch marks! The exact same spot on the ruler—say three-quarters—is six-eighths when measured in smaller ticks, so doubling simply converts your current edge into the finer tick marks.",
                    },
                ],
            },
            {
                "question": "Why do we sort code lengths from shortest to longest first?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Big tiles align neatly on coarse grid marks! Laying the big half-yard and quarter-yard tiles first guarantees every smaller tile lands flush on an exact binary grid line with zero awkward overhangs or wasted slivers.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "playful",
                        "text": "Just like packing a moving truck—load the big square crates neatly against the left wall first, then tuck the smaller boxes cleanly beside them!",
                    },
                ],
            },
            {
                "question": "What happens when all the tiles fill the entire ruler?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "If my lengths add up to one full yard, where does the final tile end?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "triumphant",
                        "text": "Right on the exact one-yard mark with zero millimeter left over—meaning every single binary path in the code tree is spoken for!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Using simple mathematical induction on the sorted symbol index i, this lemma proves that scaling each "
            "canonical integer c_i by 2^(−ℓ_i) places its left endpoint at the exact cumulative Kraft sum of all "
            "earlier codewords and its right endpoint at the cumulative Kraft sum including codeword i. That means "
            "canonical tiles pack flush edge-to-edge along [0, 1) with zero gaps and zero overlaps."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "For the base case i = 0, the canonical rule sets c₀ = 0. Dividing by 2^(ℓ₀) gives left endpoint "
                    "0 (matching the empty sum of prior Kraft weights) and right endpoint (0 + 1)/2^(ℓ₀) = 2^(−ℓ₀)."
                ),
                "why_needed": (
                    "Anchoring the first tile flush at 0 on the unit interval ensures the entire flush tiling chain "
                    "starts cleanly at the left edge of [0, 1)."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Tile number one always starts right at the zero mark on the left end of our ruler, and reaches out by its exact tile width.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Clean start—no stray gap before the very first tile!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "For the inductive hypothesis, assume that after placing tile i − 1, its right endpoint "
                    "(c_{i−1} + 1)/2^(ℓ_{i−1}) equals the exact cumulative Kraft sum ∑_{j=0}^{i−1} 2^(−ℓ_j)."
                ),
                "why_needed": (
                    "Recording the exact right edge of the previous tile gives us the precise handoff position where "
                    "tile i must begin."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Suppose every tile we placed so far sat snugly edge-to-edge, so the right edge of the last tile tells us the exact total length covered so far.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Now all we need to check is that the 'add one and shift' rule drops the next tile right onto that exact edge!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Take the canonical recurrence c_i = (c_{i−1} + 1) · 2^(ℓ_i − ℓ_{i−1}) and divide both sides by "
                    "2^(ℓ_i). The 2^(ℓ_i) factors cancel cleanly, leaving c_i / 2^(ℓ_i) = (c_{i−1} + 1) / 2^(ℓ_{i−1}) = "
                    "∑_{j=0}^{i−1} 2^(−ℓ_j)."
                ),
                "why_needed": (
                    "This single cancellation proves that shifting left by ℓ_i − ℓ_{i−1} bits changes only the tick "
                    "resolution, keeping tile i's left edge glued seamlessly to tile i − 1's right edge."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Look how neatly the ruler scales cancel out! Adding one steps to the right edge of the old tile, and shifting left just switches the measurement to finer ticks—landing at the exact same spot!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Zero gap, zero overlap—the new tile clicks right against the old one like LEGO bricks!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Adding the new tile's width 2^(−ℓ_i) to both sides gives the right endpoint (c_i + 1) / 2^(ℓ_i) = "
                    "∑_{j=0}^{i} 2^(−ℓ_j). This advances the inductive invariant from i − 1 to i and completes the proof."
                ),
                "why_needed": (
                    "Establishing the right endpoint sets up both the next inductive step and the direct overflow and "
                    "disjointness proofs in M02-T1."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Tack on the new tile's width, and its far right edge equals the brand-new running total—ready for the next tile in line!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Four short lines of algebra turn an abstract bit-shifting formula into crystal-clear ruler geometry.",
                    },
                ],
            },
        ],
    },
    "M02-T1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Okay, I love the floor-tile picture! Does that tile rule automatically guarantee two things at once—that the codes never run out of bits AND never overlap each other?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Not just those two—a third bonus too! First, the tiles stay inside the one-yard ruler if and only if your code lengths stay within the length budget. Go even a hair over budget, and the last tile literally spills off the edge!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "Second, because every new tile sits strictly to the right of every earlier tile, no tile ever lands inside another—meaning no codeword can ever prefix another!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "And third, laying them strictly left-to-right guarantees the finished binary strings automatically come out in crisp alphabetical order from first to last.",
            },
        ],
        "interactive_qa": [
            {
                "question": "What does 'overflowing its width' look like in plain English?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "What actually happens if someone feeds impossible lengths into the canonical recipe?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "amused",
                        "text": "Imagine trying to fit two half-yard tiles plus a quarter-yard tile onto a one-yard shelf! The first two already fill the whole shelf, so when the third tile tries to count up, it needs three bits instead of two—spilling straight off the ruler!",
                    },
                ],
            },
            {
                "question": "Why does 'no nested tiles' mean 'no overlapping prefixes'?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Think of a tile as a postal zip code region on a number line: a shorter code covers a wider neighborhood, and adding more digits zooms in inside that same neighborhood. Two regions sitting completely side-by-side can NEVER have one code start with the other!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "That turns string prefixes into pure geometry—if two tiles do not touch, their prefixes cannot collide!",
                    },
                ],
            },
            {
                "question": "Why is having the codewords come out alphabetically sorted useful?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Sorted binary codes let decoders use tiny range checks instead of wandering through big tree structures in memory! You will see that pay off hugely in fast zip decoders.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "One tiny rule buys safety, validity, and sorted speed all in one stroke.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Building directly on the dyadic-prefix sum identity (M02-L1), this theorem proves three properties of "
            "canonical codewords simultaneously. Monotonicity of the cumulative Kraft sum equates zero bit-width "
            "overflow with Kraft's inequality, while strict left-to-right separation of dyadic tiles rules out "
            "tile nesting—proving both prefix-freeness and strict lexicographic ordering."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Since c_i is a non-negative integer, fitting in ℓ_i bits (c_i < 2^(ℓ_i)) is equivalent to "
                    "c_i + 1 ≤ 2^(ℓ_i), or (c_i + 1)/2^(ℓ_i) ≤ 1. By M02-L1 this right endpoint equals ∑_{j=0}^i "
                    "2^(−ℓ_j), which grows strictly with i and peaks at i = K − 1, so zero overflow holds everywhere "
                    "if and only if ∑_{j=0}^{K−1} 2^(−ℓ_j) ≤ 1."
                ),
                "why_needed": (
                    "This proves that checking whether canonical generation overflows is an exact, two-way equivalent "
                    "of Kraft's inequality—no valid length table ever overflows, and every invalid table must."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Each tile pushes our right edge strictly farther along the one-yard ruler, so the only way the last tile stays on the ruler is if all the tile widths add up to at most one yard!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Spilling over the one-yard mark is literally the exact same event as running out of bits in your code width!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "For indices a < b (so ℓ_a ≤ ℓ_b), codeword w_a prefixes w_b if and only if shifting c_b right "
                    "by ℓ_b − ℓ_a bits equals c_a, i.e. ⌊c_b / 2^(ℓ_b − ℓ_a)⌋ = c_a. Dividing by 2^(ℓ_a) translates "
                    "this identically into c_a/2^(ℓ_a) ≤ c_b/2^(ℓ_b) < (c_a + 1)/2^(ℓ_a), which means tile I_b sits "
                    "entirely inside tile I_a."
                ),
                "why_needed": (
                    "Translating bit-prefix matching into interval nesting converts a discrete string condition into "
                    "a simple geometric test on [0, 1)."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Chopping the extra tail bits off a longer code is just zooming out on the ruler—so one code starts with another if and only if the smaller tile lives inside the bigger tile's stretch!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That geometric bridge makes checking prefix collisions effortless.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "By M02-L1, for any a < b we have (c_a + 1)/2^(ℓ_a) = ∑_{j=0}^a 2^(−ℓ_j) ≤ ∑_{j=0}^{b−1} 2^(−ℓ_j) "
                    "= c_b / 2^(ℓ_b). Thus tile I_a finishes at or before tile I_b begins, guaranteeing I_a ∩ I_b = ∅."
                ),
                "why_needed": (
                    "Proving pairwise disjointness immediately eliminates any possibility of nesting I_b ⊆ I_a, "
                    "locking in strict prefix-freeness across all pairs."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Because tile A ends before tile B even starts, tile B could never be sitting inside tile A!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Zero overlap on the ruler means zero overlapping prefixes in the bitstream—guaranteed!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Because tile I_a sits strictly left of tile I_b and w_a does not prefix w_b, their binary "
                    "expansions must disagree at some first bit position r ≤ ℓ_a. Since every point in I_a is less "
                    "than every point in I_b, that first differing bit must have w_a[r] = '0' < '1' = w_b[r], proving "
                    "w₀ < w₁ < ... < w_{K−1} in strict lexicographic order."
                ),
                "why_needed": (
                    "Strict lexicographic sorting is the exact property that enables contiguous length intervals and "
                    "ultra-compact tableless decoding in XM08."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Being farther left on the number line without one starting inside the other means at the very first place their digits differ, the left tile MUST have a zero and the right tile MUST have a one!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "And that means the entire canonical table comes out sorted from smallest to largest automatically.",
                    },
                ],
            },
        ],
    },
    "M02-T2": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait—if you throw away the actual Huffman tree and rebuild fresh canonical codes from just the code lengths, don't you lose compression quality?!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Not a single bit! Your message's size only depends on HOW LONG each letter's code is, not whether it uses left turns or right turns. Every single letter keeps its exact optimal length!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "And here is the huge real-world payoff: when you zip a photo or a document, you do not have to mail the whole complicated tree in the file header. You just send one tiny list of numbers—the lengths—and the receiver rebuilds the exact same codebook!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "That tiny trick shrinks standard zip headers to just four bits per symbol—saving hundreds of bytes on every single compressed block on the internet.",
            },
        ],
        "interactive_qa": [
            {
                "question": "How can the receiver rebuild the exact same codes from just lengths?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "skeptical",
                        "text": "If you only tell me 'A has length two, B has length two, C has length one', how do we both pick the exact same ones and zeros?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because we both follow the exact same tie-breaking recipe! Sort by shortest length first, break ties alphabetically, and lay the tiles flush from left to right starting at zero. There is only one possible answer.",
                    },
                ],
            },
            {
                "question": "How much smaller is sending lengths compared to sending a tree?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Huge difference! Mailing a custom tree means spelling out which symbols sit at every branch—easily nine or ten bits per symbol. Mailing lengths capped at fifteen only needs four tiny bits per symbol—well under a hundred fifty bytes for an entire zip alphabet!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "No wonder every zip file, PNG image, and web page uses canonical codes under the hood!",
                    },
                ],
            },
            {
                "question": "Does canonicalizing slow down building the codebook?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Barely at all! Because code lengths are tiny integers like one through fifteen, you can group symbols by length in one quick bucket pass and assign every code in linear time.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "Faster headers, smaller files, exact same optimal compression—it is basically a free lunch in engineering.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "This theorem gathers the three engineering payoffs of canonical Huffman coding. First, preserving every "
            "symbol's length preserves total weighted bit cost verbatim; second, fixing an alphabet order lets the "
            "encoder transmit only small length integers instead of full tree pointers; third, counting sort and "
            "direct table lookup keep build and encode costs strictly linear."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "By M02-T1, canonical construction produces a valid prefix-free code whose word w_i for symbol "
                    "s_i has exact length |w_i| = ℓ_i. Consequently, total encoded message length ∑ f(s_i)|w_i| "
                    "equals ∑ f(s_i)ℓ_i identically, matching the original optimal Huffman tree bit for bit."
                ),
                "why_needed": (
                    "Confirming zero loss in compressed payload size ensures that trading the original tree for a "
                    "canonical table brings purely positive gains."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "If every guest keeps the exact same sized suitcase, rearranging which locker number they get does not add a single ounce to the luggage!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Same lengths, safe non-overlapping codes, exact same compressed file size!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "When sender and receiver share a fixed ordered alphabet Σ, storing one integer ℓ_s ∈ [0, ℓ_max] "
                    "for each symbol s (with 0 marking absent symbols) lets the receiver filter ℓ_s > 0, sort pairs "
                    "(ℓ_s, s), and uniquely replay the canonical recurrence. Each symbol's length needs only "
                    "⌈log₂(ℓ_max + 1)⌉ bits."
                ),
                "why_needed": (
                    "Proving unique reconstruction from the flat length array justifies discarding tree pointers and "
                    "symbol IDs from the compressed file header."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Because both sides already agree on A through Z order, you do not even need to send the letter names—just a neat list of code lengths, using zero for any letter that never showed up!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Both sides feed that tiny list into the same rule and walk away with twin codebooks.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "In RFC 1951 (DEFLATE), code lengths are capped at ℓ_max = 15, so ⌈log₂(16)⌉ = 4 bits per symbol "
                    "suffice, scaling as O(|Σ| log ℓ_max). By contrast, encoding an arbitrary explicit tree labeling "
                    "|Σ| leaves requires Ω(|Σ| log |Σ|) bits just to identify which symbol sits at each leaf."
                ),
                "why_needed": (
                    "Quantifying the exact header savings explains why canonical Huffman is mandatory in DEFLATE, "
                    "PNG, JPEG, and HTTP compression."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Writing down a number from zero to fifteen takes just four bits—whereas naming which of three hundred symbols lives at every tree leaf would take more than twice the header space!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "That shrinks a full zip alphabet header down to about a hundred forty-three bytes even before extra header tricks!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Sorting K active symbols takes O(K log K) with comparison sort or O(K + ℓ_max) with counting "
                    "sort on bounded lengths. Formatting the K codewords takes Θ(L_Σ) time, and encoding an output "
                    "of L bits via direct symbol lookup takes Θ(L) time."
                ),
                "why_needed": (
                    "Verifying end-to-end linear time guarantees that canonicalization adds negligible overhead even "
                    "for high-throughput streaming compressors."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Drop the symbols into fifteen little length buckets, read them out in order, assign their codes, and start streaming—no slow sorting needed!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Compact headers, optimal payloads, and linear speed—the full triple win.",
                    },
                ],
            },
        ],
    },
    # ==================== M03 ====================
    "M03-T1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Okay, we know a prefix-free message has only one true meaning—but how does a decoder actually read it live, bit by bit, without ever pausing to peek ahead at what is coming next?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Imagine a simple wooden maze with one starting gate! Every zero sends you left, every one sends you right. The very instant you step onto a painted letter tile, you call out that letter and teleport straight back to the starting gate.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Because no letter sits in the middle of a hallway leading to another letter, you NEVER wonder 'wait, should I stop here or walk one step farther?' Every hallway either keeps going or finishes cleanly!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "That means you only return to the starting gate at exact letter boundaries—zero hesitation, zero lookahead, and instant decoding as every bit arrives.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the decoder never need to look ahead by even one bit?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "What if a letter finishes right here, or what if the next bit could turn it into a different longer letter?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Prefix-freeness makes that impossible! No finished letter can ever continue into a longer letter, so the moment your current path matches a letter in the table, you know with total certainty that the letter is done right then and there.",
                    },
                ],
            },
            {
                "question": "How do programmers store that maze cleanly in computer memory?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Super neatly! You just keep a tiny flat list of pairs—for each crossroads, store where to go on zero and where to go on one. A positive number means step to another crossroads, and a negative number means 'shout this letter and jump right back to zero!'",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Positive keeps walking, negative shouts the letter and resets—no fancy objects needed at all!",
                    },
                ],
            },
            {
                "question": "What does visiting the starting gate tell us about the stream?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Visiting the starting gate is like hearing the exact click between two finished words. You never touch the gate halfway through a symbol, and you ALWAYS land back on it on the final bit of every symbol.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Which also means if the file ends while you are still halfway down a hallway, you instantly know the stream got cut off!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Modeling the prefix trie as a Mealy state machine whose states Q are the proper prefixes of codewords, "
            "the proof first verifies that prefix-freeness makes every transition strictly deterministic. Nested "
            "induction—first across the bits of a single codeword and then across the N symbols of a message—proves "
            "that each symbol is emitted on its exact final bit with zero lookahead and that the automaton visits "
            "the root exclusively at true codeword boundaries."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Each state q ∈ Q represents a strict prefix of some codeword, and reading bit b forms qb. "
                    "Could qb simultaneously be both an internal state in Q and a complete codeword C(a)? No—that "
                    "would mean C(a) = qb strictly prefixes some other codeword C(a'), contradicting prefix-freeness; "
                    "likewise C(a) ≠ C(a') for a ≠ a', so every transition is uniquely defined."
                ),
                "why_needed": (
                    "Determinism ensures the decoder never faces an ambiguous choice between continuing deeper into "
                    "the trie or emitting a symbol right now."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Can a hallway corner ever be BOTH a finish line and a doorway leading deeper? Not under the prefix-free rule—every finish line is a true dead end!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "So at every single bit, the machine has exactly one unambiguous move—never a coin flip.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Consider a single codeword C(a) = b₁...b_ℓ fed starting from root q₀. Every proper prefix "
                    "p_t = b₁...b_t (for 1 ≤ t < ℓ) belongs to Q \\ {q₀}, so induction on t proves the machine walks "
                    "through states p₁, p₂, ..., p_{ℓ−1}, never touching q₀ early and emitting nothing along the way."
                ),
                "why_needed": (
                    "This confirms that partial codewords stay strictly inside the trie without premature output or "
                    "accidental root resets."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "While the first few bits of a letter are still trickling in, the walker stays quietly inside the hallways without shouting anything or wandering back to the gate.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly—every step simply remembers the partial trail read so far.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "When the final bit b_ℓ arrives at state p_{ℓ−1}, the combined string p_{ℓ−1}b_ℓ equals the full "
                    "codeword C(a). The automaton's transition immediately outputs symbol a—requiring zero lookahead "
                    "beyond bit ℓ—and resets its state directly back to the root q₀."
                ),
                "why_needed": (
                    "Establishing instantaneous emission and immediate root reset on the exact last bit proves "
                    "zero-delay single-symbol decoding."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "The millisecond that last bit lands, the pattern snaps into place, the letter pops right out, and the walker zips straight back to the entrance!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No waiting around for the next bit to be sure—instant payoff!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Now induct on the message length N ≥ 1: assuming the first N − 1 codewords emit s₁...s_{N−1}, "
                    "end at q₀ at bit index k_{N−1}, and visit q₀ solely at boundaries {k₀, ..., k_{N−1}}, feeding "
                    "C(s_N) starts at q₀, stays off q₀ until bit k_N, emits s_N, and resets to q₀. Thus the full "
                    "stream decodes identically to s₁...s_N with root visits marking exact symbol boundaries."
                ),
                "why_needed": (
                    "Lifting single-codeword correctness to arbitrary concatenations proves the entire streaming "
                    "decoder is lossless and self-synchronizing at every symbol boundary."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Since every finished letter drops the walker right back at the front gate, letter two starts fresh just like letter one did—all the way through an entire book!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Clean, exact, and every single visit to the front gate marks a true boundary between letters.",
                    },
                ],
            },
        ],
    },
    "M03-T2": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Hannah, stepping through one single bit at a time sounds crystal clear, but on a giant file isn't looping bit by bit painfully slow?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "It sure can be in slower languages—so engineers use a super slick shortcut! Instead of walking one bit at a time, you pre-record a quick cheat sheet: from wherever you are standing, what happens if I swallow a whole eight-bit byte in one gulp?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Like a seasoned subway commuter who stops checking every single station sign and just memorizes 'from Grand Central, ride eight stops straight to Brooklyn and note the three transfers along the way!'",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "Best of all, this byte-sized leap produces the exact same output bit for bit, runs up to eight times fewer loop steps, and still catches corrupted paths or cut-off files instantly!",
            },
        ],
        "interactive_qa": [
            {
                "question": "How big is that eight-bit cheat sheet—does it eat tons of memory?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "skeptical",
                        "text": "Wait—storing every possible eight-bit gulp from every spot in the maze sounds huge! Doesn't that blow up your memory?",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "amused",
                        "text": "Not at all! For twenty-six letters, the entire maze only has twenty-five crossroads! Multiply twenty-five by two hundred fifty-six possible bytes and you get just six thousand four hundred tiny entries—small enough to sit right inside the fastest corner of your processor's cache!",
                    },
                ],
            },
            {
                "question": "How does the decoder catch a broken or truncated file?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "focused",
                        "text": "Two automatic alarms! If garbled bits ever try to step down a missing hallway that was never built, the decoder slams on the brakes with an invalid-code error. And if the file runs out while you are still halfway down a hallway instead of back at the starting gate, you instantly catch a cut-off file!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "Nothing slips through silently—either every symbol lands cleanly back at the entrance, or you know right away something went wrong.",
                    },
                ],
            },
            {
                "question": "Does caching only the byte chunks we actually see work too?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Yes! With on-the-fly caching, the very first time you see a particular crossroads-plus-byte combo you walk its eight bits and jot down the answer. Every time that same pair shows up again, you pull the answer out in one instant lookup!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "You pay zero upfront work for rare byte combinations that never show up in your file.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "First, induction on string length proves the Mealy transition and output functions compose associatively, "
            "meaning processing an 8-bit chunk in one step is bit-for-bit identical to eight 1-bit steps. Next, "
            "partitioning valid runs by root visits characterizes both dead-branch errors (⊥) and truncation "
            "(ending outside q₀), and counting trie states proves linear runtime and tiny L1-cache memory bounds."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Inducting on |y| establishes the transducer composition laws δ̂(q, xy) = δ̂(δ̂(q, x), y) and "
                    "ω̂(q, xy) = ω̂(q, x) · ω̂(δ̂(q, x), y) for any bitstrings x and y. Splitting a bitstream B into "
                    "8-bit blocks X₁, ..., X_r plus a short tail R proves that byte-chunked lookup decoding yields "
                    "the exact same output and final state as 1-bit decoding."
                ),
                "why_needed": (
                    "This guarantees that jumping 8 bits at a time is a mathematically exact optimization—never an "
                    "approximation—regardless of how codewords straddle byte boundaries."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Walking three blocks and then five blocks lands you on the exact same street corner—having passed the exact same shops—as walking all eight blocks in one sprint!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "So swallowing a whole byte at once is guaranteed to match the one-bit decoder down to the last character, even when codes straddle across bytes.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "If a bitstream B never hits the error sink ⊥ and finishes at root q₀, let 0 = k₀ < k₁ < ... < "
                    "k_N = |B| list every visit to q₀. Each slice B[k_{j−1}+1 .. k_j] visits q₀ only on its final bit "
                    "and thus equals a unique codeword C(s_j), proving B = Λ(s₁...s_N); conversely, hitting ⊥ flags "
                    "an invalid prefix path while finishing at q ≠ q₀ flags a truncated stream."
                ),
                "why_needed": (
                    "This gives an exact if-and-only-if validity test: the decoder accepts a bitstream if and only if "
                    "it is a genuine, complete encoding of some message."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "If our walker never hits a brick wall and finishes right back on the welcome mat at the end of the file, we know every slice between visits to the mat was a real letter!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Hit a missing wall? Corrupted file. Stop halfway down a corridor? Truncated file. Zero guesswork.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Each codeword C(a) introduces at most |C(a)| − 1 non-root prefix states, bounding total states "
                    "by |Q| ≤ 1 + L_Σ − K (and exactly K − 1 when the binary tree is full). Single-bit decoding takes "
                    "Θ(|B|) time, while lazy m-bit memoization computes each seen (q, x) entry once in O(m) and hits "
                    "cache in O(1) thereafter, cutting loop iterations by up to 8×."
                ),
                "why_needed": (
                    "Bounding |Q| proves the state space stays tiny enough for L1 cache, explaining why byte-block "
                    "memoization delivers dramatic real-world speedups without memory bloat."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "A full twenty-six-letter tree has only twenty-five internal crossroads! So caching byte leaps takes tiny memory and slashes loop trips nearly eightfold.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Small enough to live in the processor's front pocket and fast enough to breeze through megabytes!",
                    },
                ],
            },
        ],
    },
    # ==================== M17 ====================
    "M17-T1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Samir, earlier we saw why clean prefix-free codes have to stay inside the one-cake budget. Wait—what if I allow slightly messier codes where one code CAN start another, as long as messages can still be untangled by looking ahead? Can I cheat the budget then?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "dramatic",
                "text": "Everybody wondered that exact thing for years—and in nineteen fifty-six, Brockway McMillan proved the shocking answer is NO! Even if you allow wild, tangled codes that require reading to the very end of the file to decode, you STILL cannot squeeze past the exact same one-cake budget!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "awe",
                "text": "Wait—that means giving up instant prefix-free decoding buys you ZERO extra compression power! Every set of lengths that works for any uniquely readable code ALREADY works for a super clean, instant prefix-free code!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "And even better, whatever fraction of the cake you leave unspent tells you the exact number of unused parking spots sitting empty at the bottom of your tree.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why is it such big news that messier codes cannot beat prefix-free codes?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "Why do engineers celebrate that messy, lookahead codes don't save extra bits?",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Because it gives us permission to ignore complicated, hard-to-decode schemes forever! You can stick purely to instant, zero-lookahead prefix codes knowing you did not leave even a fraction of a bit on the table.",
                    },
                ],
            },
            {
                "question": "How did McMillan prove the budget rule without using a code tree?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "excited",
                        "text": "He used a jaw-dropping magnifying glass trick! Imagine gluing ten copies of your message together, then a hundred, then a million. If your budget went even a tiny sliver over one, magnifying it a million times would explode way faster than the actual supply of binary strings could ever keep up!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Ooh—zooming out to giant messages exposes even the tiniest cheat because exponential growth blows the cover right off!",
                    },
                ],
            },
            {
                "question": "What does an 'unused leaf' mean if my budget adds up to less than one?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "It means you left empty branches dangling in your code tree! For example, lengths one, two, and three use seven-eighths of a depth-three tree, leaving one lonely spot—triple-one—sitting empty that could have shortened another code.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "When your budget hits one on the nose, every single branch is filled with zero wasted corners.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "This cornerstone theorem combines McMillan's necessity proof (1956) with Kraft's constructive sufficiency "
            "proof (1949). McMillan raises the Kraft sum K(L) to the m-th power and uses injectivity of m-symbol "
            "concatenations to bound K(L)^m ≤ mD, forcing K(L) ≤ 1 as m → ∞; conversely, Kraft sorts lengths shortest "
            "first and proves greedily that at least one free node always remains at each depth, leaving exactly "
            "2^D − ∑ 2^(D − ℓ_i) unused leaves."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "For McMillan's necessity direction, assume C is any uniquely decodable code (not necessarily "
                    "prefix-free) with maximum length D. Expanding K(L)^m = (∑ 2^(−ℓ_i))^m groups terms by total "
                    "concatenated bit length k ∈ [m, mD], giving ∑ A_k · 2^(−k) where A_k counts ordered m-tuples "
                    "of symbols whose encoded concatenation has exact length k."
                ),
                "why_needed": (
                    "Without prefix-freeness there is no leaf-disjoint tree to count; raising K(L) to the m-th power "
                    "turns single codewords into long m-symbol messages where any budget violation gets amplified."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Since a messy code might not sit neatly on a tree, we test it by stringing many letters in a row and counting how many different messages land on each total bit length!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Aha—stretching the test to super long messages puts any tiny budget cheat under a giant spotlight.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Because C is uniquely decodable, distinct m-tuples must map to distinct k-bit strings, capping "
                    "A_k ≤ 2^k since only 2^k binary strings of length k exist. Plugging A_k ≤ 2^k cancels 2^k · 2^(−k) "
                    "to 1 across at most mD terms, yielding K(L)^m ≤ mD and thus K(L) ≤ (mD)^(1/m) → 1 as m → ∞."
                ),
                "why_needed": (
                    "As m grows large, the slow linear factor mD collapses under the m-th root while any K(L) > 1 "
                    "would explode exponentially—forcing K(L) ≤ 1 strictly."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Because no two messages can share the same bitstream, the number of messages at each length can never beat the number of available binary strings! That crushes any number above one as the message length grows huge.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "No loopholes anywhere—even fancy lookahead codes have to obey the exact same one-pie budget!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "For Kraft's sufficiency direction, suppose K(L) ≤ 1 and sort lengths non-decreasingly as "
                    "ℓ_(1) ≤ ... ≤ ℓ_(N) = D. We assign codewords one by one inside the full binary tree of height D, "
                    "where placing a leaf at depth ℓ_(i) claims its subtree of 2^(D − ℓ_(i)) bottom-level leaves."
                ),
                "why_needed": (
                    "Processing shortest lengths first guarantees that every previously placed subtree aligns cleanly "
                    "with an exact whole number of nodes at the current deeper level ℓ_(i)."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Now go the opposite way: given any lengths that fit inside the budget, sort them shortest first and start handing out seats on the branching tree from top to bottom!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Shortest first—just like putting the biggest pieces into the cupboard before tucking smaller ones into the remaining corners!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Right before assigning symbol i at depth ℓ_(i), earlier symbols have blocked off exactly "
                    "M_i = ∑_{j=1}^{i−1} 2^(ℓ_(i) − ℓ_(j)) nodes at level ℓ_(i). Multiplying the partial budget "
                    "∑_{j=1}^i 2^(−ℓ_(j)) ≤ 1 by 2^(ℓ_(i)) gives M_i + 1 ≤ 2^(ℓ_(i)), proving at least one node at "
                    "depth ℓ_(i) is still completely free."
                ),
                "why_needed": (
                    "This single inequality proves the greedy tree assignment can never get stuck—every single "
                    "symbol is guaranteed an open, conflict-free seat."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Count how many spots on the current floor are already shadowed by earlier higher seats: as long as the budget stays at or under one, there is ALWAYS at least one empty seat waiting for the next letter!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Never runs out of room—not even for the very last letter!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Once all N symbols occupy pairwise disjoint subtrees, the total number of bottom depth-D leaves "
                    "covered is S = ∑ 2^(D − ℓ_i). Subtracting from the full tree's 2^D leaves proves that exactly "
                    "2^D − S leaves remain unused, which vanishes if and only if K(L) = 1."
                ),
                "why_needed": (
                    "Counting exact remaining depth-D leaves characterizes complete versus incomplete prefix trees "
                    "and directly gives the integer formula validated in M17-T2."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "When every letter has its seat, subtract the claimed bottom spots from the total spots on the bottom floor—that tells you the exact count of empty slots left behind.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Zero empty slots means a completely full, airtight code tree with zero wasted space!",
                    },
                ],
            },
        ],
    },
    "M17-T2": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Hannah, checking the one-cake length budget looks like adding up simple fractions like one-half plus one-quarter. Can't I just let the computer add them up with regular decimal floating-point numbers?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "urgent",
                "text": "Whoa—please don't! That is a classic silent security bug! Regular computer decimals only keep about fifteen digits of precision, so if you add one-half plus one-half plus one super tiny fraction, the tiny piece rounds straight off to zero and the computer cheerfully says 'Looks like an exact 1.0, ship it!'",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "dramatic",
                "text": "Imagine a bank scale that ignores single pennies whenever you weigh a million dollars—you could slip an illegal extra coin onto a full tray and the scale would swear the tray is totally legal!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Even regular sixty-four-bit whole numbers can wrap around to zero on thirty-two short codes! Instead, measuring everything in giant exact one-hundred-twenty-eight-bit whole-number ticks makes every check one hundred percent immune to rounding AND overflow.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does regular floating-point math approve an impossible table?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "skeptical",
                        "text": "Wait—how small does a code length have to be before standard decimals totally lose track of it?",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Just length fifty-five! Take two length-one codes (which already fill the whole tree!) plus one length-fifty-five code. The real budget is strictly over one—completely impossible—yet standard computer decimals round that tiny extra sliver down to zero and report an exact tie at one!",
                    },
                ],
            },
            {
                "question": "Why do we scale everything up to a giant fixed whole number?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Think of switching from messy fractions of a dollar to counting exact tiny cents—only here our 'cents' are so fine that every code length up to sixty bits is a clean whole number of ticks with zero fractional dust!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "excited",
                        "text": "Whole-number addition NEVER rounds—if a table is even one trillionth over budget, our scaled sum stands strictly taller than the ceiling.",
                    },
                ],
            },
            {
                "question": "Why weren't ordinary sixty-four-bit integers big enough?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "Sixty-four-bit integers are huge—how could a short code table possibly overflow them?",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "dramatic",
                        "text": "Because each length-one code adds half of our giant sixty-bit ruler! Feed in thirty-two length-one codes and the odometer rolls past the sixty-four-bit limit all the way back around to ZERO—tricking a sixty-four-bit checker into approving pure garbage!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "This theorem proves that multiplying Kraft weights by the fixed constant 2^60 inside 128-bit unsigned "
            "integers evaluates validity, completeness, and exact unused depth-D leaves without ever knowing D in "
            "advance or touching floating-point math. It then proves both 64-bit integer wraparound and IEEE 754 "
            "binary64 rounding silently corrupt Kraft checks via concrete counterexamples."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Since every length obeys ℓ_i ≤ D ≤ 60, we split the exponent 60 − ℓ_i cleanly as "
                    "(60 − D) + (D − ℓ_i), where both pieces are non-negative integers. That means every scaled "
                    "term 2^(60 − ℓ_i) equals 2^(60 − D) · 2^(D − ℓ_i) with zero fractional parts."
                ),
                "why_needed": (
                    "Ensuring both exponents are non-negative guarantees every term is an exact integer power of two "
                    "that can be computed with a single bit shift."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "As long as no code goes past sixty bits, measuring every slice on a giant sixty-bit ruler means every single slice is an exact whole number of ruler ticks!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Zero messy fractions left over—just clean, crisp whole numbers.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Factoring the common positive power 2^(60 − D) ≥ 1 out of the sum gives S₆₀ = 2^(60 − D) · S "
                    "and T₆₀ = 2^(60 − D) · T. Multiplying by a positive constant preserves <, =, and > identically, "
                    "and the gap T₆₀ − S₆₀ = 2^(60 − D)(T − S) recovers the exact unused leaf count T − S via a "
                    "single lossless right-shift by 60 − D bits."
                ),
                "why_needed": (
                    "This invariance proves you do not need to know the maximum depth D before summing—you can sum "
                    "immediately on the fixed 2^60 scale and rescale once at the end."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Whether you compare prices in dollars or in pennies, the bigger price is still bigger! And at the very end, shifting right divides cleanly back down to the exact count of unused leaves.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "No guessing the deepest code ahead of time, and zero division rounding error.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Because every codeword has length ℓ_i ≥ 1, each summand is at most 2^59. Even across the "
                    "largest supported table N ≤ 1,025 < 2^11, the accumulated sum obeys S₆₀ ≤ 1,025 · 2^59 < 2^70, "
                    "leaving 58 bits of headroom below 2^128 − 1 so u128 arithmetic can never overflow."
                ),
                "why_needed": (
                    "Proving a strict worst-case upper bound guarantees that u128 accumulation is provably safe for "
                    "every valid and invalid input within spec."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Even if someone throws over a thousand super-short codes at us all at once, our giant one-hundred-twenty-eight-bit counter still has mountains of spare room!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "It is like weighing pebbles on a cargo-ship bridge—zero chance of breaking the scale.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "By contrast, feeding N = 32 codes all of length ℓ_i = 1 produces S₆₀ = 32 · 2^59 = 2^64. In "
                    "wrapping 64-bit unsigned arithmetic, 2^64 ≡ 0 (mod 2^64), which is less than 2^60—causing a "
                    "u64 validator to approve a wildly impossible table as valid!"
                ),
                "why_needed": (
                    "Constructing an explicit wraparound witness proves that using u128 instead of u64 is not "
                    "over-engineering—it prevents a real silent security failure."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Thirty-two short length-one codes roll a sixty-four-bit odometer straight around to ZERO—so a careless validator smiles and says 'Looks totally empty and legal!'",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Yikes! Good thing we checked the exact odometer limit!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Similarly, on the 3-symbol table L = (1, 1, 55), the true Kraft sum is 1/2 + 1/2 + 2^(−55) = "
                    "1 + 2^(−55) > 1, which is impossible. Yet IEEE 754 binary64 has only 53 bits of significand "
                    "precision, so adding 2^(−55) to 1.0 rounds back to 1.0 exactly—falsely certifying an "
                    "oversubscribed table as complete."
                ),
                "why_needed": (
                    "This 3-number counterexample kills floating-point Kraft checking once and for all, demonstrating "
                    "why exact fixed-scale integers are mandatory."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Just three innocent numbers—one, one, and fifty-five—completely fool standard sixty-four-bit decimals into blessing an impossible codebook!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "When accuracy matters to the last bit, exact integer ticks beat rounded decimals every single time.",
                    },
                ],
            },
        ],
    },
    "M17-C1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "If a tiny sensor satellite or smart watch receives a stream of code lengths over the air, does it have to save the whole table in memory first just to check if the lengths are legal?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Not even one array! Because our giant sixty-bit ruler never changes, the device only needs to remember TWO tiny numbers as lengths stream past: the running total and the longest code seen so far!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Picture a turnstile attendant with just two hand clickers—one tallying the room's total weight and one noting the tallest visitor who walked through. No clipboard, no waiting for the crowd to finish!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "When the last length clicks past, one quick comparison and one bit shift deliver the exact verdict—in one single pass and practically zero memory.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why did older methods need two passes over the lengths?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "Wait—why couldn't people validate a table in one pass before fixing the ruler at sixty?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "If you pick your ruler scale based on the single longest code in the file, you have to read the entire list once just to find that maximum length—and THEN read the whole list a second time to add everything up! Fixing the ruler up front merges both trips into one.",
                    },
                ],
            },
            {
                "question": "How little memory does this streaming check really use?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "amused",
                        "text": "Literally two single numbers sitting right in the processor's scratchpad! Whether the incoming table has ten symbols or a thousand, it never allocates a single extra byte of storage.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Perfect for tiny satellites, sensors, and streaming network chips where every byte of memory counts!",
                    },
                ],
            },
            {
                "question": "Can it still tell how many unused leaves remain without re-reading the input?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Yes! Because that second clicker tracked the maximum depth along the way, one single shift at the end rescales the leftover room straight into the exact unused leaf count.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Full exact diagnostics on the fly in one crisp linear sweep.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "As a direct algorithmic corollary of fixed-scale dyadic invariance (M17-T2), fixing the denominator at "
            "2^60 eliminates the preliminary pass normally needed to discover maximum length D. Streaming each "
            "length into two scalar registers achieves strict O(1) auxiliary space and Θ(∑ N_q) total runtime across "
            "all queries."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "As each length ℓ_i arrives, computing 1 << (60 − ℓ_i), adding it into the 128-bit accumulator "
                    "s60, and updating max_d = max(max_d, ℓ_i) takes O(1) elementary CPU instructions. No prior "
                    "knowledge of the rest of the table is required."
                ),
                "why_needed": (
                    "Constant-time per-item processing ensures that total work grows strictly proportionally to the "
                    "number of lengths read."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Every time a new length arrives, do one shift, one addition, and check if it beat our longest-so-far record—done in a flash!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "You do not even have to store the lengths you already saw—just fold each one right into the running total.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Across the entire input stream, only two scalar variables—the 128-bit sum s60 and the scalar "
                    "maximum depth max_d—must be kept alive. Therefore auxiliary working memory is strictly O(1), "
                    "completely independent of table size N."
                ),
                "why_needed": (
                    "Strict constant space allows hardware telemetry decoders and embedded microcontrollers to "
                    "validate arbitrarily large headers without buffering them in RAM."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Two little sticky notes on your desk—total space used and deepest level seen—are all you need, whether the table has five letters or five thousand!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Constant memory means zero buffer allocation and zero risk of running out of RAM.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "After the stream ends, comparing s60 against t60 = 2^60 decides validity in O(1), and when "
                    "s60 < t60 a single shift (t60 − s60) >> (60 − max_d) yields the exact unused leaf count in O(1). "
                    "Across Q queries of sizes N_q, total runtime is Θ(∑_{q=1}^Q N_q)."
                ),
                "why_needed": (
                    "Completing the verdict and leaf count in constant wrap-up time proves the entire multi-query "
                    "validator achieves optimal single-pass linear complexity."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "One final glance at our total against the ceiling, one quick shift if there is room left over, and we are completely finished!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "You cannot validate a list of numbers faster than looking at each number once—and that is literally all this does.",
                    },
                ],
            },
        ],
    },
    # ==================== XM08 ====================
    "XM08-T1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Samir, once a codebook is canonical, I noticed all the three-bit codes seem to count straight up like house numbers—two, three, four, five, six—with zero gaps! Is that always true?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Always! Picture a neat suburban neighborhood where every street only holds houses of one exact size: all the tiny cottages sit side-by-side in one unbroken row of street numbers, then the medium homes sit in their own unbroken row, then the big homes in theirs!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "Even wilder—you don't even have to generate every individual code to know where each row begins! Just knowing HOW MANY codes exist at each length immediately hands you the starting house number for every single length!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "And because every longer street starts strictly past the shifted end of every shorter street, no shorter house number can ever prefix a longer one.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why are all codes of the same length guaranteed to be consecutive numbers?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "Why don't codes of the same length ever skip numbers in between?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because canonical coding sorts all symbols by length first! While the length stays the same, the rule simply adds one for each next symbol—no doubling or shifting happens until the length actually jumps upward.",
                    },
                ],
            },
            {
                "question": "What happens if there are zero codes of a certain length?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "The simple doubling formula handles empty lengths without blinking! If there are zero three-bit codes, you add zero and double right into the four-bit block—the starting house number still lands on the exact right spot.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "No special 'if empty' edge cases needed—the math glides right over skipped lengths!",
                    },
                ],
            },
            {
                "question": "Why does knowing those unbroken blocks make decoding so tiny?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "If every length's codes form one solid block of integers, checking whether your bits match ANY three-bit code is just one single comparison: 'Is this number inside the three-bit block?' You never store a tree at all!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "excited",
                        "text": "Just a handful of starting numbers replaces an entire forest of tree pointers.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "This theorem proves that canonical codewords of each length ℓ occupy a single contiguous integer block "
            "I_ℓ = [f_ℓ, f_ℓ + b_ℓ − 1] inside [0, 2^ℓ − 1], where the starting code f_ℓ satisfies the exact closed "
            "form ∑_{j=1}^{ℓ−1} b_j 2^(ℓ − j). From that block structure, a crisp two-line right-shift inequality "
            "proves that no shorter codeword can ever prefix a longer one."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Starting from f₁ = 0 and the one-step recurrence f_ℓ = 2(f_{ℓ−1} + b_{ℓ−1}), induction on ℓ ≥ 1 "
                    "unrolls the doubling cleanly into the closed form f_ℓ = ∑_{j=1}^{ℓ−1} b_j · 2^(ℓ − j). Each "
                    "shorter length j contributes its count b_j scaled up by 2^(ℓ − j) ticks at resolution ℓ."
                ),
                "why_needed": (
                    "Having the exact closed-form expression for f_ℓ lets us connect block starts directly to Kraft's "
                    "inequality and bridge cleanly across skipped lengths where b_j = 0."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Each time we step down one floor to codes that are one bit longer, every code from earlier floors takes up twice as many address numbers on the new floor—so adding those doubled counts tells you exactly where the new row begins!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Like converting every earlier big tile into the smaller unit ticks to find the exact starting mark!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Within any constant length ℓ, consecutive canonical codes increment by +1, filling the unbroken "
                    "block [a_ℓ, a_ℓ + b_ℓ − 1]. When jumping from active length ℓ₁ to the next active length ℓ₂ > ℓ₁, "
                    "the canonical shift sets a_{ℓ₂} = (a_{ℓ₁} + b_{ℓ₁}) · 2^(ℓ₂ − ℓ₁), which telescopes directly to "
                    "∑_{j=1}^{ℓ₁} b_j 2^(ℓ₂ − j) = f_{ℓ₂} because all intermediate counts are zero."
                ),
                "why_needed": (
                    "This confirms that the compact histogram recurrence f_ℓ matches the actual symbol-by-symbol "
                    "canonical codeword generator identically, even when some lengths have zero symbols."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Inside one length, codes simply count up by one; whenever the length jumps—even across empty floors—the big shift lands right on our exact starting formula!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "So the tiny length-count table reproduces the exact same numbers as generating every code by hand.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Because Kraft's inequality gives ∑_{j=1}^ℓ b_j · 2^(−j) ≤ 1 for every partial prefix of lengths "
                    "up to ℓ, multiplying both sides by 2^ℓ yields f_ℓ + b_ℓ = ∑_{j=1}^ℓ b_j · 2^(ℓ − j) ≤ 2^ℓ. "
                    "Therefore every integer in I_ℓ = [f_ℓ, f_ℓ + b_ℓ − 1] lies safely inside [0, 2^ℓ − 1]."
                ),
                "why_needed": (
                    "Confirming that every block stays below 2^ℓ guarantees that no codeword ever spills outside its "
                    "ℓ-bit binary width."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Staying inside the overall one-pie budget guarantees the last house number on every street still fits inside that street's digit limit!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No house number ever runs off the end of the block.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Suppose for contradiction that codeword w_i (length ℓ₁, value c_i) prefixes a longer codeword "
                    "w_j (length ℓ₂ > ℓ₁, value c_j); then c_j < (c_i + 1) · 2^(ℓ₂ − ℓ₁). Yet c_i ≤ f_{ℓ₁} + b_{ℓ₁} "
                    "− 1 implies c_j ≥ f_{ℓ₂} ≥ (f_{ℓ₁} + b_{ℓ₁}) · 2^(ℓ₂ − ℓ₁) ≥ (c_i + 1) · 2^(ℓ₂ − ℓ₁)—a direct "
                    "contradiction proving prefix-freeness."
                ),
                "why_needed": (
                    "This contradiction proves that the gap between consecutive blocks enforces strict prefix-freeness "
                    "and sets up the threshold condition used by histogram decoding in XM08-C1."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Every longer street starts strictly AFTER the shifted-up shadow of every shorter street—so a longer code can never fall inside a shorter code's shadow!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "That clean separation is what lets tiny decoders spot the end of a code with a single less-than check!",
                    },
                ],
            },
        ],
    },
    "XM08-C1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Hannah, you mentioned decoding a compressed message in under sixty-four bytes of memory with ZERO tree! How on Earth can five lines of code decode Huffman without a tree?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "It is honestly one of the slickest little tricks in software! You read bits one by one into a plain counter, and after each bit you just ask: 'Did my number just drop below the cutoff for this length?'",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Picture reading digits of a house address until the number finally falls inside a real block on our canonical street map! The second it falls below the cutoff, you subtract the street's starting number and look up the exact neighbor standing at that door!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "No maze nodes, no memory pointers—just three tiny length lists and one alphabetical list of letters that fit inside a tiny weather sensor chip!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why doesn't the decoder ever stop too early on a longer code?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "skeptical",
                        "text": "When I have only read the first two bits of a four-bit code, how do I know those two bits won't accidentally fall below the two-bit cutoff?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because canonical coding puts all shorter codes strictly at the low end of the number scale! The opening bits of any longer code are ALWAYS at least as big as the cutoff for shorter codes, so the loop safely keeps reading until the true length arrives.",
                    },
                ],
            },
            {
                "question": "Once it stops, how does it find the exact letter?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "One single subtraction! Say the three-bit codes start at house number two, and you read house number five. Five minus two equals three—so you simply grab the fourth letter in the three-bit section of your sorted symbol list!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Read bits, compare to a cutoff, subtract the start, grab the letter—I cannot believe a full zip decoder can be THAT tiny!",
                    },
                ],
            },
            {
                "question": "Where is this ultra-tiny decoder actually used in real life?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "excited",
                        "text": "Everywhere space is tight—smart thermostats, heart-rate wearables, satellite telemetry boards, and tiny bootloader chips that unpack firmware with barely a handful of bytes of working memory!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Fifteen slots for length counts plus your alphabet is practically nothing in RAM.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Using the contiguous block structure from XM08-T1, this corollary proves that reading bits into an integer "
            "v and stopping at the first length ℓ where v < f_ℓ + b_ℓ always halts at the exact true codeword length. "
            "Every proper prefix of a longer codeword stays at or above the threshold f_ℓ + b_ℓ, and once halted, the "
            "exact offset v − f_ℓ indexes the sorted symbol array in O(1) time and O(L_max + K) memory."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "For any codeword c_j whose true length L_j exceeds the current bit count ℓ, XM08-T1 proves that "
                    "c_j sits in block L_j, which starts at f_{L_j} ≥ (f_ℓ + b_ℓ) · 2^(L_j − ℓ). Thus every longer "
                    "codeword starts strictly past the scaled-up end of block ℓ."
                ),
                "why_needed": (
                    "Bounding longer codewords from below sets up the exact lower bound on their ℓ-bit prefixes in "
                    "the next step."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Because canonical coding packs shorter streets first, every house number on a deeper street is huge—at least as big as the end of the current street scaled up!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "That keeps deeper streets cleanly separated above the current cutoff.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "After reading the first ℓ bits of that longer codeword c_j, the decoder holds its ℓ-bit prefix "
                    "v = ⌊c_j / 2^(L_j − ℓ)⌋. Dividing the previous inequality by 2^(L_j − ℓ) guarantees "
                    "v ≥ f_ℓ + b_ℓ, so the halting test v < f_ℓ + b_ℓ evaluates to false and never triggers early."
                ),
                "why_needed": (
                    "Proving the loop cannot stop prematurely guarantees that partial prefixes of longer codewords "
                    "are never mistaken for shorter codewords."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "When you have only read the opening bits of a longer code, your running number is still sitting AT OR ABOVE the cutoff—telling the loop 'keep going, this letter isn't done yet!'",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Zero false stops—the threshold acts like a clean gatekeeper at every length.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "When the loop finally reaches the codeword's true length ℓ = L_j, the accumulated integer v equals "
                    "c_j itself, which belongs to the valid interval [f_ℓ, f_ℓ + b_ℓ − 1]. Therefore v < f_ℓ + b_ℓ "
                    "holds for the first and only time right at the exact final bit of the codeword."
                ),
                "why_needed": (
                    "Pinpointing the first moment v drops below f_ℓ + b_ℓ proves the decoder identifies the exact "
                    "codeword length with zero lookahead."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "And the exact instant the final bit clicks in, our number finally falls inside that street's block and drops below the cutoff!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Bingo—not one bit too early, not one bit too late!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Because block ℓ maps integers f_ℓ, f_ℓ + 1, ..., f_ℓ + b_ℓ − 1 one-to-one onto consecutive "
                    "entries of the sorted symbol array σ starting at s_ℓ, subtracting v − f_ℓ ∈ [0, b_ℓ − 1] indexes "
                    "the exact symbol σ[s_ℓ + v − f_ℓ] in O(1) time. Storing only the length tables and σ uses "
                    "O(L_max + K) memory total."
                ),
                "why_needed": (
                    "Completing the symbol lookup in one subtraction finishes the pointer-free proof and explains why "
                    "the entire decoder fits in under 64 bytes of RAM."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Subtract the block's starting number, add the section offset, and pluck the exact letter straight out of a tiny array—in under sixty-four bytes of memory!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Minimalist engineering at its finest.",
                    },
                ],
            },
        ],
    },
    "XM08-T2": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Hannah, earlier we saw how awesome an eight-bit byte lookup table is for fast decoding! Wait—do you have to simulate all eight bits from scratch for every single one of those two hundred fifty-six byte entries?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Even smarter! You build the byte table in just THREE rapid doubling rounds—one bit to two bits, two bits to four bits, and four bits to eight bits!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Picture memorizing dance moves: first pair two single steps into a two-step combo, then glue two two-step combos into a four-step combo, and finally glue two four-step combos into a full eight-step routine in one smooth move!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "In barely a few thousand tiny glue operations, you construct a complete byte-at-a-time engine—and from then on, every single byte of your compressed file decodes in ONE instant table lookup!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why is doubling in three rounds faster than simulating eight bits for every byte?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "Wait—if there are two hundred fifty-six bytes either way, what did the three doubling rounds actually save?",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Simulating eight bits from scratch does eight serial hops per entry—over two thousand hops per state! Doubling builds two-bit, four-bit, and eight-bit entries by doing just ONE simple table composition per entry, slashing build work to two hundred seventy-six clean steps per state!",
                    },
                ],
            },
            {
                "question": "How do you combine two four-bit answers into one eight-bit answer?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Split the eight-bit byte right down the middle into a front half and a back half! Look up where the front half lands you and what letters it spits out, then look up the back half starting from THAT middle landing spot and tack on its letters!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Front half gets you to the halfway point, back half carries you the rest of the way—so clean!",
                    },
                ],
            },
            {
                "question": "What happens if a file ends with a few leftover bits smaller than a full byte?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "You sprint across all the full eight-bit bytes at blazing table-lookup speed, and then simply handle the last handful of stray bits using the exact same one-bit starter table you began with!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Zero wasted work, and exact down to the very last bit of the stream.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "This theorem proves by induction across three doubling rounds (r = 1, 2, 3) that composing half-width "
            "transitions builds an exact 8-bit Mealy transducer from the canonical 1-bit machine. Counting transitions "
            "across all three rounds bounds build work at exactly 276 · S operations, after which each byte of an "
            "M-bit stream retires 8 bits in O(1) for O(256 S + M/8) total time."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "For the base case r = 0 (chunk width 2^0 = 1 bit), the 1-bit Mealy machine (δ₁, λ₁) built "
                    "directly from the canonical prefix intervals is already proven exact by Definition 2 and XM08-T1. "
                    "Every single valid 1-bit step maps to the exact next trie state and emitted symbol (if any)."
                ),
                "why_needed": (
                    "Doubling can only preserve exactness if the starting 1-bit table is exact on every valid state "
                    "and bit."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Round zero is our trusty one-bit stepper—we already know it gets every single step right, giving our doubling ladder a rock-solid bottom rung!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Start exact on single bits, and build upward from there.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "For the inductive step from round r − 1 to r, any 2^r-bit integer chunk decomposes uniquely into "
                    "its upper (most-significant) half a and lower (least-significant) half b, each of width 2^(r−1), "
                    "satisfying value = a · 2^(2^(r−1)) + b. Bit ordering places all bits of a strictly before b."
                ),
                "why_needed": (
                    "Splitting each chunk cleanly into two equal halves guarantees that sequential processing of the "
                    "full chunk is identical to processing a followed immediately by b."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Every four-bit nibble splits right into two two-bit pairs, and every eight-bit byte splits right into two four-bit nibbles—front half first, back half second!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Clean binary halving makes every round follow the exact same template.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "By the induction hypothesis for width 2^(r−1), consuming upper half a from state q lands exactly "
                    "at intermediate state m = δ_{2^(r−1)}(q, a) while outputting λ_{2^(r−1)}(q, a). Consuming lower "
                    "half b from state m then reaches δ_{2^(r−1)}(m, b) and appends λ_{2^(r−1)}(m, b), proving the "
                    "doubled table is exact for all 2^r-bit chunks."
                ),
                "why_needed": (
                    "This single composition identity proves that three doubling rounds produce an 8-bit byte table "
                    "bit-for-bit identical to running eight 1-bit steps."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Look up the front half to see where you land and what letters popped out, then look up the back half from that exact landing spot and glue the two letter lists together!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "One quick two-step stitch builds a full eight-bit jump with zero bit-by-bit loops.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Across S trie states (bounded by S ≤ ∑ L_i ≤ 15K, or K' − 1 for a complete tree), rounds "
                    "r = 1, 2, 3 fill 4, 16, and 256 entries per state, totaling S(4 + 16 + 256) = 276 S constant-time "
                    "table compositions. Decoding an M-bit stream then retires 8 bits per O(1) array lookup, giving "
                    "O(256 S + M/8) total time."
                ),
                "why_needed": (
                    "Exact operation counting confirms why doubling-DP pays off massively on real streams: just a "
                    "few thousand setup ops buy blazing byte-per-step decoding."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "For twenty-six letters, twenty-five states times two hundred seventy-six is under seven thousand tiny operations—and after that, every whole byte of the file decodes in ONE table lookup!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Tiny upfront prep, huge sustained speed across megabytes of data.",
                    },
                ],
            },
        ],
    },
    # ==================== V02 ====================
    "V02-T1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait—normal Huffman already builds the best possible code tree, right? Why would anyone suddenly drag COINS and a coin collector into the story?!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "urgent",
                "text": "Because real zip files enforce a strict height limit! Normal Huffman on weird, skewed data can build a super skinny, lopsided tree twenty-five bits deep—totally illegal in standard zip format, which caps EVERY code at fifteen bits max!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "And here is the stroke of pure genius: turning that length-capped tree puzzle into shopping for vintage coins! Every time you let a letter grow one bit deeper, it is like tossing a smaller denomination coin—a half-dollar, a quarter, a dime-sized eighth—into a jar, where the coin's weight is that letter's frequency!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "Amazingly, finding the lightest set of coins whose face values hit an exact whole-dollar target solves length-limited Huffman with one hundred percent perfection!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does standard zip cap code lengths at fifteen bits?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Two huge practical reasons! First, storing every symbol's length in the file header takes just four bits when lengths stop at fifteen. Second, fast hardware and software decoders can read a whole code word in a single fixed-width bit buffer without messy edge cases!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "Aha—capping depth keeps both file headers tiny and decoders lightning fast!",
                    },
                ],
            },
            {
                "question": "How do code lengths turn into coin face values?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Every extra bit of code length for a letter buys one more coin for that letter: depth one buys a half-dollar, depth two buys a quarter, depth three buys an eighth! Adding a half plus a quarter plus an eighth equals one minus an eighth—and summing that over all letters hits an exact whole-number target whenever the tree is completely full!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "playful",
                        "text": "Each bit a letter pays adds another coin to our jar, and minimizing total coin weight minimizes total bits in our file!",
                    },
                ],
            },
            {
                "question": "Could the cheapest coin pile accidentally pick a depth-three coin for a letter without picking its depth-two coin?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "That is the exact worry the proof crushes! If an optimal coin pile ever picked more coins at a deeper level than at the shallower level right above it, you could always swap two deep coins for one matching shallower coin—keeping the exact same dollar value while strictly dropping the weight!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "triumphant",
                        "text": "So the lightest coin pile AUTOMATICALLY stacks in neat, legal letter-length columns without even needing extra rules!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "This celebrated reduction (Larmore & Hirschberg) establishes an exact two-way equivalence between "
            "length-limited optimal Huffman coding and the Binary Coin Collector's Problem of target width N − 1. "
            "First, any optimal length-limited code must saturate Kraft's inequality at 1, letting its lengths map "
            "directly to a coin set of width N − 1 and identical cost; conversely, a multi-level coin-exchange "
            "contradiction proves any minimum-weight coin collection has monotonically non-increasing level counts, "
            "decoding back into a valid length-limited prefix code of equal cost."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "First, any optimal length-limited code ℓ* must satisfy Kraft equality ∑ 2^(−ℓ_i*) = 1. If the "
                    "sum were strictly less than 1, then some codeword has length D ≥ 2 and reducing it to D − 1 "
                    "increases the Kraft sum by 2^(−D) while keeping it a multiple of 2^(−D) ≤ 1—preserving Kraft "
                    "validity while strictly cutting total cost by w_i > 0, contradicting optimality."
                ),
                "why_needed": (
                    "Kraft completeness guarantees ∑ (1 − 2^(−ℓ_i*)) = N − 1 holds with exact equality, pinning down "
                    "the exact integer target width for the coin-collector reduction."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "An optimal code never leaves an unused parking spot sitting idle on the bottom floor—otherwise you could shorten one code by a bit, stay legal, and instantly save space!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "So the best code always fills the budget right to one—locking our coin target cleanly at an exact whole number.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Given any Kraft-complete length vector ℓ with 1 ≤ ℓ_i ≤ L_max, build the coin set "
                    "C(ℓ) = {(i, d) : 1 ≤ d ≤ ℓ_i} where coin (i, d) has weight w_i and face value (width) 2^(−d). "
                    "Its total weight is ∑ w_i ℓ_i and its total width is ∑_{i=1}^N (1 − 2^(−ℓ_i)) = N − 1 by the "
                    "geometric series ∑_{d=1}^{ℓ_i} 2^(−d) = 1 − 2^(−ℓ_i), proving W(C*) ≤ OPT(w, L_max)."
                ),
                "why_needed": (
                    "Embedding every valid length-limited code inside the feasible coin collections proves that the "
                    "cheapest coin collection costs no more than the best code."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Hand every letter one coin for each bit in its length—its face values add up cleanly to the exact whole-number target, and the coin weights add up to the exact file size!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That proves our coin-shopping minimum is at least as cheap as the best possible capped code.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "For the reverse direction, take an optimal coin set C* minimizing weight at width N − 1; within "
                    "each level d, optimality clearly picks the n_d lightest coins (1, d), ..., (n_d, d) assuming "
                    "weights are sorted w₁ ≤ ... ≤ w_N. To prove these coins correspond to valid prefix lengths, "
                    "assume for contradiction that n_d < n_{d+1} for some level d."
                ),
                "why_needed": (
                    "A coin set decodes back into legal symbol lengths ℓ_i only when every level uses at least as "
                    "many coins as the deeper level below it (n₁ ≥ n₂ ≥ ... ≥ n_{L_max})."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Now we flip it around: if a shopper buys the absolute lightest bag of coins hitting the target, could they accidentally buy more quarters than half-dollars?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Let's suppose for a second they did—and watch how we immediately hand them a strictly cheaper trade!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "If n_{d+1} ≥ 2, pick j = n_{d+1} > n_d (so coin (j, d) is unused) plus another chosen level-(d+1) "
                    "coin (i, d+1): replacing both width-2^(−d−1) coins with the single width-2^(−d) coin (j, d) "
                    "preserves total width while strictly reducing weight by w_i > 0. If instead n_{d+1} = 1 and "
                    "n_d = 0, integrality of N − 1 forces deeper coins to supply an additional 2^(−d−1) of width, "
                    "yielding a subset S (|S| ≥ 2) of width 2^(−d) and weight ≥ 2 w₁ replaceable by unused (1, d) "
                    "(weight w₁)—contradicting optimality in both cases."
                ),
                "why_needed": (
                    "This exchange contradiction eliminates every non-monotone coin configuration, proving that the "
                    "unconstrained cheapest coin bag automatically obeys the tree-nesting constraints."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Two quarters trade cleanly for one half-dollar! Trading two heavy deeper coins for ONE single lighter coin on the level above keeps the exact same dollar total while dropping the bag's weight!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Even the sneaky edge case where only one quarter was picked gets crushed by deeper dimes and pennies—so an optimal coin bag can NEVER break the nesting rule!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "With n_d ≥ n_{d+1} proven at every level (and width N − 1 forcing n₁ = N), setting "
                    "ℓ_i = |{d : i ≤ n_d}| assigns each symbol a valid length in [1, L_max] satisfying C* = C(ℓ). "
                    "Therefore ∑ 2^(−ℓ_i) = N − width(C*) = 1 (Kraft-valid) and OPT(w, L_max) ≤ W(C*), sealing exact "
                    "equality between the two problems."
                ),
                "why_needed": (
                    "Reconstructing a valid length-limited prefix code directly from C* proves both problems share "
                    "the exact same optimal value and optimal solution."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Count how many coins belong to each letter in the optimal bag—those counts ARE the exact optimal capped code lengths!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Turning a tricky depth-capped coding problem into clean coin shopping is genuinely brilliant.",
                    },
                ],
            },
        ],
    },
    "V02-L1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Samir, when Package-Merge bundles pairs of coins together and mixes them into the next coin shelf over and over, don't the shelves keep growing bigger and bigger until memory explodes?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Not even close—there is a rock-solid ceiling! Every single time you pair coins up, you cut the old pile in HALF before adding one fresh row of coins. It is like cutting a lawn in half and adding one strip—it can NEVER grow past twice the starting size!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "warm",
                "text": "And even better, this lemma proves the flip side too: by the time you reach the top shelf, you are GUARANTEED to have enough packages sitting there to grab the exact number you need—never coming up one short!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "One neat formula pins down the exact headcount on every single shelf from bottom to top, keeping both speed and memory strictly linear.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why can't a level list ever grow past twice the alphabet size?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "If I keep adding a brand-new set of coins at every level, why doesn't the pile keep snowballing?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Think of a classic half-life! Start with one basket, cut it in half and add a fresh basket (one and a half), cut THAT in half and add a fresh basket (one and three-quarters), then one and seven-eighths—it creeps closer and closer to two baskets, yet NEVER reaches two!",
                    },
                ],
            },
            {
                "question": "Why does the top shelf always have at least enough items to finish?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Because the maximum length cap must be tall enough to even give every symbol a unique binary address! That tiny rule guarantees the leftover gap shrinks down to zero or one by the top shelf—always leaving plenty of packages to scoop up the exact target batch!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "No index-out-of-bounds bugs, no surprise shortages—the math guarantees the shelf is stocked.",
                    },
                ],
            },
            {
                "question": "What does this size bound mean for zip encoders in practice?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "For zip's two hundred eighty-six symbols, every single level list holds at most five hundred seventy-one numbers! You can pre-allocate two tiny fixed arrays once and reuse them at every level with zero dynamic memory churn!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Just five hundred seventy-one items—so tiny it zips through all fifteen levels in milliseconds!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "By tracking the deficit u_t = 2N − 1 − |P_{L_max − t}| below the ceiling 2N − 1, this lemma turns the "
            "floor recurrence |P_{d−1}| = N + ⌊|P_d|/2⌋ into pure integer halving u_{t+1} = ⌊u_t / 2⌋. Unrolling "
            "yields the exact closed form |P_{L_max − t}| = 2N − 1 − ⌊(N − 1)/2^t⌋, simultaneously bounding every "
            "list below 2N and guaranteeing |P₁| ≥ 2N − 2 whenever L_max ≥ ⌈log₂ N⌉."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "Introduce the deficit variable u_t = 2N − 1 − |P_{L_max − t}|, measuring how many elements shy "
                    "of 2N − 1 the list sits after t merge rounds from the bottom. At t = 0, the bottom shelf holds "
                    "exactly the N single coins (|P_{L_max}| = N), giving initial deficit u₀ = N − 1."
                ),
                "why_needed": (
                    "Shifting coordinates to measure the gap below 2N − 1 removes the additive '+ N' term and exposes "
                    "clean halving dynamics."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Instead of counting how full the shelf is, count how many empty slots remain below our two-baskets ceiling! That flips a messy growth rule into a clean shrinking gap.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "What a smart change of viewpoint—measuring the leftover gap instead of the pile!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Substitute |P_{L_max − t}| = 2N − 1 − u_t into the Package-Merge size rule "
                    "|P_{d−1}| = N + ⌊|P_d|/2⌋. Writing 2N − 1 − u_t = 2(N − 1) + (1 − u_t) pulls the integer "
                    "N − 1 cleanly out of the floor, simplifying u_{t+1} = (N − 1) − ⌊(2N − 1 − u_t)/2⌋ directly "
                    "to u_{t+1} = −⌊(1 − u_t)/2⌋."
                ),
                "why_needed": (
                    "Isolating the floor term eliminates N completely, leaving a pure universal recurrence in u_t alone."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Plug our empty-slot count into the 'halve and add a fresh row' rule, and the alphabet size cancels right out—leaving one super clean rule purely in terms of the gap!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Always a great sign when the distracting parameter cancels clean out of the algebra.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Check the exact integer identity −⌊(1 − u)/2⌋ = ⌊u/2⌋ on both parities: if u = 2k, "
                    "−⌊1/2 − k⌋ = −(−k) = k = ⌊u/2⌋, and if u = 2k + 1, −⌊−k⌋ = k = ⌊u/2⌋. Thus every single "
                    "upward level simply halves the integer deficit, yielding u_{t+1} = ⌊u_t / 2⌋."
                ),
                "why_needed": (
                    "Handling both even and odd integers rigorously ensures rounding down never drifts by even 1 "
                    "element across repeated levels."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Check an even gap and an odd gap—in BOTH cases, pairing up coins cuts the empty-slot gap cleanly in half, rounded down!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No sneaky off-by-one drift hiding in odd numbers!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Iterating floor-halving t times obeys ⌊⌊x/2⌋/2⌋ = ⌊x/4⌋, so induction on t yields the exact "
                    "closed form u_t = ⌊(N − 1) / 2^t⌋. Substituting back into |P_{L_max − t}| = 2N − 1 − u_t gives "
                    "the exact cardinality on every level and proves |P_d| ≤ 2N − 1 < 2N everywhere."
                ),
                "why_needed": (
                    "This closed-form formula gives both the strict < 2N linear space/time bound on every level and "
                    "the exact headcount available at level 1."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Halving the gap step after step is just dividing by two, four, eight, sixteen—so we know the exact number of items on EVERY shelf without running a simulation!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "And it can never cross twice the alphabet size—making memory allocation completely predictable.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "At the top level d = 1 (corresponding to t = L_max − 1), feasibility L_max ≥ ⌈log₂ N⌉ implies "
                    "2^(L_max − 1) ≥ N / 2, so (N − 1) / 2^(L_max − 1) < 2. Hence the integer deficit u_{L_max − 1} "
                    "can only be 0 or 1, locking |P₁| ∈ {2N − 2, 2N − 1} and guaranteeing at least 2N − 2 packages."
                ),
                "why_needed": (
                    "Package-Merge finishes by selecting the 2N − 2 lightest items from P₁; this step proves that P₁ "
                    "is always large enough to supply them."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "By the time we climb all the way to the top shelf, the gap has shrunk to zero or one—so there are ALWAYS enough packages waiting to grab our exact final haul!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Never overflows on the way up, never comes up short at the top—just right!",
                    },
                ],
            },
        ],
    },
    "V02-T2": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Alright, Samir—now that our length-capped code is a coin-shopping game, how do you actually pick the lightest bag of mixed half-dollars, quarters, and eighths without trying every trillion combinations?!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Here is the jaw-dropping insight: your shopping goal is a WHOLE dollar amount! If you pick an ODD number of tiny eighth-dollar coins, NO combination of quarters and half-dollars can ever cancel out that leftover odd eighth!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "awe",
                "text": "OH!! So you MUST take an EVEN number of coins from the smallest shelf! That means you can safely tape the lightest two tiny coins together into a quarter-sized package, the next two into another quarter-sized package, and toss away any lonely leftover coin at the end!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Mix those new quarter-sized packages into the real quarters shelf, repeat all the way up to the half-dollars shelf, and grab the lightest packages on top! That exact Package-Merge recipe powers real-world zip, PNG, and JPEG optimizers every single day.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why is it completely safe to throw away the single heaviest leftover coin if a shelf has an odd count?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "skeptical",
                        "text": "Wait—throwing away a coin feels scary! How do we know we will never need that last coin?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because the shelf is sorted lightest to heaviest, and you ALWAYS have to pick an EVEN count from that shelf! If there are nine coins, the most even number you could ever buy is eight—so coin number nine, the heaviest one at the tail end, could NEVER be part of the cheapest even pick!",
                    },
                ],
            },
            {
                "question": "Why do we pair adjacent coins instead of mixing a light coin with a heavy coin?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "If you decide to buy six coins from a sorted shelf, which six are cheapest? Always the FIRST six—one through six! Pairing them as one-plus-two, three-plus-four, and five-plus-six lets you take the exact lightest pairs in order without ever skipping a cheaper coin.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "And merging two already-sorted lists takes one quick zipper pass—no re-sorting needed!",
                    },
                ],
            },
            {
                "question": "Where is Package-Merge used outside textbooks?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "excited",
                        "text": "Tons of high-craft compression engines use it directly—Zopfli, libdeflate, OxiPNG, and mozjpeg all run Package-Merge to squeeze every last legal bit out of fifteen-bit capped Huffman tables!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "It is fast, exact, and takes barely fifteen levels of clean linear merging.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Proceeding by downward induction from the finest denomination d = L_max up to d = 1, the proof uses parity "
            "of the integer width target N − 1 to show that any feasible selection must pick an even count 2r of "
            "width-2^(−d) packages—and optimality picks the 2r lightest, which coincide with the r lightest adjacent "
            "pairs. Merging those paired packages with level d − 1 coins preserves sortedness and yields exact "
            "optimality at d = 1 (via V02-T1 and V02-L1) in O(N L_max) time and O(N) space."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "State the downward induction hypothesis for d = L_max down to 1: P_d is a weight-sorted list of "
                    "packages of uniform width 2^(−d) such that some optimal integer-width selection over all "
                    "denominations ≥ d takes a prefix of P_d. The base case d = L_max holds immediately because "
                    "P_{L_max} consists simply of all N single level-L_max coins sorted by weight."
                ),
                "why_needed": (
                    "Starting with uniform-width sorted items at the finest level lets us reduce one denomination "
                    "at a time until only half-unit items remain."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Start on the very bottom shelf where every tiny coin has the exact same face value and sits lined up from lightest to heaviest—if you pick any number from here, you clearly start from the lightest end!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Clean starting floor—now let's see how each shelf climbs up to the next.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "For the step d → d − 1 (d ≥ 2), observe that the target width N − 1 and every coin on shelves "
                    "1, ..., d − 1 are integer multiples of 2^(−(d−1)). Therefore any feasible coin bag must choose "
                    "an even number 2r of width-2^(−d) items from P_d so their combined width is also a multiple of "
                    "2^(−(d−1))."
                ),
                "why_needed": (
                    "Parity is the whole engine of Package-Merge: without the even-count constraint, individual "
                    "fine coins could not be glued irreversibly into double-width pairs."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Because the goal and every bigger coin are multiples of the next coin size up, grabbing an odd count from the smaller shelf leaves a stubborn stray fraction nothing upstairs can ever fix!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Even counts only—which gives us full permission to bundle them strictly in pairs!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "To minimize weight for any even count 2r, the optimal choice takes the 2r lightest items in "
                    "sorted P_d, which is identically the first r consecutive pairs (P_d[0] + P_d[1]), ..., "
                    "(P_d[2r−2] + P_d[2r−1]). If |P_d| is odd, the final heaviest element can never belong to any "
                    "even prefix of P_d and is discarded without any loss of optimality."
                ),
                "why_needed": (
                    "Pairing adjacent elements collapses 2r individual choices into r coarser packages of width "
                    "2^(−(d−1)) while preserving exact optimality for every possible r."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Tape neighbor one with neighbor two, neighbor three with neighbor four, and so on—now taking any handful of taped pairs from the front is literally the exact same haul as taking twice that many individual lightest items!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And any lone heavy straggler at the back never stood a chance anyway—goodbye!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Merging the weight-sorted paired packages with the weight-sorted level-(d−1) coins creates "
                    "P_{d−1}, maintaining the induction hypothesis at width 2^(−(d−1)). Reaching d = 1, every item "
                    "in P₁ has width 1/2, so hitting target N − 1 = (2N − 2) · (1/2) simply selects the 2N − 2 "
                    "lightest items of P₁ (guaranteed to exist by V02-L1), which equals OPT(w, L_max) by V02-T1."
                ),
                "why_needed": (
                    "Arriving at d = 1 eliminates every remaining denomination choice—turning the global optimization "
                    "into simply taking the lightest 2N − 2 elements."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Keep zipping the new double-wide packages into the next shelf up until everything is a half-dollar—then just scoop up the exact lightest batch of half-dollar packages on top and you are done!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Unpack those winning packages to count how many times each letter appeared, and out pop the exact optimal capped code lengths!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Initial weight sorting takes O(N log N) time. Each of the L_max − 1 upward rounds pairs a list "
                    "of size < 2N (by V02-L1) and merges two sorted lists in O(N) time, yielding O(N L_max) total "
                    "time (since L_max ≥ log₂ N) and O(N) space if only active lists are retained."
                ),
                "why_needed": (
                    "Confirming O(N L_max) time and O(N) space proves Package-Merge is fast enough for production "
                    "encoders instead of slow general dynamic programming."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Sort once at the beginning, then just pair and zipper-merge fifteen short lists—no fancy search trees at all!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Clean, exact, and blazingly fast.",
                    },
                ],
            },
        ],
    },
    # ==================== V19 ====================
    "V19-L1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait—in regular Huffman you can scramble letters into any order you want in the tree. When would you ever FORBID scrambling them and insist the letters stay in strict A-to-Z order?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Database indexes and dictionary search trees! If you want to compare compressed words alphabetically WITHOUT uncompressing them first, the code tree's leaves MUST stay in strict alphabetical order from left to right!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Picture a filing cabinet drawer with folders A through Z lined up in order! Once you cannot rearrange folders, every split at the top simply drops a divider somewhere between two neighbors—leaving one unbroken left range and one unbroken right range.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "And here is a subtle math gem hidden inside those unbroken folder ranges: if you add the weights of two overlapping ranges, it equals the exact same total as adding their outer union plus their shared middle overlap!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does keeping alphabetical order change how we split the tree?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "Why can't we just pair the two rarest letters like ordinary Huffman anymore?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because the two rarest letters might be A at the far left and Z at the far right! You cannot pair them without jumping over B through Y and ruining alphabetical order. Every branch MUST cover one unbroken, side-by-side stretch of neighbors.",
                    },
                ],
            },
            {
                "question": "What does that four-corner overlapping weight trick mean in plain words?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Take four houses in a row—say one, two, three, four! Weigh houses one-to-three plus houses two-to-four. Notice houses two and three got weighed TWICE—which is the EXACT same weight as weighing all four houses one-to-four plus the middle overlap two-to-three!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Oh! Same houses counted the exact same number of times—no wonder both sides are identically equal!",
                    },
                ],
            },
            {
                "question": "Why does such a simple weighing identity matter so much?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "That tiny exact equality is the rocket fuel for the next theorem! It unlocks Knuth and Yao's famous speedup, cutting the time to build the best alphabetical tree from slow cubic work down to sleek quadratic work!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Big algorithmic breakthroughs often stand on one crystal-clear conservation rule.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "First, preserving left-to-right leaf order forces every root split to partition [i, j] into contiguous "
            "ranges [i, k] and [k + 1, j], establishing Bellman's dynamic-programming recurrence via induction on "
            "interval length. Then expressing interval weights as prefix-sum differences W(i, j) = P_j − P_{i−1} "
            "proves both the exact quadrangle identity and monotonicity in two lines of algebra."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "In any order-preserving binary tree over consecutive leaves i, ..., j, the root splits the "
                    "ordered leaves into a contiguous left subtree [i, k] and right subtree [k + 1, j] for some "
                    "i ≤ k < j. Attaching both subtrees beneath the root raises every leaf's depth by 1, adding "
                    "∑_{t=i}^j w_t = W(i, j) to the sum of their own costs, so induction on j − i proves "
                    "C[i][j] = W(i, j) + min_k (C[i][k] + C[k+1][j]) achieves C[1][N] = C*."
                ),
                "why_needed": (
                    "This establishes optimal substructure over contiguous intervals, proving that dynamic "
                    "programming over all pairs (i, j) finds the exact optimal alphabetic code."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Drop a divider anywhere along a shelf of ordered folders: you get a left block and a right block, and placing both under a top label adds one step of depth to every folder in the whole stretch!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "So the best tree for the full shelf is just picking the smartest divider between two smaller best sub-shelves!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Define cumulative prefix sums P_u = ∑_{t=1}^u w_t with P₀ = 0. Then every contiguous interval "
                    "weight collapses to a single subtraction W(i, j) = P_j − P_{i−1}, computable in O(1) time."
                ),
                "why_needed": (
                    "Replacing sums by prefix-sum differences both speeds up DP lookups to O(1) and makes the "
                    "quadrangle identity effortless to verify algebraically."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Keep a running mile-marker tally from the start of the road—then the weight between mile marker A and mile marker B is just one instant subtraction!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Instant lookups and super clean algebra.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "For any four indices a ≤ b ≤ c ≤ d, substitute W(i, j) = P_j − P_{i−1} into both sums: "
                    "W(a, c) + W(b, d) = (P_c − P_{a−1}) + (P_d − P_{b−1}) and W(a, d) + W(b, c) = "
                    "(P_d − P_{a−1}) + (P_c − P_{b−1}). The four prefix terms are identical, proving exact equality."
                ),
                "why_needed": (
                    "The quadrangle condition on the base cost function W is the indispensable prerequisite required "
                    "to prove Knuth–Yao quadrangle convexity for the full DP table C in V19-T1."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Both ways of adding the overlapping stretches rearrange into the exact same four mile-marker numbers—they match to the penny!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Not merely less-than-or-equal—it is a dead-on exact identity!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Whenever [b, c] ⊆ [a, d], the larger interval contains every leaf of [b, c] plus zero or more "
                    "extra leaves outside it. Since every weight w_t > 0, summing over the larger range yields "
                    "W(b, c) ≤ W(a, d), proving monotonicity."
                ),
                "why_needed": (
                    "Both monotonicity and the quadrangle inequality on W are required by Yao's theorem to lift "
                    "monotonicity of optimal split points into C[i][j]."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "And obviously, widening a stretch of positive-weight folders can only keep the total weight the same or make it heavier—never lighter.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "With those two clean properties locked in, we are ready to unleash the big speedup!",
                    },
                ],
            },
        ],
    },
    "V19-T1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Hannah, trying every possible divider spot for every possible slice of folders sounds painfully slow! On fifteen hundred words, wouldn't a computer have to test over half a billion splits?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Naively, yes—more than five hundred sixty million checks! Yet Knuth and Yao discovered a jaw-dropping shortcut that cuts those checks down to around two million—a two-hundred-fifty-times speedup without missing a single bit of optimality!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Imagine balancing a seesaw loaded with books! If you add one extra book onto the right end of the board, which way does the balance point move? Never to the left—it can ONLY stay put or shift slightly right!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "That tiny seesaw rule traps every folder range's best divider right between its two smaller neighbors' dividers—so across an entire shelf, the search windows shrink into a super fast telescoping stroll!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does adding an item to the right end never pull the best divider leftward?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "Could a weirdly shaped subtree ever make the balance point jump backward when you add a folder on the right?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Never! Because the exact weight identity from the previous lemma passes straight into the optimal tree costs, sliding a divider rightward saves MORE extra weight on a wider right-hand shelf than on a shorter one—so the best divider can only stay where it is or march rightward.",
                    },
                ],
            },
            {
                "question": "How does restricting the search window cut the work so dramatically?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Think of a relay race along a straight hallway! If one range has a wide search window from mark fifty to mark five hundred, then the very next range starts AT mark five hundred—leaving barely any hallway left for all the neighbors! Add up every window on one diagonal and almost everything cancels out cleanly!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Ooh—if one neighbor hogs a big search window, all the other neighbors automatically get tiny windows of just one or two spots!",
                    },
                ],
            },
            {
                "question": "Does this trick work on other table-filling problems too?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Yes! Knuth–Yao optimization is one of the most famous speedups in computer science—anytime a splitting problem obeys that crossing-range balance rule, a whole dimension of wasted work vanishes right off the runtime.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Turning sluggish cubic loops into snappy quadratic code is pure gold.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "By induction on interval span Δ = d − a, the proof first shows that the quadrangle inequality transfers "
            "from the raw weights W(i, j) (V19-L1) into the optimal DP costs C[i][j] via a crossing-split swap. "
            "Applying that convexity to competing split indices proves root monotonicity r[i][j−1] ≤ r[i][j] ≤ "
            "r[i+1][j], whose telescoping sum bounds every diagonal's total checks by 2N and slashes DP time from "
            "O(N³) to Θ(N²)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "We prove the quadrangle inequality C[a][c] + C[b][d] ≤ C[a][d] + C[b][c] for all a ≤ b ≤ c ≤ d "
                    "by induction on the outer span Δ = d − a ≥ 0. Boundary cases where a = b or c = d hold trivially "
                    "with equality; for strict nesting, let x = r[a][d] and y = r[b][c] be optimal root splits of "
                    "the right-hand intervals [a, d] and [b, c]."
                ),
                "why_needed": (
                    "Proving the quadrangle inequality for the optimal cost table C is the core structural property "
                    "that forces optimal split points to behave monotonically."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "We climb from tiny two-folder spans up to giant spans, comparing two overlapping shelves on the left against the giant combined shelf plus the shared middle shelf on the right!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Starting with the known best dividers of the right-hand pair lets us try borrowing them for the left-hand pair.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "In the genuine case a < b < c < d, assume without loss of generality that x ≤ y (the case y ≤ x "
                    "is symmetric). Because a ≤ x ≤ y < c < d and b ≤ y < c < d, x lies inside [a, c) and y lies "
                    "inside [b, d), making x a legal split for [a, c] and y a legal split for [b, d]."
                ),
                "why_needed": (
                    "Confirming both splits remain strictly inside the crossed intervals ensures we can legally plug "
                    "x into [a, c] and y into [b, d] to upper-bound their optimal costs."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Check the divider positions carefully: the outer shelf's divider falls cleanly inside the left overlapping shelf, and the inner shelf's divider falls cleanly inside the right overlapping shelf!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "So we can safely trade their dividers across without ever landing outside either range.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "By optimality of C, C[a][c] + C[b][d] ≤ C_x[a][c] + C_y[b][d]. Expanding both splits cancels "
                    "C[a][x] and C[b][y], matches W(a, c) + W(b, d) = W(a, d) + W(b, c) via V19-L1, and applies the "
                    "induction hypothesis on the strictly shorter span x + 1 ≤ y + 1 ≤ c ≤ d to bound "
                    "C[x+1][c] + C[y+1][d] ≤ C[x+1][d] + C[y+1][c], collapsing directly to C[a][d] + C[b][c]."
                ),
                "why_needed": (
                    "This crossing-split swap completes the induction—proving C inherits the quadrangle inequality "
                    "at every span up to N."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Swap those two dividers across: the left halves match identically, the shelf weights match by our earlier rule, and the remaining right halves sit on a shorter span we already proved for smaller shelves!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Everything folds together like clockwork—proving the balance law holds for full optimal trees!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Now take any two candidate splits k < k' in [i, j − 1) and apply C's quadrangle inequality to "
                    "k + 1 < k' + 1 ≤ j − 1 < j. Rearranging shows C_{k'}[i][j−1] − C_k[i][j−1] ≥ C_{k'}[i][j] − "
                    "C_k[i][j]; setting k' = r[i][j−1] means any k < k' that loses on [i, j−1] loses even worse on "
                    "[i, j], forcing r[i][j] ≥ r[i][j−1] (and symmetrically r[i][j] ≤ r[i+1][j])."
                ),
                "why_needed": (
                    "Pinning r[i][j] inside [r[i][j−1], r[i+1][j]] proves that restricting the inner DP loop to this "
                    "tiny bracket never skips the true optimal split."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "If a divider on the left already lost to a divider farther right on the shorter shelf, adding one more folder on the right makes the leftward divider lose by EVEN MORE!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "So our best divider is permanently fenced in between its two smaller neighbors—our seesaw law is formally proven!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Across all intervals of fixed length L = j − i, summing the bracket widths gives the telescoping "
                    "sum ∑_{i=1}^{N−L} (r[i+1][i+L] − r[i][i+L−1] + 1) = r[N−L+1][N] − r[1][L] + (N − L) ≤ 2N. "
                    "Summing this O(N) diagonal bound across all L = 2, ..., N − 1 proves total DP time is Θ(N²)."
                ),
                "why_needed": (
                    "Telescoping turns an irregular set of local search windows into a tight worst-case quadratic "
                    "runtime guarantee."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Every window's upper fence is the next window's lower fence—so when you add all the window widths across a diagonal, almost every interior number cancels straight out!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Only a couple of quick glances per folder across each shelf size—slashing half a billion slow checks down to a breezy two million!",
                    },
                ],
            },
        ],
    },
    "V19-T2": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait—even quadratic dynamic programming still builds a giant square grid of millions of cells! Hannah, you told me there is a way to get the EXACT same optimal alphabetical tree using almost zero memory?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Yes—the legendary Garsia–Wachs algorithm! Instead of filling a giant square grid, it keeps ONE simple single-row list of weights and merges the very first local dip where a neighbor pair beats its right-hand neighbor!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "awe",
                "text": "Picture pebbles lined up on a garden wall! You look for the very first spot where merging two side-by-side pebbles creates a small bundle, slide that bundle back left past all smaller pebbles until it hits a heavier boulder, and drop it right there!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Even wilder: because the untouched wall to the left splits into TWO neatly downhill staircases—one on even spots and one on odd spots—you can find the exact landing spot with two lightning-fast binary searches, solving fifteen hundred symbols in milliseconds using a single tiny row of memory!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Wait—sliding merged bundles out of order sounds like it ruins alphabetical order!",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "skeptical",
                        "text": "Hold everything! If you pick up a merged bundle and move it leftward past other pebbles, how does the final code stay in strict A-to-Z order?!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "That is the miracle of the Garsia–Wachs theorem! Phase one's temporary slide ONLY decides how DEEP every single letter belongs! Phase two then takes those exact depths and rebuilds a true strict A-to-Z tree where every letter sits at the exact same depth—and therefore exact same bit cost!",
                    },
                ],
            },
            {
                "question": "Why do the pebbles on the left form TWO separate downhill staircases?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "Why aren't the pebbles on the left simply sorted in one single downhill line?",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Because the merge trigger compares a pebble to the pebble TWO steps ahead of it! So up to our very first trigger, every pebble strictly beats the pebble two spots to its right—meaning spots zero, two, four, six step strictly downhill, AND spots one, three, five, seven step strictly downhill separately!",
                    },
                ],
            },
            {
                "question": "If we only need the exact minimum cost, do we even need Phase Two?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "excited",
                        "text": "Not at all! By our trusty merge-sum accounting lemma, adding up the weights of all the merges performed in Phase One already equals the EXACT optimal alphabetical cost—without even building the Phase Two tree!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "playful",
                        "text": "Zero huge matrix, one slender array, and fifteen milliseconds flat on fifteen hundred keys!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Combining Garsia–Wachs depth preservation with the internal-weight summation lemma (M01-L1) proves that "
            "summing Phase 1's N − 1 merge weights gives the exact optimal alphabetic tree cost without constructing "
            "Phase 2. Then the leftmost-minimal condition a[t−1] > a[t+1] splits the prefix before i into two "
            "strictly decreasing subsequences (even and odd indices), enabling O(log N) binary-search reinsertion "
            "while a compact stack restores the invariant across every merge."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "By the classical Garsia–Wachs theorem, the ordered alphabetic tree constructed in Phase 2 places "
                    "every original leaf t at the exact same depth as in Phase 1's unordered merge tree M. Thus "
                    "Phase 1's merge tree M has the exact same weighted external path length as the true optimal "
                    "alphabetic tree."
                ),
                "why_needed": (
                    "Depth preservation is the bridge that allows us to read off the optimal alphabetic cost directly "
                    "from Phase 1's merges without running Phase 2 at all."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Even though Phase One slides bundles around like puzzle pieces, Garsia and Wachs proved that every single letter ends up at the exact right depth for the true alphabetical tree!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Same depths for every letter means the exact same total compressed size!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Applying the Internal-Node Weight Summation Identity (M01-L1) to Phase 1's merge tree M shows "
                    "that ∑ w_t · depth_M(t) equals the sum of all N − 1 internal node weights of M. Since each "
                    "internal node weight is simply a merged pair sum s formed during Phase 1, accumulating those "
                    "N − 1 sums yields the exact optimal cost."
                ),
                "why_needed": (
                    "Eliminating Phase 2 tree construction cuts code complexity and memory overhead when computing "
                    "the exact optimal alphabetic bit length."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Just like ordinary Huffman, keep a simple running tally of every merge weight during Phase One—when only one bundle remains, your tally IS the exact optimal alphabetical bit count!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That old double-counting lemma keeps paying dividends across the whole map!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Phase 1 chooses the smallest index i ≥ 1 where a[i−1] ≤ a[i+1] (using +∞ sentinels at both "
                    "ends). Because i is leftmost-minimal, the opposite strict inequality a[t−1] > a[t+1] must hold "
                    "for every index 1 ≤ t < i."
                ),
                "why_needed": (
                    "This leftmost-minimal invariant guarantees strong ordering structure across the entire prefix "
                    "preceding the merge point i."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Because we stopped at the VERY FIRST spot where a pebble stops being heavier than the pebble two spots ahead, every earlier spot MUST be strictly heavier than the one two steps after it!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "That simple 'first stop' rule secretly builds two super tidy downhill slopes to our left!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Partitioning a[t−1] > a[t+1] for t < i by parity yields two strictly decreasing sequences: "
                    "even indices a[0] > a[2] > ... and odd indices a[1] > a[3] > ... up to i − 1. Finding the "
                    "rightmost j < i − 1 with a[j] ≥ s reduces to two independent binary searches—one on even "
                    "indices giving j_e and one on odd indices giving j_o—taking max(j_e, j_o) in O(log N) comparisons."
                ),
                "why_needed": (
                    "Replacing a linear leftward scan with two O(log N) binary searches speeds up locating the "
                    "insertion index j exponentially in comparisons while preserving exactness."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Run one lightning-fast binary search on the even staircase and one on the odd staircase, then pick whichever heavy boulder stands farther right!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Two separate downhill staircases hiding inside one zigzagging wall—what a clever surprise!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Deleting a[i−1], a[i] and inserting s = a[i−1] + a[i] at position j + 1 leaves every index < j "
                    "untouched, preserving the two-step decreasing invariant before j. The only newly possible "
                    "violation occurs right at j if a[j−1] ≤ s, so pushing the suffix distance onto a todo stack "
                    "immediately catches and resolves any cascaded trigger, maintaining the invariant across all "
                    "N − 1 merges."
                ),
                "why_needed": (
                    "Maintaining the leftmost-minimal invariant incrementally via the todo stack avoids rescanning "
                    "from index 0 after each merge and guarantees every single merge satisfies the parity property."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Dropping the new bundle right behind that heavy boulder never disturbs anything farther left! Just check that one fresh spot beside it, toss any triggered follow-up onto a tiny to-do stack, and keep rolling smoothly!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exact alphabetical optimality in one skinny row of memory—truly a work of art.",
                    },
                ],
            },
        ],
    },
    # ==================== XH08 ====================
    "XH08-T1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait—everything we talked about so far reads the whole file TWICE: once to count letter frequencies, and once to compress! What if I am streaming live text from a weather balloon and cannot wait for the end of the message?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Welcome to adaptive Huffman coding! Instead of counting ahead of time, BOTH sender and receiver start with an empty tree and update the exact same live tree after EVERY SINGLE LETTER!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Of course, rebuilding the whole Huffman tree from scratch after every single letter would be way too slow! That is why Robert Gallager discovered a magical quick-check rule called the Sibling Property: list every box in the tree from heaviest at the top to lightest at the bottom, and check whether every adjacent pair are true brother-and-sister twins!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Gallager proved that a tree is Huffman-optimal IF AND ONLY IF it passes that exact twin-pair list check—turning live tree maintenance into tiny local swaps instead of full rebuilds!",
            },
        ],
        "interactive_qa": [
            {
                "question": "What does the Sibling Property look like on a real tree?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "Can you paint a picture of what makes a tree satisfy the Sibling Property?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Imagine reading your tree from bottom to top, right to left, like numbering stadium seats from row one up to the top box! The tree has the Sibling Property when weights rise steadily as seat numbers go up, AND every odd-even seat pair—one with two, three with four, five with six—share the exact same parent!",
                    },
                ],
            },
            {
                "question": "How does adaptive coding handle a brand-new letter it has NEVER seen before?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "It keeps one special blank 'not seen yet' leaf parked permanently at the very lightest weight-zero seat! The first time Q ever arrives, the sender sends the code for that blank leaf plus the raw letter Q, then splits that blank seat into a brand-new Q leaf beside a fresh zero-weight blank leaf!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "And because the receiver sees that exact same signal, both sides grow the exact same tree in lockstep with ZERO frequency header!",
                    },
                ],
            },
            {
                "question": "Why is Gallager's 'if and only if' so useful for live updates?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Because checking whether a tree is STILL globally optimal after adding one to a letter's count boils down to checking ONE simple thing: 'Did our seat weights stay in sorted order?' Fix any single out-of-order weight by swapping two equal-weight seats, and you are instantly optimal again!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "excited",
                        "text": "Global optimality preserved locally—one letter at a time!",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Gallager's theorem proves an exact two-way equivalence between Huffman optimality and the Sibling "
            "Property (all nodes can be listed in non-increasing weight order with every adjacent pair below the root "
            "being siblings). Necessity numbers nodes directly in Huffman's merge order (relying on merge "
            "monotonicity M01-T2), while sufficiency inducts on leaf count r by proving the lightest sibling pair "
            "must be two minimum-weight leaves and collapsing them into their parent."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "For necessity (⇒), construct an optimal tree T using Huffman's greedy merge sequence (M01-T1). "
                    "At merge step j = 1, ..., r − 1, the algorithm pairs the two lightest currently active roots "
                    "(x_j, y_j) under a new parent p_j whose weight w(x_j) + w(y_j) is at least max(w(x_j), w(y_j))."
                ),
                "why_needed": (
                    "Tracking the exact sequence of Huffman merges naturally pairs every sibling couple together as "
                    "they are created."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "First, build an optimal tree the normal Huffman way: every step grabs the two lightest available roots and pairs them together as siblings under a heavier parent!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Every merge step literally hands us a ready-made sibling pair.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Assign ascending indices (v_{2j−1}, v_{2j}) = (x_j, y_j) in merge order (with w(x_j) ≤ w(y_j)) "
                    "and label the final root v_{2r−1}. Because the minimum active weight never decreases across "
                    "merges (by the same pool-floor argument as M01-T2), w(v₁) ≤ w(v₂) ≤ ... ≤ w(v_{2r−1}) with "
                    "adjacent sibling pairs; reversing the list satisfies the non-increasing Sibling Property."
                ),
                "why_needed": (
                    "Confirming that merge order sorts all 2r − 1 nodes simultaneously proves every Huffman tree "
                    "possesses a valid Sibling Property numbering."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Number every pair in the exact order Huffman merged them: since the lightest leftover weight never shrinks, the weights climb steadily from bottom to top, with every twin pair sitting side by side!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Flip the list top-to-bottom, and Definition One holds automatically!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "For sufficiency (⇐), induct on the number of leaves r ≥ 1 (r = 1 is trivial since a single root "
                    "is uniquely optimal). For r ≥ 2, the Sibling Property guarantees that the last two nodes in "
                    "descending order, (v₂, v₁), are siblings whose weights are minimum among all 2r − 1 nodes of T."
                ),
                "why_needed": (
                    "Identifying a guaranteed sibling pair sitting at the global minimum weight sets up an exact "
                    "match with Huffman's very first greedy merge."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Now go the opposite direction: suppose a tree obeys the Sibling Property! Look straight at the bottom two seats—they MUST be siblings AND the two lightest nodes in the entire tree!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Wait—could either of those two lightest seats secretly be an internal parent box instead of a leaf? Let's check next!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Neither v₁ nor v₂ can be an internal node: any internal node x has two children a and b with "
                    "positive weights (or at most one zero-weight NYT child beside a positive child), so w(a) < "
                    "w(a) + w(b) = w(x), contradicting the minimality of v₁ and v₂ across all nodes. Hence v₁ and v₂ "
                    "must be two lightest leaves paired as siblings under their common parent p."
                ),
                "why_needed": (
                    "Ruling out internal nodes at the bottom two slots guarantees that collapsing (v₁, v₂) mirrors a "
                    "genuine Huffman leaf merge rather than merging arbitrary subtrees."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "A parent box holds TWO positive children inside it, so it ALWAYS weighs strictly more than its own kids—meaning a parent can NEVER sit at the very bottom weight seats!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "That locks the bottom twin pair in as two actual lightest leaves—just like Huffman's first merge!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Collapse sibling leaves (v₁, v₂) into their parent p, turning p into a leaf of weight "
                    "w(v₁) + w(v₂). Deleting the final pair (v₂, v₁) from the ordered list leaves the remaining "
                    "2(r − 1) − 1 nodes in exact non-increasing weight order with all sibling pairs intact, so by "
                    "induction the collapsed tree is Huffman-optimal; re-expanding p yields an optimal Huffman tree "
                    "for the original r weights."
                ),
                "why_needed": (
                    "Preserving the Sibling Property under bottom-pair contraction completes the induction and "
                    "proves every tree satisfying the Sibling Property is provably Huffman-optimal."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Fold those bottom twin leaves up into their parent box, and the remaining list STILL obeys the Sibling Property! We already know that smaller tree is unbeatable—so unfolding the twins back out gives a guaranteed optimal Huffman tree!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "What a gorgeous proof—both directions snap together cleanly!",
                    },
                ],
            },
        ],
    },
    "XH08-T2": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Okay, Samir—when a letter arrives live and its count goes up by one, we swap it to the very front of its tied-weight group before adding one so the sorted order never breaks. Wait... could a node ever accidentally swap with its OWN parent or child and tangle the tree into a loop?!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "dramatic",
                "text": "OH, what a sharp catch! You literally just spotted the most famous bug in adaptive Huffman coding! Right after the VERY FIRST letter arrives, that letter has count one, the blank placeholder has count zero, and their shared parent ALSO has count one!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "urgent",
                "text": "If you forget one tiny guard—'never swap a node with its own direct parent'—that very first letter tries to trade places with its own parent right on character number two, tying the entire tree into an infinite loop and crashing the program!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "The beauty of this theorem is proving that guarding ONLY against your direct parent stops EVERY possible loop forever, handles that sneaky weight-zero sibling smoothly, and proves a slick zero-scan shortcut whenever a brand-new letter appears!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Could a node ever accidentally swap with a grandparent or a child instead?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "skeptical",
                        "text": "If a direct parent can tie your weight, couldn't a grandparent or one of your own children tie your weight too?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Never! First, we ONLY look toward higher seat numbers, and every child sits in a strictly lower seat than its parent, so you can NEVER swap with any descendant! Second, every grandparent adds at least one positive branch along the way, so it weighs strictly MORE than you—ONLY a direct parent paired with the single zero-weight blank leaf can ever tie your weight!",
                    },
                ],
            },
            {
                "question": "Wait—if we skip swapping with our parent, doesn't adding one temporarily put our weight out of order?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "For literally ONE heartbeat—and then the very next step fixes it instantly! Because the update climbs straight up to that exact parent next, the parent ALSO gets plus one on the very next turn, snapping both nodes cleanly back into sorted order!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "The child steps up by one, briefly passes its parent, and one microsecond later the parent steps right up beside it—crisis averted!",
                    },
                ],
            },
            {
                "question": "What is the 'zero-scan shortcut' when a brand-new letter appears?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "When a brand-new letter splits the blank zero-weight seat, that old blank spot was the ONLY zero-weight node in the entire tree—every seat above it already weighs at least one! So it can never swap with anyone; you just set its weight straight to one and jump directly up to its parent!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Skip the pointless scan completely and stay one hundred percent exact.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "This theorem proves that the Faller–Gallager–Knuth (FGK) live update procedure never creates tree cycles "
            "and always preserves Gallager's Sibling Property. First, slot monotonicity rules out swapping with any "
            "descendant, and path-weight decomposition proves that parent[u] (when u is the unique weight-0 NYT leaf's "
            "sibling) is the ONLY ancestor that can share u's weight; next, two-case block-leader analysis confirms "
            "weight monotonicity survives every increment—including the NYT-sibling inversion and the zero-scan NYT "
            "split shortcut."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "By induction on tree construction and updates, every internal parent occupies a strictly higher "
                    "slot number num than both of its children. Because a block-leader swap only considers candidates "
                    "v with num[v] > num[u], no candidate v can ever lie in the subtree beneath u, ruling out "
                    "descendant swaps completely."
                ),
                "why_needed": (
                    "Swapping a node with its own descendant would detach a cycle from the root; ruling out all "
                    "descendants eliminates half of all possible cycle hazards immediately."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Every child sits in a lower stadium seat than its parent, and we only ever look UPWARD toward higher seat numbers when hunting for a swap partner—so you can never accidentally swap with one of your own kids or grandkids!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Half the loop danger gone in one glance!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "For any proper ancestor a of u, summing off-path sibling subtrees along the path from u up to a "
                    "gives w(a) = w(u) + ∑_{z ∈ S(u, a)} w(z). Since at most one leaf in the entire tree (NYT) has "
                    "weight 0, w(a) = w(u) can occur ONLY when S(u, a) = {NYT}—meaning a = parent[u] and u is NYT's "
                    "sibling; thus checking v ≠ parent[u] guarantees completely disjoint subtrees and total acyclicity."
                ),
                "why_needed": (
                    "Proving that no higher ancestor beyond parent[u] can ever tie w(u) shows that a single O(1) "
                    "pointer check v ≠ parent[u] replaces expensive ancestor-chain walks while guaranteeing zero cycles."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Climb up to any grandparent or higher ancestor, and you pick up at least one positive branch along the way, so it weighs strictly MORE than you! The ONLY ancestor that can EVER tie your weight is your direct parent right next to the zero-weight blank leaf!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "One tiny check—'is that my direct parent?'—protects the whole tree from loops forever!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "In the standard case where the highest slot h in weight block w does not hold parent[u], "
                    "swapping subtrees u and node_at[h] swaps two disjoint equal-weight subtrees while keeping fixed "
                    "slot numbers bound to tree positions—preserving both the weight sequence and every sibling pair. "
                    "Moving u to top slot h of block w ensures incrementing w(u) to w + 1 cannot overtake slot h + 1 "
                    "(which already has weight ≥ w + 1)."
                ),
                "why_needed": (
                    "This proves that a single block-leader swap keeps Gallager's Sibling Property completely unbroken "
                    "across the normal increment step."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Trade places with the front-most person tied at your exact weight! Swapping two equal weights changes zero numbers in the sorted list, and now adding one steps neatly up without passing anyone!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Smooth as butter—every twin pair stays intact and weights stay perfectly sorted.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "In the special NYT-sibling case where node_at[h] == parent[u], u swaps with the next-highest "
                    "slot h − 1 (still weight w) and increments to w + 1, creating a momentary single-pair inversion "
                    "(w + 1 at h − 1 vs w at h). Immediately on the next loop iteration, update moves up to parent[u] "
                    "sitting at block top h, performs no swap, and increments parent[u] to w + 1—instantly erasing "
                    "the inversion and restoring full monotonicity."
                ),
                "why_needed": (
                    "Without tracing this exact two-iteration handoff, skipping the parent swap would look like it "
                    "violates weight ordering; this step proves the temporary dip heals deterministically on the "
                    "very next step."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "When your direct parent sits at the front of your tied group, you tuck into seat two right behind it and bump up by one—briefly beating your parent for one instant, until the very next loop step bumps your parent up by one too and restores perfect order!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Like a quick two-step dance where both partners end up back in line!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "When a brand-new symbol splits the NYT leaf at slot k = 52 − 2m, old_NYT was the unique "
                    "weight-0 node in the entire tree, so every higher slot > k already carries weight ≥ 1. "
                    "Consequently update(old_NYT) would find zero equal-weight swap partners anyway, proving that "
                    "setting weight[old_NYT] = 1 directly and climbing straight to parent[old_NYT] is 100% equivalent."
                ),
                "why_needed": (
                    "Justifying the zero-scan NYT shortcut removes wasted work on every first-seen symbol while "
                    "keeping exact mathematical equivalence with the general update loop."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Since the blank placeholder was the ONLY zero-weight node anywhere in the tree, nobody above it can tie zero—so why bother scanning? Just bump it straight to one and head up to its parent!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Every corner case nailed down, zero loops possible, and exact live optimality after every single character.",
                    },
                ],
            },
        ],
    },
    "XH08-C1": {
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Hannah, adapting the whole tree on the fly after every letter sounds super clever—but how much space does it take, and does learning on the fly waste a ton of bits compared to cheating by reading the file twice?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Brace yourself—for all twenty-six lowercase letters, the ENTIRE live adaptive tree fits inside five tiny fixed lists of just fifty-three slots each! That whole table is so small it practically disappears inside your processor's fastest front-pocket cache!",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Think of a pocket scoreboard with fifty-three tiny wooden tiles! Because you never create or destroy memory blocks on the fly, every single letter updates in just a handful of lightning-fast hops right in place.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "And even though it starts totally blind on character one with zero file header, Knuth and Vitter proved its total size stays tightly bounded—making it a classic favorite for live sensors and one-pass streams!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why exactly fifty-three slots for twenty-six letters?",
                "turns": [
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "curious",
                        "text": "Where does the exact number fifty-three come from?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Count the leaves! At most twenty-six real letters plus ONE blank 'not seen yet' leaf makes twenty-seven leaves! In any full binary tree, twenty-seven leaves always have twenty-six parent junctions above them—and twenty-seven plus twenty-six equals exactly fifty-three!",
                    },
                ],
            },
            {
                "question": "How fast does it run per character?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Super fast! For a fixed twenty-six-letter alphabet, walking from a leaf to the root and scanning upward never touches more than fifty-three side-by-side slots sitting hot inside the processor's fastest front-pocket cache—so total speed scales straight alongside the message length!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "playful",
                        "text": "No waiting for a second pass, no fancy memory allocator—just zipping through live text as it arrives!",
                    },
                ],
            },
            {
                "question": "Does adaptive Huffman beat static two-pass Huffman on short messages?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Often yes! Two-pass static Huffman has to mail a codebook header at the start of the file, while adaptive Huffman sends ZERO header and starts compressing immediately from byte zero—and on long files, its total cost is guaranteed never to drift past twice the static optimum plus a tiny alphabet constant!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "That is why classic Unix compact and tiny wireless sensor beacons loved single-pass adaptive coding.",
                    },
                ],
            },
        ],
        "proof_overview": (
            "Combining exact full-binary-tree node counting with Gallager's optimality (XH08-T1) and FGK invariant "
            "preservation (XH08-T2), this corollary establishes strict O(|Σ|) static array space (53 slots for 26 "
            "letters), O(|S| · |Σ|) runtime (linear in |S| for fixed alphabets), and the classic Knuth–Vitter "
            "single-pass bit-length bound 2 · OPT_static(S) + O(|Σ| log |Σ|)."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    "After m ≤ |Σ| distinct symbols have appeared, the adaptive tree is a full binary tree with "
                    "exactly m + 1 leaves (the m seen symbols plus the 1 NYT leaf) and m internal nodes, totaling "
                    "2m + 1 ≤ 2|Σ| + 1 nodes. For |Σ| = 26 lowercase letters, that caps tree size strictly at 53 "
                    "nodes—pure O(|Σ|) fixed stack space with zero heap allocations."
                ),
                "why_needed": (
                    "Establishing a tight compile-time upper bound on node count proves that tiny embedded devices "
                    "can allocate the entire adaptive coder statically."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "At most twenty-six real letters plus one blank leaf means at most twenty-seven leaves and twenty-six parent forks—strictly fifty-three fixed cubbies, never one more!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Five tiny fifty-three-slot lists fit effortlessly inside the processor's fastest cache with zero extra memory hunting.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Processing each character walks from its leaf up to the root (at most O(|Σ|) ancestor hops), "
                    "scanning contiguous array entries node_at[nu + 1 .. 51] directly inside L1 cache to find the "
                    "block leader. Over a stream of length |S|, total time is O(|S| · |Σ|), which is strictly "
                    "linear O(|S|) for any fixed alphabet size."
                ),
                "why_needed": (
                    "Verifying linear time in stream length confirms that maintaining live Huffman optimality per "
                    "character stays practical for real-time streaming telemetry."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "For each arriving letter, we just hop up a short branch and peek across a handful of hot cache slots—so doubling the message length simply doubles the time!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Smooth, predictable linear speed from the first byte to the millionth.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    "Because XH08-T1 and XH08-T2 guarantee that the live tree satisfies Gallager's Sibling Property "
                    "(and hence Huffman optimality over the prefix read so far) after every single character, the "
                    "Knuth–Vitter potential analysis bounds total single-pass emitted bits by "
                    "2 · OPT_static(S) + O(|Σ| log |Σ|) with zero frequency header transmitted."
                ),
                "why_needed": (
                    "Bounding worst-case competitive overhead against an omniscient two-pass encoder proves that "
                    "single-pass adaptation stays close to static optimality without needing prior knowledge of "
                    "the file."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Because the live tree stays optimal after every single letter, starting blind with zero header still keeps your total bit budget tightly tethered to an encoder that got to peek at the whole file first!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Real-time streaming, tiny memory, zero header, and provably strong compression—what a finale to the Huffman journey!",
                    },
                ],
            },
        ],
    },
}
