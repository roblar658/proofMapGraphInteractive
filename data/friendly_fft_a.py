"""Friendly everyday explanations, interactive Q&A, and step-by-step proof guides
for the first 27 FFT theorem, lemma, and corollary nodes (FE02 through FM06).
"""

from __future__ import annotations

FRIENDLY_FFT_A: dict[str, dict] = {
    "FE02-T1": {
        "deep_explanation": (
            r"The $k$-bit reversal map $\mathrm{rev}_k$ reads the binary digits of an index $i \in \{0, \dots, 2^k - 1\}$ from right to left, and applying that mirror flip a second time restores every bit to its exact original place. "
            r"Because $\mathrm{rev}_k(\mathrm{rev}_k(i)) = i$, the corresponding permutation matrix $P_k$ is both symmetric ($P_k = P_k^\top$) and orthogonal ($P_k^2 = I_N$), making bit reversal an exact involution with no multi-element cycles of length three or more. "
            r"Every index whose binary expansion is a palindrome stays fixed—there are exactly $2^{\lceil k/2 \rceil}$ such fixed points—while the remaining indices break into $(2^k - 2^{\lceil k/2 \rceil})/2$ completely disjoint pairs $(i, \mathrm{rev}_k(i))$ with $i < \mathrm{rev}_k(i)$. "
            r"This disjoint-pair decomposition is what lets iterative FFT routines reorder an entire array in place using $O(1)$ extra memory, swapping each pair just once without ever needing a temporary copy."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait, if you scramble a whole row of numbered lockers by reading every locker number backwards, how do you ever avoid losing track of what goes where without dragging out a giant spare cart?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Picture holding a locker tag up to a bathroom mirror! Flip a mirror image a second time and you are right back where you started. Some tags read the same forwards and backwards, so those items never even leave their locker.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And every other locker simply has one exact trading partner! You walk down the hallway, open locker one and locker four, swap their contents right in your hands, and move on—zero extra shelves needed.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "That symmetry is what makes fast signal processors so lean. Because no three items ever get tangled in a three-way chain, the entire shuffle finishes in place with almost zero spare memory.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do some spots never move at all during the mirror shuffle?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Think of a word like radar or kayak—flip it around and it still spells the exact same word! When a locker's bit pattern is symmetrical like that, its destination is its own starting slot.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "So out of eight lockers, half of them just sit there smugly while the other four politely trade backpacks in two clean pairs.",
                    },
                ],
            },
            {
                "question": "How do you avoid accidentally swapping the same pair twice and undoing your work?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Simple hallway rule: only swap when your current locker number is strictly smaller than its mirror partner! That way locker one trades with locker four once, and when you walk past locker four later, you skip it.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "It is like matching shoes in a closet—once you pair the left sneaker with the right one, you never need to pair them again from the other direction.",
                    },
                ],
            },
            {
                "question": "Why is doing this swap in place such a big deal for real devices?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "On tight sonar receivers or wireless chips, memory is expensive and copying tens of thousands of readings into a second buffer burns time and battery. Swapping pairs right where they sit keeps everything fast and compact.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "You get a complete reorganization of the whole room without ever renting a storage unit next door!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof starts by confirming the trivial one-element base case $k = 0$ and then directly re-indexing the binary sum for $k \geq 1$ to show that applying $\mathrm{rev}_k$ twice recovers every original bit $b_j$. "
            r"From that involution property, it translates the index map into the permutation matrix $P_k$ to establish symmetry ($P_k = P_k^\top$) and orthogonality ($P_k^2 = I_N$), and finally counts palindromic bit strings to separate all $2^k$ indices into $2^{\lceil k/2 \rceil}$ fixed points and disjoint swap pairs."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"For the base case $k = 0$, the array has length $N = 2^0 = 1$ with a single index $0$. "
                    r"Since $\mathrm{rev}_0(0) = 0$, applying it twice still yields $0$, giving $2^0 = 1$ fixed point and zero swaps."
                ),
                "why_needed": (
                    r"Checking $k = 0$ anchors the theorem across every valid power of two, including the degenerate single-sample input allowed by $N = 2^k$ for $k \geq 0$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Starting with just one single locker feels almost silly—where else could that item possibly go?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Nowhere! Checking the one-item shelf first just makes sure our rule never trips on the smallest possible case.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For $k \geq 1$, rewriting the reversed sum with the new position variable $r = k - 1 - j$ exposes the $r$-th bit of $\mathrm{rev}_k(i)$ as $c_r = b_{k-1-r}$. "
                    r"Feeding those reversed bits through $\mathrm{rev}_k$ a second time moves $c_r$ to weight $2^{k-1-r}$, which is exactly $b_{k-1-r} 2^{k-1-r}$, summing right back to the original index $i$."
                ),
                "why_needed": (
                    r"This direct bit-index substitution proves $\mathrm{rev}_k(\mathrm{rev}_k(i)) = i$ for every $i$ and every $k \geq 1$, establishing that bit reversal is a true involution and therefore automatically a bijection."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "If you write a phone number backwards on a napkin and then read that backwards version backwards again, every digit marches straight home.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "And because every input bounces straight back to itself, nobody can ever collide into the same slot or get left out.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"The permutation matrix entry $(P_k)_{i,m}$ equals $1$ precisely when $m = \mathrm{rev}_k(i)$. "
                    r"Because $\mathrm{rev}_k$ is its own inverse, $m = \mathrm{rev}_k(i)$ is equivalent to $i = \mathrm{rev}_k(m)$, which means $(P_k)_{i,m} = (P_k)_{m,i}$ ($P_k = P_k^\top$) and applying $P_k$ twice gives the identity matrix $P_k^2 = I_N$."
                ),
                "why_needed": (
                    r"Translating the index identity into matrix form certifies that $P_k$ is symmetric orthogonal, which preserves signal energy ($\|P_k x\|_2 = \|x\|_2$) and lets hardware treat forward and inverse reordering identically."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "When every trade goes smoothly in both directions, the shuffle chart looks identical across its diagonal line—forward and undo are the exact same move.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "I love when the undo button does not even need separate instructions!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"An index $i$ stays fixed under $\mathrm{rev}_k$ if and only if each outer bit equals its mirror counterpart, $b_j = b_{k-1-j}$ for $0 \leq j < \lfloor k/2 \rfloor$. "
                    r"That leaves $\lceil k/2 \rceil$ independent bits free to choose ($2^{\lceil k/2 \rceil}$ palindromes), while every non-palindromic index pairs uniquely with $\mathrm{rev}_k(i) \neq i$, forming $(2^k - 2^{\lceil k/2 \rceil})/2$ disjoint $2$-cycles."
                ),
                "why_needed": (
                    r"Counting the fixed points and $2$-cycles gives the exact number of memory swaps required for an in-place permutation and proves no two swaps ever touch the same index."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Once you pick the first half of a symmetrical badge—plus the middle digit if there is an odd count—the second half is locked in automatically.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "And everyone whose badge is not symmetrical simply shakes hands with their mirror twin, giving us the exact swap count down to the last pair!",
                    },
                ],
            },
        ],
    },
    "FE02-L1": {
        "deep_explanation": (
            r"This lemma uncovers two complementary recursive views of the $k$-bit reversal map $\mathrm{rev}_k$: peeling off the least significant bit versus peeling off the most significant bit. "
            r"Peeling off the bottom bit produces the Gold–Rader dynamic programming recurrence $\mathrm{rev}_k(i) = \lfloor \mathrm{rev}_k(\lfloor i/2 \rfloor)/2 \rfloor + (i \bmod 2)2^{k-1}$, which lets software compute all $N$ bit-reversed indices in $O(N)$ total time using two bit shifts and one addition instead of an $O(\log N)$ bit loop per element. "
            r"Peeling off the top bit shows that the full bit-reversed array $\Pi_k(x)$ is literally the concatenation of the $(k-1)$-bit reversal of the even-indexed entries followed by the $(k-1)$-bit reversal of the odd-indexed entries. "
            r"Together, these two identities connect the fastest linear-time index generator directly to the divide-and-conquer even/odd splitting at the heart of Cooley–Tukey FFTs."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Flipping every single ticket number one digit at a time sounds tedious when you have thirty thousand seats. Is there a clever shortcut to fill out the whole chart faster?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "There sure is! Instead of starting from scratch on seat number five, you peek at the answer you already wrote down for seat number two, slide it one notch over, and tack a quick even-or-odd tag onto the front.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "And here is the wild mirror twin of that trick: if you deal a deck of cards into an even pile and an odd pile and run the same shuffle on each smaller pile separately, laying them side by side gives the exact same deck order!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "triumphant",
                "text": "That single double-insight is why modern libraries build the whole reorder table in one brisk pass and why recursive splitting lines up cleanly with a flat table.",
            },
        ],
        "interactive_qa": [
            {
                "question": "How can peeking at an earlier seat tell you where the current seat belongs?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Every seat number is just a smaller seat number doubled, maybe plus one if it is odd. Since we already flipped that smaller number earlier in the table, we just nudge its flipped partner over by one spot and drop the even-or-odd bit into the leading slot!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "So each new row piggybacks on the work you already did halfway up the page—almost like copying your older sibling's notes and changing just the last line.",
                    },
                ],
            },
            {
                "question": "Why does splitting into even and odd piles produce the exact same order?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "In the flipped numbering, the very first decision—whether a card lands in the front half or the back half of the deck—comes from whether its original spot was even or odd. Every even card winds up in the front half, and every odd card winds up in the back half.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "And once each half is separated, the remaining digits inside each pile follow the exact same mirror rule on a half-sized deck!",
                    },
                ],
            },
            {
                "question": "How much time does the shortcut table save compared to flipping every digit by hand?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Instead of looping through all fifteen switches for every single one of thirty thousand entries, you do one tiny lookup and one shift per entry—just a couple of clock ticks each.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "That turns fifteen repetitive chores per ticket into one effortless glance at the line above.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof establishes both identities directly from the binary representation of $i \in \{0, \dots, 2^k - 1\}$ by splitting off opposite ends of the bit string. "
            r"Isolating the least significant bit $b_0$ shifts the remaining $k-1$ bits down into $\lfloor i/2 \rfloor$ and directly produces the Gold–Rader recurrence, while isolating the most significant bit $b_{k-1}$ splits the output array into its lower and upper halves corresponding to $x_{\mathrm{even}}$ and $x_{\mathrm{odd}}$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Write $i = \sum_{j=0}^{k-1} b_j 2^j$. "
                    r"Separating out the lowest bit gives $b_0 = i \bmod 2$, while integer division by $2$ drops $b_0$ and shifts every higher bit down one slot, yielding $\lfloor i/2 \rfloor = \sum_{r=0}^{k-2} b_{r+1} 2^r$."
                ),
                "why_needed": (
                    r"Exposing the exact bit pattern of $\lfloor i/2 \rfloor$ allows us to evaluate its $k$-bit reversal algebraically and compare it term-by-term with $\mathrm{rev}_k(i)$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Dividing a number in half and dropping the remainder just snips off the last coin at the end of the row?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Spot on! You pocket that last even-or-odd coin for a second, and every remaining coin slides neatly one slot to the right.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Applying $\mathrm{rev}_k$ to $\lfloor i/2 \rfloor$ maps each bit $b_{r+1}$ to weight $2^{k-1-r}$, which is twice $2^{k-1-(r+1)}$, so $\mathrm{rev}_k(\lfloor i/2 \rfloor) = 2 \sum_{j=1}^{k-1} b_j 2^{k-1-j}$. "
                    r"Dividing by $2$ removes that extra factor of $2$, and adding $b_0 2^{k-1}$ restores the missing top bit, recovering $\mathrm{rev}_k(i)$ exactly."
                ),
                "why_needed": (
                    r"This completes part (1), proving the Gold–Rader dynamic programming recurrence so every $\mathrm{rev}_k(i)$ can be computed in $O(1)$ time from the already-computed value at $\lfloor i/2 \rfloor$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Notice how reversing the halved number lands all its bits one notch too high, so halving the result nudges them right back into alignment!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Then popping the saved even-or-odd tag into the very front completes the reversed address without a single loop.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For part (2), split off the top bit instead: write $i = b_{k-1} 2^{k-1} + q$, where $q = \sum_{j=0}^{k-2} b_j 2^j \in \mathbb{Z}_{2^{k-1}}$ holds the lower $k-1$ bits. "
                    r"Under $\mathrm{rev}_k$, the top bit $b_{k-1}$ moves to the unit position $2^0$, while each lower bit $b_j$ lands at $2^{k-1-j} = 2 \cdot 2^{(k-1)-1-j}$, yielding $\mathrm{rev}_k(i) = 2\,\mathrm{rev}_{k-1}(q) + b_{k-1}$."
                ),
                "why_needed": (
                    r"This identity explicitly separates the first half of output positions ($b_{k-1} = 0$, landing on even source indices $2\,\mathrm{rev}_{k-1}(q)$) from the second half ($b_{k-1} = 1$, landing on odd source indices $2\,\mathrm{rev}_{k-1}(q) + 1$)."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Now flip the trick around and check the front tag first! Moving the front tag to the very back decides whether the source card came from an even seat or an odd seat.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Everything in the first half pulls from even spots, and everything in the second half pulls from odd spots—that is so tidy!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Substituting $\mathrm{rev}_k(i) = 2\,\mathrm{rev}_{k-1}(q) + b_{k-1}$ into $y_i = x_{\mathrm{rev}_k(i)}$ gives $y_q = x_{2\,\mathrm{rev}_{k-1}(q)} = (\Pi_{k-1}(x_{\mathrm{even}}))_q$ when $b_{k-1} = 0$ and $y_{2^{k-1}+q} = x_{2\,\mathrm{rev}_{k-1}(q)+1} = (\Pi_{k-1}(x_{\mathrm{odd}}))_q$ when $b_{k-1} = 1$. "
                    r"Placing those two length-$2^{k-1}$ halves end to end proves $\Pi_k(x) = \Pi_{k-1}(x_{\mathrm{even}}) \Vert \Pi_{k-1}(x_{\mathrm{odd}})$."
                ),
                "why_needed": (
                    r"Concatenating the two halves proves parity equivalence, supplying the exact inductive bridge needed to show why bit reversal matches the leaves of a recursive Cooley–Tukey tree."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Put the shuffled even pile on the left and the shuffled odd pile on the right, and you have recreated the full mirror shuffle down to the very last element.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "That exact match is the key that unlocks iterative FFTs without recursion!",
                    },
                ],
            },
        ],
    },
    "FE02-T2": {
        "deep_explanation": (
            r"The classic recursive decimation-in-time (DIT) Cooley–Tukey FFT repeatedly splits its input sequence into even-indexed and odd-indexed subproblems until every leaf holds a single sample. "
            r"Theorem 2 proves that if each depth-$d$ split sends even entries to the left branch ($c_d = 0$) and odd entries to the right branch ($c_d = 1$), then the leaf located along root-to-leaf path $i = (c_0 c_1 \dots c_{k-1})_2$ receives precisely the input sample $x_{\mathrm{rev}_k(i)}$. "
            r"Because the first split inspects the least significant bit of the original index while setting the most significant bit of the leaf position, the $k$ binary choices accumulate in exact reverse order down the tree. "
            r"Pre-permuting the input array by $\mathrm{rev}_k$ therefore places every sample directly at its leaf position before stage 1 begins, eliminating recursion overhead and allowing every subsequent butterfly stage to sweep contiguously through memory in place."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait—why on earth would a fast audio analyzer ask us to scramble the recording into mirror-flipped bit order before it even starts doing math?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Imagine running a tournament where every round you send all the even-numbered jerseys to the left court and all the odd-numbered jerseys to the right court. By the time every player stands alone at the bottom of the bracket, their seating order looks totally scrambled!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "Except it is not random at all! That exact bottom-row seating chart is literally the mirror-flipped order of their starting jersey numbers, because your very first even-or-odd split decided which huge side of the bracket they landed on.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "So instead of bouncing up and down a giant branching tree during live signal processing, you seat everyone in that mirror-flipped lineup up front and just march straight across the benches in flat, blazing-fast loops!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the order of left and right turns come out backwards from the starting seat?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Think about checking whether a jersey number is even or odd first—that looks at the tiny last digit on the right, yet it picks the biggest left-or-right half of the whole bracket! Each deeper round checks the next digit to the left while picking a narrower fork, flipping the digit order completely.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Oh! Smallest digit picks the biggest branch, biggest digit picks the tiniest final fork—no wonder the trail spells the starting number backwards!",
                    },
                ],
            },
            {
                "question": "What goes wrong if you skip the upfront shuffle and run the flat loops anyway?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "urgent",
                        "text": "Every merge step assumes the neighbors sitting side by side belong to the same sub-bracket. Skip the upfront shuffle and you end up combining completely unrelated samples, turning clean music into pure static!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "amused",
                        "text": "Like pairing up tennis doubles players from opposite tournaments and wondering why the championship trophy makes no sense.",
                    },
                ],
            },
            {
                "question": "Why do engineers prefer this upfront shuffle over just running the branching tree directly?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "Branching trees keep allocating temporary scratch arrays and jumping around memory, which slows down modern processors and breaks hardware chips. Seating everyone at the leaves once lets every remaining pass run right in place with zero extra memory!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "Do one quick seat swap before the concert starts, and the entire orchestra plays smoothly without anyone getting up again.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof uses mathematical induction on the tree depth $k$, starting from the single-leaf base case $k = 0$. "
            r"At depth $0$ of a length-$2^k$ tree, the root splits the input into $x_{\mathrm{even}}$ on the left ($c_0 = 0$) and $x_{\mathrm{odd}}$ on the right ($c_0 = 1$), so applying the inductive hypothesis to each length-$2^{k-1}$ subtree and plugging in the parity identity from Lemma 1 immediately yields $x_{\mathrm{rev}_k(i)}$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"For $k = 0$, the recursion tree consists of a single root leaf at index $0$, which receives the sole input sample $x_0$. "
                    r"Because $\mathrm{rev}_0(0) = 0$, this matches $x_{\mathrm{rev}_0(0)}$ identically."
                ),
                "why_needed": (
                    r"Every induction proof requires a verified base case; confirming $k = 0$ ensures the bottom of the recursion matches the bit-reversal formula with zero discrepancy."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "With just one contestant in the bracket, they are already sitting in the champion chair without taking a single turn.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right! Zero forks, zero turns, and the one-person starting point is locked in solid.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Next, assume as the inductive hypothesis that every radix-2 DIT tree of depth $k - 1$ (handling $2^{k-1}$ samples) delivers element $\mathrm{rev}_{k-1}(q)$ of its input array to the leaf at local path $q = (c_1 \dots c_{k-1})_2$."
                ),
                "why_needed": (
                    r"Because both halves below the root are themselves identical depth-$(k-1)$ DIT trees, assuming the formula holds at size $2^{k-1}$ lets us evaluate what lands in each half without unrolling the entire tree."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Once we trust that our rule works for half-sized brackets, we do not have to trace every single turn all the way down again.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "We only have to watch what happens at the very top fork and let the smaller brackets handle the rest!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"At depth $0$, the root routes $x_{\mathrm{even}}$ into the left subtree ($c_0 = 0$) and $x_{\mathrm{odd}}$ into the right subtree ($c_0 = 1$). "
                    r"Any leaf at global index $i = (c_0 c_1 \dots c_{k-1})_2 = c_0 2^{k-1} + q$ sits at local position $q = (c_1 \dots c_{k-1})_2$ inside the left subtree when $c_0 = 0$ or inside the right subtree when $c_0 = 1$."
                ),
                "why_needed": (
                    r"Translating the global path index $i$ into the top branch choice $c_0$ plus the local subtree index $q$ aligns the tree's branching rule with the MSB decomposition in Lemma 1."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "The very first sign at the arena entrance sends all even numbers to the west wing and all odd numbers to the east wing. After that, the remaining directions just pinpoint your seat inside your wing.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "So the first turn chooses which half-sized bracket you enter, and the rest of the path finds your chair inside it.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"By the inductive hypothesis, local leaf $q$ of the chosen subtree receives entry $\mathrm{rev}_{k-1}(q)$ of either $x_{\mathrm{even}}$ (if $c_0 = 0$) or $x_{\mathrm{odd}}$ (if $c_0 = 1$). "
                    r"In the original array $x$, that entry is $x_{2\,\mathrm{rev}_{k-1}(q) + c_0}$, which Lemma 1 proved is equal to $x_{\mathrm{rev}_k(i)}$ for every leaf $i$."
                ),
                "why_needed": (
                    r"Invoking Lemma 1 closes the induction step, certifying that pre-sorting $x$ by $\mathrm{rev}_k$ places all $2^k$ samples in exact DIT leaf order for in-place iterative FFT execution."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Double the smaller mirror index and add zero for the even wing or one for the odd wing—and boom, you get the exact full mirror index!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That completes the chain: shuffling once up front replicates the entire recursive tree in a single flat array.",
                    },
                ],
            },
        ],
    },
    "FE06-T1": {
        "deep_explanation": (
            r"Fast Fourier transforms compute circular convolution $y_{\mathrm{cyc}}^{(M)}$ rather than linear convolution $y_{\mathrm{lin}} = x * h$, because discrete frequency-domain multiplication wraps indices modulo the transform length $M$. "
            r"Theorem 1 reveals the exact algebraic relationship between the two: every sample of the $M$-point circular output is the true linear output plus its own tail shifted back by $M$, namely $y_{\mathrm{cyc}}^{(M)}[n] = y_{\mathrm{lin}}[n] + y_{\mathrm{lin}}[n + M]$. "
            r"Consequently, whenever $M$ is smaller than the true linear length $L_1 + L_2 - 1$, tail echoes wrap around and contaminate the leading outputs—a distortion called time-domain aliasing, which can be witnessed with a single pair of end-loaded impulses. "
            r"Zero-padding both inputs so that $M \geq L_1 + L_2 - 1$ forces $y_{\mathrm{lin}}[n + M] = 0$ for every $n \geq 0$, guaranteeing that circular and linear convolution agree identically for all possible inputs."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "If I want to blend an audio clip with a concert hall echo using a fast frequency shortcut, why do I have to glue a bunch of blank silence onto the end of both tracks first?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Picture seating two groups of chattering guests around a circular banquet table instead of along a straight counter! If you do not leave enough empty buffer chairs at the end, the lingering tail of the echo walks right around the back of the circle and talks over the folks sitting at seat zero!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "urgent",
                "text": "In real studio reverb, you can literally hear that wrap-around bug—the fading tail of a snare drum suddenly pops up BEFORE the drum hit even starts! Adding enough empty seats gives the echo room to die out completely before the circle closes.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "And this theorem nails down the exact razor edge: leave at least the combined echo length of seats, and not a single drop leaks over; leave even one chair too few, and a single late pulse will always wrap around and spoil the start.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the fast frequency shortcut naturally work in a circle instead of a straight line?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Frequency waves repeat seamlessly like patterns printed around a lampshade—the right edge always connects back to the left edge. So multiplying waves together automatically treats your sound clip as a repeating loop.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Aha, so gluing silence onto the end is like leaving blank wallpaper between the patterns so one scene never bleeds into the next!",
                    },
                ],
            },
            {
                "question": "What happens if we are just one single empty chair short of the safe length?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "dramatic",
                        "text": "Picture putting one loud clap on the very last beat of the song and one echo tap at the very end of the room response. That last combined echo lands one step past the table edge, wraps all the way around, and stomps right onto seat zero!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Even one missing zero ruins the guarantee for arbitrary signals—that single worst-case clap proves you can never cheat the threshold by even one slot.",
                    },
                ],
            },
            {
                "question": "Does adding MORE blank silence than the minimum hurt the answer?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Not at all! Extra empty chairs just sit quietly at the end of the table as extra zeros in the output—you simply chop them off when you are done, which is why rounding up to a clean power of two works so smoothly.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Too few seats spoils the soup, while a few extra empty seats just give the chef room to work!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof splits the circular convolution sum into non-wrapping indices ($k \leq n$) and wrapping indices ($k > n$) to derive the exact aliasing identity $y_{\mathrm{cyc}}^{(M)}[n] = y_{\mathrm{lin}}[n] + y_{\mathrm{lin}}[n + M]$. "
            r"From that closed-form split, sufficiency follows immediately because $M \geq L_1 + L_2 - 1$ pushes $n + M$ outside the support of $y_{\mathrm{lin}}$, while necessity is proven constructively by placing single unit impulses at the very ends of $x$ and $h$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because $\tilde{x}$ is padded with zeros for all $k \geq L_1$, the $M$-point circular convolution sum only needs to run over $0 \leq k \leq L_1 - 1$. "
                    r"Since $0 \leq n < M$ and $0 \leq k < L_1 \leq M$, the difference $n - k$ always lies strictly inside the interval $(-M, M)$, meaning modular reduction can add at most one copy of $M$."
                ),
                "why_needed": (
                    r"Bounding $n - k \in (-M, M)$ eliminates multiple wrap-arounds at the outset, reducing the modulo operation to a clean two-case split."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Because the empty chairs hold zeros, we do not have to worry about the tail wrapping around the table twice?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! Since the table is already at least as big as each individual list, any spill can loop around the circle at most once.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Splitting the sum at $k = n$ handles both cases explicitly: when $k \leq n$, $(n - k) \bmod M = n - k$ builds $y_{\mathrm{lin}}[n]$; when $k > n$, $(n - k) \bmod M = n - k + M$ builds $y_{\mathrm{lin}}[n + M]$. "
                    r"Higher multiples $n + rM$ ($r \geq 2$) always satisfy $n + rM \geq 2M > L_1 + L_2 - 2$, so every $r \geq 2$ term is identically zero and $y_{\mathrm{cyc}}^{(M)}[n] = y_{\mathrm{lin}}[n] + y_{\mathrm{lin}}[n + M]$."
                ),
                "why_needed": (
                    r"This explicit folding identity isolates the exact corruption term $y_{\mathrm{lin}}[n + M]$ separating circular convolution from linear convolution."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "That two-piece formula is crystal clear: every seat around the circle hears its rightful message plus whatever spilled over from one full lap ahead.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Now our whole job comes down to making sure that spillover piece is dead silent!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For sufficiency, suppose $M \geq L_1 + L_2 - 1$. "
                    r"Then for every $n \geq 0$, $n + M \geq L_1 + L_2 - 1$, which lies beyond the last nonzero entry of $y_{\mathrm{lin}}$; therefore $y_{\mathrm{lin}}[n + M] = 0$ and $y_{\mathrm{cyc}}^{(M)}[n] = y_{\mathrm{lin}}[n]$ identically."
                ),
                "why_needed": (
                    r"This proves the 'if' direction: padding to at least $L_1 + L_2 - 1$ guarantees exact alias-free linear convolution for every pair of input vectors."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Once the table is wide enough to hold the whole conversation in a straight line, the spillover zone falls completely into empty air!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Zero spillover means the circular table behaves identically to a straight dining bar.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For necessity, assume $M \leq L_1 + L_2 - 2$ and test the extremal impulses $x = e_{L_1 - 1}$ and $h = e_{L_2 - 1}$, whose linear convolution is a single spike $y_{\mathrm{lin}}[m] = \delta_{m, L_1 + L_2 - 2}$. "
                    r"At index $n_0 = L_1 + L_2 - 2 - M \in [0, M - 1]$, the true linear value is $y_{\mathrm{lin}}[n_0] = 0$, whereas the wrapped spike lands on $y_{\mathrm{cyc}}^{(M)}[n_0] = y_{\mathrm{lin}}[n_0 + M] = 1 \neq 0$."
                ),
                "why_needed": (
                    r"Exhibiting a concrete failing input for every undersized $M$ proves the 'only if' direction, certifying that $L_1 + L_2 - 1$ is the exact minimal alias-free length."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Putting one lone spike at the tail end of both inputs is the ultimate stress test—if the table is even a single chair short, that spike wraps straight onto an earlier seat that should be zero!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "One crisp counterexample closes the door on every shortcut smaller than the exact linear length.",
                    },
                ],
            },
        ],
    },
    "FE06-T2": {
        "deep_explanation": (
            r"Radix-2 FFT engines require the transform size $N$ to be an exact power of two $2^k$ that is at least the alias-free linear convolution length $S - 1 = L_1 + L_2 - 1$. "
            r"Because $k \mapsto 2^k$ is strictly increasing, the smallest valid length is uniquely $N = 2^{\lceil \log_2(S - 1) \rceil}$, yet evaluating floating-point logarithms directly on billion-scale inputs risks subtle rounding errors right at exact powers of two. "
            r"Theorem 2 eliminates floating-point arithmetic completely by proving the exact integer identity $N = 2^{\mathrm{bit\_length}(S - 2)}$ for all $S \geq 3$ (with the single boundary case $N = 1$ when $S = 2$). "
            r"In code, this reduces each query to one subtraction, one hardware leading-zero count (bit length), and one bit shift—executing in $O(1)$ time with absolute precision up to $10^9$ and beyond."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Suppose I need a shipping crate that only comes in doubling sizes—one, two, four, eight, sixteen—and I have to fit an exact number of items inside. Can I just punch a logarithm button on a calculator to pick the box?",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "urgent",
                "text": "Careful! Decimal calculators love pulling tiny rounding pranks right on exact boundaries! Ask for the box size for a huge exact power of two, and a hair of decimal dust can trick it into ordering a crate twice as big as you actually need.",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Here is the slick carpenter trick instead: subtract one from the target item count, count how many yes-or-no binary switches it takes to write that slightly smaller number, and pick the crate with that exact switch count!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "warm",
                "text": "Every modern processor can count those switches in a single heartbeat with zero decimals involved. It nails exact boundaries cleanly every time, from tiny two-item orders all the way to billion-item batches.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do we subtract one extra step before counting the binary digits?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Suppose your target fits snugly in an eight-slot box—say you need exactly eight slots. Eight itself takes four binary switches, which would overshoot to a sixteen-slot box, whereas seven only takes three switches and lands you squarely on eight!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Oh, clever! Stepping back by one makes exact boundary fits stay in their snug box while anything one slot larger properly bumps up to the next size.",
                    },
                ],
            },
            {
                "question": "Why does the tiniest case of two single-item lists need its own quick check?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "When both lists have length one, the combined answer also has length one, and stepping back by one lands right on zero! Checking that single edge case up front keeps the bit-counting rule clean and positive.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "One single item already sits in a box of size one with zero padding needed—treating that one corner explicitly makes the general formula rock-solid.",
                    },
                ],
            },
            {
                "question": "How fast is counting binary digits compared to using a standard calculator logarithm?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "Processors have a built-in hardware circuit that counts leading zeros in a single instruction cycle! It is not just safer than floating-point math—it is also dramatically faster across tens of thousands of queries.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Faster AND immune to rounding glitches—that is the rarest kind of engineering free lunch.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof first identifies the unique minimal exponent $k^* = \lceil \log_2(S - 1) \rceil$ using the strict monotonicity of $2^k$ and handles the boundary case $S = 2$ directly. "
            r"For $S \geq 3$, it writes down the defining interval $2^{m-1} \leq S - 2 < 2^m$ for $m = \mathrm{bit\_length}(S - 2)$ and shifts every side up by $1$ to prove $\lceil \log_2(S - 1) \rceil = m$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because $2^0 < 2^1 < 2^2 < \dots$ increases strictly with $k$, the condition $2^k \geq S - 1$ is equivalent to $k \geq \log_2(S - 1)$. "
                    r"The smallest integer satisfying that inequality is uniquely the ceiling $k^* = \lceil \log_2(S - 1) \rceil$."
                ),
                "why_needed": (
                    r"This establishes both existence and uniqueness of the target exponent $k^*$ before we rewrite it in pure integer bit operations."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Because each doubling crate is strictly larger than the last, there is never a tie for the smallest crate that fits!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Right—there is one unique winning box size, and now we just need an exact whole-number way to name it.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"When $L_1 = L_2 = 1$, we have $S = 2$ and $S - 1 = 1$. "
                    r"Since $2^0 = 1$ already meets $2^k \geq 1$, the minimal power of two is $N = 1$ (and $S - 2 = 0$ is handled cleanly without asking for the bit length of zero)."
                ),
                "why_needed": (
                    r"Separating $S = 2$ ensures that the general bit-length argument only ever receives strictly positive arguments $u = S - 2 \geq 1$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Always check the smallest legal input! When both clips are just one sample long, box size one already fits with zero fuss.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "And pulling that single tiny case aside guarantees our subtraction never hits zero when we count digits.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For any $S \geq 3$, the integer $u = S - 2 \geq 1$ has bit length $m = \mathrm{bit\_length}(S - 2) = \lfloor \log_2(S - 2) \rfloor + 1 \geq 1$. "
                    r"By the definition of binary length, $m$ is the unique positive integer satisfying $2^{m-1} \leq S - 2 < 2^m$."
                ),
                "why_needed": (
                    r"Framing bit length as an exact half-open integer interval sets up a clean one-step shift from $S - 2$ to $S - 1$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "If a number takes four binary switches, it has to be at least eight and strictly smaller than sixteen—no wiggle room.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "That brackets our slightly trimmed target tightly between two neighboring box sizes!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Adding $1$ to all three parts of $2^{m-1} \leq S - 2 < 2^m$ (using integrality on the right, since $S - 2 \leq 2^m - 1$) yields $2^{m-1} < S - 1 \leq 2^m$. "
                    r"Taking base-$2$ logarithms gives $m - 1 < \log_2(S - 1) \leq m$, which is the exact defining property of $\lceil \log_2(S - 1) \rceil = m$, proving $N = 2^m$."
                ),
                "why_needed": (
                    r"Flipping the strict inequality from the right side to the left side is the algebraic trick that makes exact powers of two stay at $2^m$ while values one larger jump to $2^{m+1}$, certifying exact $O(1)$ bit-shift evaluation."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Adding one slides the boundary neatly so exact powers of two fit comfortably under the upper lid without spilling over.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "One subtraction, one hardware bit-length count, one shift—exact box size every single time with zero decimals!",
                    },
                ],
            },
        ],
    },
    "FE06-C1": {
        "deep_explanation": (
            r"When padding two inputs of combined length $S = L_1 + L_2$ up to the minimal power-of-two FFT size $N = 2^k$, the total number of appended zeros across both vectors is $Z = (N - L_1) + (N - L_2) = 2N - S$. "
            r"Corollary 1 proves tight two-sided bounds on this padding cost: for $k \geq 1$, $Z$ is always at least $S - 2$ (attained when $S - 1$ hits an exact power of two) and strictly less than $3S - 4$ (approached just after crossing a power-of-two threshold). "
            r"This explains why FFT autotuners always see a bounded padding ratio $Z/S \in [1, 3)$, never blowing up arbitrarily as signals grow. "
            r"At the same time, plugging the problem's scale cap $L_1, L_2 \leq 10^9$ into these exact bounds reveals a critical systems trap: worst-case inputs reach $N = 2^{31}$, $2N = 2^{32}$, and $Z = 3{,}221{,}225{,}470$, overflowing both signed and unsigned $32$-bit integers and proving that $64$-bit unsigned arithmetic is strictly mandatory."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "If we keep rounding every signal up to the next doubling box size and stuffing the leftover space with blank zeros, could the empty foam ever end up ten times bigger than the actual items?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Never! Even if you miss a snug box by just one single item and have to jump to a box twice as wide, the total empty foam across both tracks always stays under three times your original cargo.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "urgent",
                "text": "There is a sneaky computer trap hiding right at the billion-item mark, though! When both tracks sit near half a billion items and miss a snug fit by one, the doubled box size slams right past the ceiling of a thirty-two-bit counter!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "Even when your individual inputs look comfortably small enough for a regular thirty-two-bit ledger, doubling the padded size pushes the tally over the edge—so upgrading to a sixty-four-bit register is non-negotiable.",
            },
        ],
        "interactive_qa": [
            {
                "question": "When is the amount of empty padding foam the smallest, and when is it the worst?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Best case is when your combined length lands squarely on a doubling threshold—then you only add about one batch worth of padding total. Worst case is arriving one single item past a threshold, forcing you to leap into the next double-sized crate!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Just like buying hot dog buns—bringing nine guests forces you to open a whole second pack, yet you still never waste more than a fixed fraction.",
                    },
                ],
            },
            {
                "question": "Why does a thirty-two-bit counter break when both inputs are well below two billion?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Look at the chain reaction: two inputs of around five hundred thirty-six million add up just past one billion, which forces the next doubling box up to two billion and change—already breaking a signed counter! Then doubling that box to count zeros in both arrays hits four billion and wraps an unsigned counter right back to zero!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "skeptical",
                        "text": "That is why checking only whether the inputs fit is a classic bug—intermediate doubles and sums are where overflows actually ambush you.",
                    },
                ],
            },
            {
                "question": "How do real graphics-card FFT libraries use this padding ratio?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Autotuners check right away whether a size sits near the snug end or the wasteful three-times end! When padding shoots near the upper limit, they can switch to a mixed-size transform or a direct short filter instead of paying for a mostly empty giant box.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "Knowing the exact worst-case packing foam lets the software pick the smartest truck before loading a single box.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof bounds $Z = 2N - S$ from both sides using the defining minimality inequalities $2^{k-1} + 1 \leq S - 1 \leq 2^k = N$ for $k \geq 1$. "
            r"It then substitutes the worst-case input cap $L_1, L_2 \leq 10^9$ and exhibits the concrete extremal query $S = 2^{30} + 2$ to prove exact $32$-bit overflow and certify $64$-bit unsigned safety."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because $N$ must satisfy the alias-free threshold $N \geq S - 1$, substituting this lower bound directly into $Z = 2N - S$ gives $Z \geq 2(S - 1) - S = S - 2$. "
                    r"Equality holds whenever $S - 1 = 2^k$ hits an exact power of two, leaving zero wasted rounding headroom."
                ),
                "why_needed": (
                    r"This establishes the exact lower bound on total padding cost, proving that even the tightest possible power-of-two fit still requires at least $S - 2$ total zeros across the two padded arrays."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Even on a lucky exact fit, we still pay almost a whole batch of zeros just to keep the circular table from overlapping?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yep! Each track has to leave empty chairs for the other track's tail, so even with zero box waste you still reserve almost a full batch of blank seats.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For $k \geq 1$, minimality of $N = 2^k$ means the previous power of two $2^{k-1}$ was too small, so $S - 1 \geq 2^{k-1} + 1$, or equivalently $S \geq \frac{1}{2}N + 2$. "
                    r"Subtracting this lower bound on $S$ from $2N$ yields $Z = 2N - S \leq 2N - (\frac{1}{2}N + 2) = \frac{3}{2}N - 2$."
                ),
                "why_needed": (
                    r"This upper bound expresses maximum padding directly in terms of the FFT length $N$, proving that at most three-quarters of the combined $2N$ array slots can ever be padding zeros."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Since the smaller crate was definitely too tight, our real cargo has to fill more than half of the bigger crate.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Which immediately caps the total empty foam across both tracks at strictly under three-quarters of the combined space!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Rearranging $S - 2 \geq 2^{k-1}$ for $S \geq 3$ gives $N = 2^k \leq 2(S - 2)$. "
                    r"Plugging this bound into $Z = 2N - S$ yields $Z \leq 4(S - 2) - S = 3S - 8 < 3S - 4$, bounding the padding overhead purely in terms of the input size $S$."
                ),
                "why_needed": (
                    r"Eliminating $N$ shows that total padded zeros never exceed a constant multiple ($< 3\times$) of the original input size $S$, guaranteeing $O(S)$ memory scaling."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "So no matter how awkwardly your numbers miss a doubling mark, the foam never balloons past three times your starting cargo.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "That is reassuring—a guaranteed worst-case budget with no nasty surprises.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Under $L_1, L_2 \leq 10^9$, we have $S - 1 \leq 2 \cdot 10^9 - 1 < 2^{31}$, so $N \leq 2^{31}$. "
                    r"At the legal input $L_1 = L_2 = 2^{29} + 1 \leq 10^9$ ($S = 2^{30} + 2$), we hit $N = 2^{31}$ (overflowing signed $32$-bit `i32`), $2N = 2^{32}$ (overflowing unsigned $32$-bit `u32`), and $Z = 3 \cdot 2^{30} - 2 = 3{,}221{,}225{,}470 > 2^{31} - 1$, proving $64$-bit unsigned integers are strictly required."
                ),
                "why_needed": (
                    r"Pinpointing an exact legal input that overflows both signed and unsigned $32$-bit types proves that $64$-bit arithmetic is not merely defensive—it is mathematically mandatory for correctness."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Look at that concrete stress test right around five hundred thirty-seven million per input: both signed and unsigned thirty-two-bit counters snap cleanly in half!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Moving to sixty-four-bit whole numbers swallows that boundary effortlessly and keeps every single query exact.",
                    },
                ],
            },
        ],
    },
    "FE09-T1": {
        "deep_explanation": (
            r"Every discrete-time linear time-invariant (LTI) finite-impulse-response (FIR) filter is completely specified by how it responds to a single unit impulse $\delta$ at time zero, namely its impulse response $h = \mathcal{T}(\delta)$. "
            r"Because any input signal $x$ can be written as a weighted sum of shifted impulses, linearity scales each echo by $x_k$ and time-invariance shifts the hall's response to $h[n - k]$, proving that the filter output is identically the linear convolution $(x * h)_n$. "
            r"Mapping sequences to generating polynomials $X(z) = \sum x_k z^k$ and $H(z) = \sum h_j z^j$ in the integer polynomial ring $\mathbb{Z}[z]$ reveals an exact algebraic isomorphism: linear convolution corresponds term-for-term to polynomial multiplication $Y(z) = X(z)H(z)$. "
            r"This bridge lets signal-processing filters tap directly into every fast algebraic multiplier—from Karatsuba divide-and-conquer to Kronecker packing and FFT/NTT pipelines—without losing a shred of physical fidelity."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait a second—how can predicting the echo inside a concert hall be the exact same math as multiplying two schoolbook polynomials together?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Walk into an empty auditorium and clap your hands once! Record the fading pattern of bounces off the walls—that single echo recipe tells you everything about the room. Now any melody you play is just a parade of softer and louder claps arriving one beat after another!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "And when you add up all those delayed, scaled echoes landing at the same moment in time, every note combines with every wall bounce in the exact same crisscrossing pattern you use to multiply two brackets of numbers together!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "triumphant",
                "text": "That hidden twin identity is pure gold for engineers. The moment a sound filter turns into polynomial multiplication, we can unleash every super-fast algebraic shortcut ever invented to compute the room echo!",
            },
        ],
        "interactive_qa": [
            {
                "question": "What does 'linear and time-invariant' actually mean in plain English?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Linear means if you clap twice as loud, the echo comes back twice as loud, and two claps together simply add their echoes. Time-invariant means the concert hall does not suddenly change shape five seconds later—a clap at noon echoes the exact same way as a clap at noon-oh-five!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "So a steady, predictable room with no buzzing speakers or moving walls! That makes total sense.",
                    },
                ],
            },
            {
                "question": "Why does matching a sound echo to multiplying polynomials help anyone in practice?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Because mathematicians have spent centuries inventing blazing-fast tricks to multiply polynomials—like splitting them into smaller chunks or packing them into one big whole number. Because the two problems are identical under the hood, audio and radar filters inherit all those speedups for free!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "You solve one algebraic puzzle cleanly, and suddenly hearing aids, seismic sensors, and exact probability calculators all get faster at the same time.",
                    },
                ],
            },
            {
                "question": "How do the powers of the placeholder letter track time delays?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Think of each slot in the polynomial as a timestamp on a conveyor belt! When a note at beat two triggers an echo arriving three beats later, those delays simply add up to beat five—the exact same way exponents add when you multiply two terms together.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Delays add up just like exponents do—no wonder the two worlds snap together like puzzle pieces!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof unfolds in two clean halves: first expanding any finite input $x$ in the shifted unit-impulse basis to derive the FIR convolution formula directly from linearity and time-invariance, and then expanding the polynomial product $X(z)H(z)$ in $\mathbb{Z}[z]$. "
            r"Collecting like powers $z^{k+j} = z^n$ matches the bounded convolution sum term-by-term, certifying that discrete LTI filtering and integer polynomial multiplication are algebraically identical."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Any finite signal $x = (x_0, \dots, x_{N-1})$ can be written as a weighted sum of shifted unit impulses, $x = \sum_{k=0}^{N-1} x_k \delta_k$, where $\delta_k[n] = 1$ only at $n = k$ and $0$ everywhere else."
                ),
                "why_needed": (
                    r"Breaking an arbitrary input into scaled, delayed copies of the single pulse $\delta$ reduces understanding the filter on every possible signal to understanding its response to just one pulse."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So any melody is literally just a sequence of single-beat taps, each scaled to how loud that moment is?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! Like building a whole flipbook movie out of individual still snapshots lined up frame by frame.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Applying the operator $\mathcal{T}$ to $x = \sum_{k=0}^{N-1} x_k \delta_k$, linearity pulls out the sum and the scalar weights $x_k$, while time-invariance guarantees $\mathcal{T}(\delta_k)[n] = h[n - k]$. "
                    r"Combining both rules yields $(\mathcal{T} x)[n] = \sum_{k=0}^{N-1} x_k h[n - k]$."
                ),
                "why_needed": (
                    r"This step directly proves that an LTI operator has no hidden freedom beyond its single impulse response $h$—every output sample is forced to be a weighted sum of delayed copies of $h$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Linearity lets you handle each clap separately and add the results, while time-invariance guarantees each later clap just shifts the same echo pattern down the timeline.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Measure one clean clap, and you can predict the room's exact response to an entire symphony!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because the FIR impulse response $h$ is only nonzero on $\{0, \dots, M - 1\}$, any term with $n - k < 0$ (meaning $k > n$) or $n - k \geq M$ (meaning $k \leq n - M$) vanishes. "
                    r"Trimming the summation index $k$ to the active overlap window $[\max(0, n - M + 1), \min(N - 1, n)]$ recovers the exact finite linear convolution formula $(x * h)_n$."
                ),
                "why_needed": (
                    r"Pinning down the exact nonzero summation bounds avoids out-of-range array accesses and aligns the infinite-time LTI formula with the finite length $L = N + M - 1$ output vector."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "An echo cannot start before the clap happens, and it fades out once the room finishes ringing—so we only sum over the active overlap window!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No wasted work on silence before the sound arrives or after it fades away.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"In the polynomial ring $\mathbb{Z}[z]$, expanding $X(z)H(z) = (\sum_{k=0}^{N-1} x_k z^k)(\sum_{j=0}^{M-1} h_j z^j)$ produces every pair $x_k h_j z^{k+j}$. "
                    r"Grouping all pairs whose exponents sum to $k + j = n$ (so $j = n - k$) yields the coefficient $\sum_{k=k_{\min}(n)}^{k_{\max}(n)} x_k h_{n-k} = y_n$, proving $Y(z) = X(z)H(z)$."
                ),
                "why_needed": (
                    r"Establishing this exact ring isomorphism certifies that any exact algorithm for integer polynomial multiplication produces bit-for-bit identical FIR filter outputs."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Every pair of terms whose beat numbers add up to five gets scooped into the beat-five bucket—identical to multiplying two polynomials!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Physics and algebra shake hands right here: room acoustics and polynomial rings are speaking the exact same language.",
                    },
                ],
            },
        ],
    },
    "FE09-T2": {
        "deep_explanation": (
            r"Exact integer FIR convolution over $N, M \leq 800$ and $|x_i|, |h_j| \leq 10^5$ requires proving that neither fast divide-and-conquer Karatsuba recursion nor base-$2^{64}$ Kronecker packing can ever suffer silent overflow or cross-limb carry corruption. "
            r"Theorem 2 first establishes the tight output bound $|y_n| \leq \min(N, M) A^2 \leq 8 \times 10^{12} < 2^{43}$ and tracks how each of the at most $5$ Karatsuba halving levels can at most double operand magnitudes before reaching the length-$32$ leaf cutoff, proving every intermediate stays below $10^{16} \ll 2^{63} - 1$. "
            r"Second, it shows that evaluating the polynomials at $B = 2^{64}$ and adding a half-word bias $H = 2^{63}$ to every output slot places every biased coefficient $y_n + 2^{63}$ safely in the center of $(0, 2^{64})$. "
            r"By uniqueness of base-$2^{64}$ representation, a single arbitrary-precision integer multiplication recovers all $L$ signed convolution coefficients simultaneously with zero carries bleeding between adjacent limbs."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait—you can really pack hundreds of separate positive and negative filter numbers into ONE giant whole number, multiply it once, and unpack every single answer cleanly without them crashing into each other?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Picture writing a whole ledger of separate store totals on one gigantic cash-register ribbon, leaving huge empty buffer columns between every single store! Before you tally up, you slide a generous starting deposit into each slot so even the biggest loss stays comfortably above zero and never borrows from the store next door.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "focused",
                "text": "And if you use the recursive split-and-combine shortcut on a sixty-four-bit processor instead, you still have to verify the ceiling height! Every level of splitting adds pairs together and can double your numbers, so proving five levels stay way below the sixty-four-bit roof certifies zero wraparound bugs.",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Both fast exact engines rest on the same disciplined habit: measure the worst-case flood level first, then build your lanes wide enough that not a single drop can ever spill over the curb.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do negative numbers threaten to spoil the one-giant-number packing trick?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "If one slot tries to dip below zero, regular grade-school subtraction borrows a one from the column to its left—just like making change from a ten-dollar bill! That borrow smudges your neighbor's answer.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "So giving every column a massive head-start balance right in the middle of its lane means losses only dip down a tiny bit and gains only rise a tiny bit—nobody ever borrows or carries!",
                    },
                ],
            },
            {
                "question": "Why can recursive Karatsuba numbers grow bigger than the final answers?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Because the clever trick multiplies the SUM of the left half and the right half! Every time you split again, adding halves together can double the entries inside the subproblem, so five rounds of splitting can inflate leaf entries thirty-two times before the final subtraction shrinks them back down.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Checking only the final answers would miss that middle spike—checking the peak after five doublings proves even the tallest temporary pile sits hundreds of times below the sixty-four-bit ceiling.",
                    },
                ],
            },
            {
                "question": "Why pick a lane width of sixty-four bits for the giant-number packing?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "Sixty-four bits is the exact natural word size of modern computers and leaves over twenty-one spare bits of safety cushion above our biggest possible output! Unpacking each answer becomes a straight byte slice with zero bit-fiddling.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Wide enough for zero spills AND aligned right on the computer's favorite grid lines—that is neat design.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof bounds both exact integer strategies from the same worst-case product estimate $|y_n| \leq \min(N, M) A^2 \leq 8 \times 10^{12}$. "
            r"For Karatsuba, it counts the maximum recursion depth ($5$ levels down to leaf size $32$) and tracks the factor-of-$2$ growth per level to keep every intermediate well inside signed $64$-bit range; for Kronecker substitution, it centers every coefficient with bias $H = 2^{63}$ inside $(0, 2^{64})$ so base-$2^{64}$ uniqueness prevents all inter-limb carries."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Each output entry $y_n = \sum x_k h_{n-k}$ adds at most $\min(N, M)$ terms, and each term satisfies $|x_k h_{n-k}| \leq A^2$. "
                    r"Under $N, M \leq 800$ and $A = 10^5$, the triangle inequality gives $|y_n| \leq 800 \times 10^{10} = 8 \times 10^{12} < 2^{43}$."
                ),
                "why_needed": (
                    r"This sharp ceiling on every final output entry sets the baseline scale that both the Karatsuba overflow check and the Kronecker lane width depend on."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Even if every single sample hits maximum volume at the exact same instant, each output bucket adds at most eight hundred maxed-out pairs.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Eight trillion sounds huge, yet compared to a sixty-four-bit register it is barely filling a teaspoon in a swimming pool!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Halving an array of length $S \leq 800$ until subproblems drop to the schoolbook cutoff of $32$ takes at most $d = \lceil \log_2(800/32) \rceil = 5$ recursive Karatsuba levels. "
                    r"At each level, forming the middle sum $a_0 + a_1$ can at most double the maximum entry magnitude, so leaf operands never exceed $2^5 A = 32 \times 10^5 = 3.2 \times 10^6$."
                ),
                "why_needed": (
                    r"Tracking depth-dependent magnitude doubling guarantees we do not overlook hidden growth inside Karatsuba's middle product $(A_0 + A_1)(B_0 + B_1)$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Splitting eight hundred in half five times brings us right down to bite-sized thirty-two-element blocks. At worst, folding halves together doubles the numbers five times—a thirty-two-fold bump.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Knowing that exact thirty-two-fold cap tells us precisely how big the numbers can ever grow at the bottom of the recursion.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"At a length-$32$ leaf, multiplying operands bounded by $3.2 \times 10^6$ produces terms capped at $32 \times (3.2 \times 10^6)^2 \approx 3.28 \times 10^{14}$. "
                    r"Combining subproducts via $z_1 - z_0 - z_2$ up the $5$ levels keeps every intermediate value below $10^{16}$, which sits over $900\times$ safely below the signed $64$-bit limit $2^{63} - 1 \approx 9.22 \times 10^{18}$."
                ),
                "why_needed": (
                    r"Bounding both leaf products and parent recombinations certifies that signed $64$-bit integer arithmetic executes the entire Karatsuba tree with zero overflow risk."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Even at the highest point of the whole five-story climb, the numbers stay almost a thousand times beneath the sixty-four-bit ceiling!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "That is massive breathing room—no need for slow extra-wide arithmetic inside the fast loop.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Evaluating the ring identity $Y(z) = X(z)H(z)$ at base $z = B = 2^{64}$ and adding the bias geometric sum $\sum_{n=0}^{L-1} H B^n$ (with $H = 2^{63}$) yields $Q = \sum_{n=0}^{L-1} (y_n + 2^{63}) B^n$. "
                    r"Because $|y_n| \leq 8 \times 10^{12} \ll 2^{63}$, every shifted coefficient satisfies $0 < y_n + 2^{63} < 2^{64} = B$, so base-$B$ uniqueness guarantees zero carries across limbs and exact extraction of every $y_n$."
                ),
                "why_needed": (
                    r"This proves the correctness of signed Kronecker packing, turning an entire FIR convolution into a single native big-integer multiplication with zero carry interference."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Centering every slot right at the halfway mark of its sixty-four-bit lane leaves huge empty guardrails on both the high side and the low side.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Multiply once, slice off each lane, subtract the head-start deposit, and every single positive or negative filter output lands bit-perfect!",
                    },
                ],
            },
        ],
    },
    "FE09-T3": {
        "deep_explanation": (
            r"Not every asymptotically faster algorithm wins at every problem size, and Theorem 3 quantifies the exact operation counts separating three major convolution engines at $N = M$. "
            r"Direct schoolbook evaluation executes $N^2$ integer multiplications, Karatsuba splits each problem into three half-size products instead of four to reach $\Theta(N^{\log_2 3}) \approx \Theta(N^{1.585})$ exact integer operations, and radix-2 FFT convolution pads to $K = 2^{\lceil \log_2(2N-1) \rceil}$ to take $\frac{3}{2} K \log_2 K + K$ complex floating-point multiplications. "
            r"At $N = M = 800$, schoolbook requires $640{,}000$ multiplications while Karatsuba drops to roughly $39{,}600$ exact integer ops—right alongside FFT's $35{,}800$ complex multiplications once padding up to $K = 2{,}048$ is factored in. "
            r"Because complex multiplications cost four real multiplications plus trigonometric twiddles and rounding checks, exact Karatsuba and Kronecker methods decisively outperform floating-point FFTs throughout the short-to-medium regime $N \leq 800$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Everyone treats the fast Fourier transform like the undisputed sports car of signal processing—so why would an older whole-number shortcut actually beat it for an eight-hundred-tap filter?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Think about getting across town versus flying across the country! Taking a jet plane crushes a car on a coast-to-coast trip, yet for a fifteen-mile errand across town, driving to the airport, clearing security, and boarding a padded plane takes way longer than just hopping on a smart highway shortcut!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Exactly! For eight hundred samples, the fast transform has to pad all the way up to two thousand forty-eight slots and run three passes of complex decimal math with sine and cosine tables. Meanwhile, splitting the work into three smaller whole-number chunks instead of four skips the whole airport ritual and stays one hundred percent exact!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "Matching the right engine to the actual problem scale is real craft. Knowing the crossover point keeps small filters nimble and exact, and saves the jet plane for truly massive transforms.",
            },
        ],
        "interactive_qa": [
            {
                "question": "How does the divide-and-conquer shortcut manage to do three multiplications instead of four?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Split each list into a front half and a back half. Normally multiplying all combinations takes four smaller products, yet if you multiply the front halves, multiply the back halves, and multiply the sums of both halves, subtracting the first two from the third magically hands you the two middle cross-products for free!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Trading one whole giant multiplication for a couple of cheap additions—and doing that trick over and over down the line—shaves off an incredible amount of work!",
                    },
                ],
            },
            {
                "question": "At what length does the fast Fourier transform finally pull ahead for good?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Once filters grow into the thousands of taps, the gentler long-range growth of the frequency transform easily pays off its padding and setup cost. Up through eight hundred taps, though, exact integer shortcuts win on both speed and precision.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "That is why top math libraries keep a hybrid toolbox—direct loops for tiny arrays, three-way splits for medium arrays, and full frequency transforms for giant ones.",
                    },
                ],
            },
            {
                "question": "Why does one complex multiplication cost so much more than one whole-number multiplication?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Every complex product hides four real decimal multiplications and two additions, plus extra work loading rotation angles and rounding back to whole numbers at the end. Whole-number arithmetic flies straight through the processor with zero conversion overhead!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "No wonder counting 'operations' without checking what is inside each box can be super misleading!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof derives the exact operation count for all three convolution regimes side by side: direct pairwise counting for schoolbook evaluation, the Master Theorem recurrence $T(N) = 3T(\lceil N/2 \rceil) + O(N)$ for Karatsuba splitting, and butterfly counting over three length-$K$ radix-2 transforms for FFT convolution. "
            r"Evaluating all three formulas at $N = 800$ exposes why constant factors, power-of-two padding ($K = 2{,}048$), and complex arithmetic place the crossover above $N = 800$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Schoolbook convolution evaluates every index pair $(k, j) \in \{0, \dots, N - 1\}^2$ exactly once and accumulates $x_k h_j$ into $y_{k+j}$, requiring exactly $N^2$ scalar multiplications."
                ),
                "why_needed": (
                    r"Establishing the exact quadratic baseline $N^2$ quantifies how much redundant work divide-and-conquer and transform methods eliminate."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Direct multiplication is like shaking hands between every person in room A and every person in room B—simple, honest, and eight hundred times eight hundred handshakes.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Great for a living-room party of twenty people, pretty exhausting once you hit eight hundred!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Splitting $A(z) = A_0(z) + z^m A_1(z)$ and $B(z) = B_0(z) + z^m B_1(z)$ at midpoint $m = \lfloor N/2 \rfloor$ expresses $A(z)B(z) = Z_0 + z^m(Z_1 - Z_0 - Z_2) + z^{2m} Z_2$ using only three half-size products: $Z_0 = A_0 B_0$, $Z_2 = A_1 B_1$, and $Z_1 = (A_0 + A_1)(B_0 + B_1)$."
                ),
                "why_needed": (
                    r"This algebraic identity reduces the branching factor from $4$ subproblems to $3$ at every recursive level at the minor expense of linear-time polynomial additions."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Cutting four sub-jobs down to three sounds modest on a single step, yet compounding that savings five layers deep slashes the workload dramatically.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "And every single operation stays in crisp, exact whole numbers!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because each level spawns $3$ half-size recursive calls plus $O(N)$ additions to form sums and recombine outputs, total cost obeys $T(N) = 3T(\lceil N/2 \rceil) + O(N)$. "
                    r"By the Master Theorem (Case 1, since $N^{\log_2 3}$ dominates $N$), this recurrence solves to $\Theta(N^{\log_2 3}) \approx \Theta(N^{1.585})$."
                ),
                "why_needed": (
                    r"Deriving the closed-form exponent $\log_2 3 \approx 1.585$ proves Karatsuba strictly outperforms quadratic $N^2$ convolution with sub-quadratic exact integer scaling."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Going from squaring your size down to raising it to roughly one point five eight five slashes eight hundred squared from six hundred forty thousand down to under forty thousand!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Over sixteen times fewer steps just from refusing to do that fourth product!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Radix-2 FFT convolution zero-pads to $K = 2^{\lceil \log_2(2N-1) \rceil} \in [2N - 1, 4N - 4]$ and executes two forward transforms, $K$ pointwise complex products, and one inverse transform. "
                    r"Since each length-$K$ FFT takes $\frac{1}{2} K \log_2 K$ complex multiplications, the total is $\frac{3}{2} K \log_2 K + K = \Theta(N \log N)$, which wins asymptotically for large $N$ yet loses to exact Karatsuba/Kronecker at $N \leq 800$ due to padding ($K = 2{,}048$), complex-arithmetic cost, and rounding overhead."
                ),
                "why_needed": (
                    r"Putting the exact FFT butterfly formula next to Karatsuba's count explains the real-world crossover quantitatively instead of relying on asymptotic big-O alone."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Once you pad eight hundred all the way up to two thousand forty-eight and multiply every complex step by four real multiplications, the jet plane spends longer taxiing than our exact highway shortcut takes to finish the whole trip!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Asymptotic growth tells you who wins at a million; exact operation counts tell you who actually wins today at eight hundred.",
                    },
                ],
            },
        ],
    },
    "FE10-T1": {
        "deep_explanation": (
            r"In stage $s \in \{1, \dots, k\}$ of an iterative length-$2^k$ radix-2 FFT, the $N/2$ butterfly pairs naturally organize into $G = 2^{k-s}$ blocks of length $L = 2^s$, each pairing elements spaced by half-span $H = 2^{s-1}$. "
            r"Theorem 1 proves that instead of tracking nested group and offset loops $(g, r)$, you can map any linear butterfly rank $t = gH + r \in \{0, \dots, N/2 - 1\}$ directly to its two array addresses by inserting a single $0$ bit (for $i(t)$) or $1$ bit (for $j(t)$) at bit position $s - 1$: $i(t) = ((t \wedge \overline{\mathrm{mask}}) \ll 1) \mid (t \wedge \mathrm{mask})$ and $j(t) = i(t) + H = i(t) \mid 2^{s-1}$. "
            r"Because every index $u \in \mathbb{Z}_N$ uniquely reveals its offset $r(u)$, group $g(u)$, and half-selection bit $b_{s-1}$, the $N/2$ unordered pairs $\{i(t), j(t)\}$ partition the entire array into pairwise disjoint $2$-element sets. "
            r"Moreover, since $i(t)$ and $j(t)$ differ in exactly one bit ($b_{s-1}$), their address bit-parities are always opposite—allowing FPGA dual-bank memories to fetch both operands in parallel every single clock cycle with zero bank conflicts."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "When an audio processor pairs up tens of thousands of samples in every single round, how does it find dance partners so fast without stumbling over loops or accidentally booking the same person twice?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Imagine running a grand ballroom dance where every pair ticket just has a simple lineup number! To assign the two exact dancers for ticket number five, you pry open the ticket's binary digits at one fixed seam and slip a zero in for the first partner and a one in for the second partner!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And here is the hardware magic: because those two badge numbers differ in one single switch, one partner always has an even count of ones and the other always has an odd count of ones! Split your memory warehouse into an even room and an odd room, and both dancers walk out side by side on the exact same beat with zero doorway traffic jams!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "Every single person in the hall gets matched to exactly one partner, nobody sits out, and nobody gets double-booked—all from slipping one single digit into a fixed slot.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does inserting a single zero or one at a fixed spot guarantee nobody gets double-booked?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Try working backwards! Pick any dancer in the ballroom and read their badge: pull out the digit sitting at that fixed seam—it tells you whether they are partner A or partner B—and glue the remaining digits right back together to recover their exact unique ticket number.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Because every badge maps cleanly back to one and only one ticket, no two tickets can ever point to the same dancer!",
                    },
                ],
            },
            {
                "question": "How does that one-switch difference stop memory traffic jams on custom chips?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Normal memory banks only hand out one item per room per tick. Because the two partners' badges are identical everywhere except that single inserted switch, flipping one switch always flips whether the badge has an even or odd total of ones—so they are guaranteed to live in opposite rooms!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "amused",
                        "text": "Like putting left shoes in the east closet and right shoes in the west closet so two helpers can grab a full pair simultaneously every single second!",
                    },
                ],
            },
            {
                "question": "Why is bit-insertion faster than using regular division and remainders to find the group and offset?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "On silicon, division is slow and bulky, whereas splitting a wire bundle and inserting a fixed zero or one wire takes literally zero clock cycles—just straight copper wiring!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "You do not even need a calculator to figure out who pairs with whom—the wires themselves route every partner straight to the right desk.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof first translates the Euclidean division $t = gH + r$ into bitwise masking with $\mathrm{mask} = 2^{s-1} - 1$, showing that shifting the upper bits left by one and combining with $r$ produces $i(t) = gL + r$ and setting bit $s - 1$ produces $j(t) = i(t) + H$ with zero carry. "
            r"It then constructs the explicit inverse map from any address $u \in \mathbb{Z}_N$ back to its unique rank $t(u)$ and side bit $b_{s-1}$, proving that the $N/2$ butterfly pairs form an exact disjoint partition of $\mathbb{Z}_N$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Write any butterfly rank $t \in \{0, \dots, N/2 - 1\}$ in base $H = 2^{s-1}$ as $t = gH + r$ with group $g = \lfloor t / 2^{s-1} \rfloor \in [0, G - 1]$ and offset $r = t \bmod 2^{s-1} \in [0, H - 1]$. "
                    r"Because $\mathrm{mask} = 2^{s-1} - 1$ consists of $(s - 1)$ trailing ones, bitwise AND gives $t \wedge \mathrm{mask} = r$ and the complementary mask isolates the upper bits as $t \wedge \overline{\mathrm{mask}} = g \cdot 2^{s-1}$."
                ),
                "why_needed": (
                    r"Rewriting integer quotient and remainder as two constant-time bitmasks eliminates division and exposes the exact upper and lower bit fields of $t$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So splitting the ticket number into group and spot inside the group is just slicing the binary digits right down the seam?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yes! Everything to the right of the seam is your spot inside the cluster, and everything to the left names which cluster you belong to.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Shifting the upper field left by one bit multiplies it by $2$, turning $g \cdot 2^{s-1}$ into $g \cdot 2^s = gL$, whose lowest $s$ bits are all zero. "
                    r"Since $r < 2^{s-1}$, its nonzero bits lie strictly below bit $s - 1$, so bitwise OR with $r$ has no overlapping ones and equals exact integer addition: $((t \wedge \overline{\mathrm{mask}}) \ll 1) \mid (t \wedge \mathrm{mask}) = gL + r = i(t)$."
                ),
                "why_needed": (
                    r"Proving that the shifted upper bits and masked lower bits never overlap verifies that bitwise OR matches $gL + r$ identically and leaves bit $s - 1$ strictly equal to $0$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Nudging the cluster digits one notch to the left opens up an empty zero slot right at the seam, and the spot digits slide in underneath without touching it!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That empty zero slot is what sets up the partner jump cleanly on the very next step.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because bit $s - 1$ of $i(t) = g \cdot 2^s + r$ is guaranteed to be $0$, adding $H = 2^{s-1}$ triggers zero carries into higher bits and simply flips bit $s - 1$ from $0$ to $1$: $j(t) = i(t) + H = i(t) \mid 2^{s-1}$. "
                    r"Furthermore, since $g \leq G - 1$ and $r \leq H - 1$, $j(t) \leq (G - 1)L + (H - 1) + H = GL - 1 = N - 1 < N$."
                ),
                "why_needed": (
                    r"Confirming zero carry and strict in-bounds indexing ($j(t) < N$) proves both bit-insertion formulas produce valid array indices differing solely at bit $s - 1$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Flipping that open zero slot to a one jumps you straight across the half-block to the matching partner without ever spilling past the end of the hall!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And since nothing else on the badge changes, both partners stay cleanly inside bounds.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Conversely, given any address $u = \sum_{p=0}^{k-1} b_p 2^p \in \mathbb{Z}_N$, dropping bit $b_{s-1}$ uniquely recovers $r(u) = \sum_{p=0}^{s-2} b_p 2^p$, $g(u) = \sum_{p=s}^{k-1} b_p 2^{p-s}$, and rank $t(u) = g(u)H + r(u) \in [0, N/2 - 1]$. "
                    r"Then $u = i(t(u))$ if $b_{s-1} = 0$ and $u = j(t(u))$ if $b_{s-1} = 1$, proving every index belongs to one and only one butterfly pair."
                ),
                "why_needed": (
                    r"Constructing the explicit inverse map certifies bijectivity and pairwise disjointness, guaranteeing safe in-place updates and full parallelization across all $N/2$ butterflies in stage $s$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Read any guest's badge, pluck out that one seam digit, and you immediately know their exact ticket number and which chair they sit in.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Zero overlaps, zero stragglers—every single butterfly in the stage can run safely at the exact same instant!",
                    },
                ],
            },
        ],
    },
    "FE10-T2": {
        "deep_explanation": (
            r"After bit-reversing the input into $A^{(0)}[u] = x_{\mathrm{rev}_k(u)}$, an iterative radix-2 FFT runs $k$ sequential stages where stage $s$ sweeps across blocks of length $L = 2^s$ and updates each disjoint pair $(i, j) = (gL + r, gL + r + H)$ in place using the Danielson–Lanczos butterfly $A^{(s)}[i] = A^{(s-1)}[i] + W_L^r A^{(s-1)}[j]$ and $A^{(s)}[j] = A^{(s-1)}[i] - W_L^r A^{(s-1)}[j]$. "
            r"Theorem 2 proves the exact loop invariant maintained across all stages: right after stage $s$, contiguous block $g$ of length $L$ holds the exact $L$-point DFT of the strided input subsequence $(x_{m \cdot 2^{k-s} + \mathrm{rev}_{k-s}(g)})_{m=0}^{L-1}$. "
            r"Because $W_L^r = e^{-2\pi i r / L} = e^{-2\pi i r G / N} = W_N^{rG}$, every stage can index directly into a single precomputed length-$N$ twiddle table with stride $G = N/L$, avoiding trigonometric recomputation. "
            r"At the final stage $s = k$ ($L = N, G = 1$), the invariant collapses to one length-$N$ block containing the exact $N$-point DFT of the entire input sequence $x$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "So once everyone is seated in bit-reversed order and paired off round by round, how do we actually know that all those little add-and-subtract steps build the true frequency breakdown of the whole song?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Picture an entire stadium of singers starting out as soloists! In round one, neighboring soloists team up into tiny duets; in round two, neighboring duets blend into quartets; and every single round doubles the choir size until one full stadium symphony emerges at the end!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And that little rotation nudge—the twiddle factor—is like gently tuning the second choir's pitch dial by a tiny phase shift before adding and subtracting their voices! Better yet, every single tuning angle can be pulled straight off one shared master dial by taking bigger or smaller steps!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Because each round leaves every merged choir standing right in its own contiguous row of seats, you overwrite the old duet notes directly with the new quartet notes—reaching the complete symphony in place with zero confusion.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does the first stage start out completely valid before a single calculation happens?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "A one-person choir's frequency spectrum is literally just that single person's own voice! So right after the upfront mirror shuffle, every single seat is already a finished one-sample mini-transform waiting to merge.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Talk about an easy head start—everyone begins already in perfect harmony with themselves!",
                    },
                ],
            },
            {
                "question": "Why can every stage share one single precomputed master table of rotation angles?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Think of a clock face marked into sixty-four ticks! When you only need four quarter-turn angles for an early small choir, you just step sixteen ticks at a time around the exact same master clock; on the final round, you step one tick at a time!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "One master clock serves every single round cleanly, saving tons of slow sine and cosine calculations.",
                    },
                ],
            },
            {
                "question": "Why is it safe to overwrite the two seats immediately without ruining another pair in the same round?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Because our earlier partner-assignment rule guaranteed that every pair of seats in a round is completely separate from every other pair! Once you read seat A and seat B into your hands, nobody else in that round will ever touch them.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "So you can write the sum straight back into seat A and the difference straight back into seat B right on the spot!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof proceeds by mathematical induction on stage $s \in \{0, 1, \dots, k\}$, starting from the trivial $1$-point DFTs in $A^{(0)}$ after bit reversal. "
            r"At stage $s$, it verifies via a bit-reversal identity that adjacent stage-$(s-1)$ blocks $2g$ and $2g + 1$ hold the exact even and odd half-DFTs of block $g$'s subsequence, applies the Danielson–Lanczos butterfly with $W_L^r = W_N^{rG}$, and invokes Theorem 1 to guarantee conflict-free in-place overwrites."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"At stage $s = 0$, we have block length $L = 1$ and $G = N$ blocks, where block $g$ is the single entry $A^{(0)}[g] = x_{\mathrm{rev}_k(g)}$. "
                    r"The $1$-point DFT of any single number is itself, and $m \cdot 2^k + \mathrm{rev}_k(g) = \mathrm{rev}_k(g)$ for $m = 0$, confirming the base invariant."
                ),
                "why_needed": (
                    r"Validating stage $s = 0$ links the bit-reversed initial layout directly to the inductive invariant that every subsequent stage preserves."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Right after the bit-reversal shuffle, every individual slot is already a finished one-sample spectrum?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Spot on! One soloist standing alone is already a complete mini-choir of size one.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Assume the invariant holds after stage $s - 1$ (block length $H = 2^{s-1}$, $2G$ blocks). "
                    r"Stage $s$ pairs adjacent blocks $2g$ and $2g + 1$; because $\mathrm{rev}_{k-s+1}(2g + c) = \mathrm{rev}_{k-s}(g) + c \cdot 2^{k-s}$ for $c \in \{0, 1\}$, block $2g$ holds the $H$-point DFT $E[r]$ of the even-indexed entries $(m = 2q)$ and block $2g + 1$ holds the $H$-point DFT $O[r]$ of the odd-indexed entries $(m = 2q + 1)$ of group $g$'s length-$L$ subsequence."
                ),
                "why_needed": (
                    r"Checking this bit-reversal index alignment proves that adjacent memory blocks actually hold the exact even and odd half-DFTs required to merge into the parent $L$-point DFT."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Look how gracefully that mirror-bit alignment pays off: the two neighboring blocks sitting right beside each other turn out to be the exact even and odd halves of the doubled choir!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "No hunting around memory for scattered halves—they are sitting right next door!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"By the Danielson–Lanczos identity, an $L$-point DFT splits into even and odd $H$-point DFTs via $Y[r] = E[r] + W_L^r O[r]$ and, since $W_L^{r + H} = W_L^H W_L^r = -W_L^r$, $Y[r + H] = E[r] - W_L^r O[r]$ for $0 \leq r < H$. "
                    r"Moreover, substituting $L = N/G$ confirms $W_L^r = e^{-2\pi i r / (N/G)} = e^{-2\pi i (rG)/N} = W_N^{rG}$."
                ),
                "why_needed": (
                    r"This step verifies both the butterfly sign symmetry ($+W_L^r$ and $-W_L^r$, cutting multiplications in half) and the exact strided twiddle index $rG$ into the master $N$-point root table."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "One single phase-twist multiplication feeds both halves of the butterfly—add it for the upper note, subtract it for the lower note!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Two output notes for the price of one twist, all pulled straight off the master clock dial.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because Theorem 1 guarantees all $N/2$ pairs $(gL + r, gL + r + H)$ in stage $s$ are mutually disjoint, overwriting $A^{(s-1)}[i]$ and $A^{(s-1)}[j]$ with $Y[r]$ and $Y[r + H]$ never corrupts any unread input. "
                    r"Thus block $g$ holds the exact $L$-point DFT after stage $s$; setting $s = k$ ($L = N, G = 1, \mathrm{rev}_0(0) = 0$) yields the complete $N$-point DFT of $x$ in $A^{(k)}$."
                ),
                "why_needed": (
                    r"Combining disjointness with the completed induction certifies that the entire iterative in-place algorithm outputs the exact $N$-point DFT at stage $k$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "By the final round, all the smaller choirs have merged into one giant block holding the entire frequency spectrum!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Clean, exact, and completely in place from start to finish.",
                    },
                ],
            },
        ],
    },
    "FE10-C1": {
        "deep_explanation": (
            r"Summing the exact per-stage butterfly workload across all $k = \log_2 N$ stages yields the celebrated arithmetic complexity of the radix-2 Cooley–Tukey FFT: $(N/2)\log_2 N$ butterflies in total, costing exactly $(N/2)\log_2 N$ complex multiplications and $N\log_2 N$ complex additions. "
            r"Because Theorem 1 guarantees all $N/2$ butterflies inside any single stage operate on completely disjoint memory addresses, an ideal parallel machine (such as a wide FPGA pipeline or GPU warp array) can execute an entire stage in one synchronized step, giving a circuit parallel depth of just $\log_2 N$. "
            r"For example, a massive $65{,}536$-point transform requires only $16$ sequential rounds and $524{,}288$ butterflies instead of over $4.29$ billion quadratic DFT operations—a speedup exceeding $8{,}000\times$. "
            r"Meanwhile, the bit-insertion address generator computes each butterfly pair in $O(1)$ combinational time, outputting any prefix of $M$ canonical schedule pairs in strict $O(M)$ time."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Just how huge is the difference between doing a classic all-pairs frequency check and running this staged butterfly assembly line on sixty-five thousand samples?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "dramatic",
                "text": "Imagine sixty-five thousand workers on a factory floor! The old way makes every worker shake hands and trade notes with every other worker—over four billion exchanges! Our staged assembly line finishes the exact same job in just sixteen synchronized shifts!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Even better: during each shift, every single pair of workstations is totally independent! Give a chip enough parallel lanes, and all thirty-two thousand pairs finish simultaneously—so the entire giant transform takes just sixteen clock steps from top to bottom!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "Going from billions of steps down to half a million total butterflies—and only sixteen deep when run in parallel—is why real-time wireless, radar, and studio audio are even possible today.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does each butterfly need twice as many additions as multiplications?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Because you twist the second value by the rotation angle just ONCE, and then reuse that twisted piece twice—once by adding it to the first value, and once by subtracting it!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Multiply once, then add and subtract—like slicing one apple in half to feed both halves of the pair!",
                    },
                ],
            },
            {
                "question": "What does 'parallel depth' mean for real hardware like GPUs or telecom chips?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "focused",
                        "text": "Think of a relay race versus a marching band! You cannot start shift two until shift one finishes, so you always have to wait through sixteen sequential shifts. Inside each shift, though, thousands of workers can march completely side by side without waiting on each other!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "That tiny depth of sixteen means even huge signals zip through a pipelined chip in mere microseconds.",
                    },
                ],
            },
            {
                "question": "Why can we generate any slice of the butterfly schedule without running the whole transform?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "Because bit-insertion computes the two addresses for any rank instantly in one tiny step! If a chip verification test only asks for the first two hundred pairs of a giant stage, we print those two hundred pairs directly without ever touching the rest of the array.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Zero wasted prep work—just jump straight to the exact pairs you need!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The corollary counts exact work by multiplying the per-stage butterfly count $G \cdot H = N/2$ (guaranteed disjoint by Theorem 1) across all $k = \log_2 N$ stages. "
            r"Counting $1$ complex multiplication and $2$ complex additions per butterfly yields the exact total arithmetic counts, while within-stage disjointness establishes parallel depth $\log_2 N$ and $O(1)$ combinational address generation."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"At every stage $s \in \{1, \dots, k\}$, the stage geometry satisfies $G \cdot H = 2^{k-s} \cdot 2^{s-1} = 2^{k-1} = N/2$. "
                    r"By Theorem 1, those $N/2$ butterfly pairs are pairwise disjoint and cover every element of $\mathbb{Z}_N$ once."
                ),
                "why_needed": (
                    r"Confirming that every stage performs the exact same count of $N/2$ non-overlapping butterflies sets up both the total work sum and the parallel depth bound."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So whether we are merging tiny duets on shift one or giant half-stadiums on the last shift, the exact number of pairs stays fixed at half the crowd?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Every single shift! Everybody always partners up once, so there are always exactly half as many pairs as people.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Each butterfly evaluates the single product $t = W_L^r A^{(s-1)}[j]$ once and then forms the sum $A^{(s-1)}[i] + t$ and difference $A^{(s-1)}[i] - t$, costing exactly $1$ complex multiplication and $2$ complex additions/subtractions."
                ),
                "why_needed": (
                    r"Establishing the exact per-butterfly operation cost turns the butterfly count directly into concrete hardware arithmetic counts."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "One twist multiplication, one plus, one minus—that tiny three-step kernel is the heartbeat of every fast Fourier processor on earth!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Simple enough to etch straight into silicon and repeat half a million times a millisecond.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Multiplying $N/2$ butterflies per stage by $k = \log_2 N$ stages yields $(N/2)\log_2 N$ total butterflies, which equals $(N/2)\log_2 N$ complex multiplications and $2 \cdot (N/2)\log_2 N = N\log_2 N$ complex additions/subtractions."
                ),
                "why_needed": (
                    r"This closed-form operation tally gives the exact non-asymptotic flop count needed to size DSP budgets and benchmark FFT kernels."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Half a million butterflies for sixty-five thousand points—compare that to over four billion multiplications the slow way!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No wonder engineers guard every single factor of two in that formula.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because all $N/2$ pairs within stage $s$ are disjoint, they have zero intra-stage data dependencies and can run in parallel depth $1$, yielding total parallel depth $k = \log_2 N$ across all stages. "
                    r"Likewise, Theorem 1's fixed-width bit-insertion computes each pair $(i(t), j(t))$ in $O(1)$ combinational time, generating $M$ requested pairs in $O(M)$ total time."
                ),
                "why_needed": (
                    r"This certifies both the optimal logarithmic latency of parallel FFT hardware and the exact $O(M)$ runtime of the FE10 address-schedule query."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Zero dependencies inside a shift means a parallel chip tears through all sixteen shifts in sixteen ticks flat.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "And pulling out any slice of addresses takes pure constant time per pair—no wasted loops anywhere!",
                    },
                ],
            },
        ],
    },
    "FE16-T1": {
        "deep_explanation": (
            r"The circular right-shift operator $S_d$ slides every entry of a length-$N$ signal forward by $d$ slots modulo $N$, acting as a pure permutation matrix that neither creates nor destroys signal energy. "
            r"Theorem 1 proves two fundamental structural facts: first, $S_d$ is unitary with inverse $S_d^{-1} = S_d^\top = S_{(N-d)\bmod N}$, and the DFT matrix $F_N$ completely diagonalizes $S_d$ into pure phase rotations $\mathrm{diag}(1, \omega_N^d, \dots, \omega_N^{(N-1)d})$—meaning a time shift never mixes different frequencies together. "
            r"Second, for any real signal $x \in \mathbb{R}^N$, circular autocorrelation at lag $d$ equals the direct inner product $\langle x, S_d x \rangle$ and obeys exact mirror symmetry $R(d) = R((N - d) \bmod N)$. "
            r"Practically, this lets software compute a circularly shifted copy $y = S_d x$ via two contiguous slice copies and evaluate $R(d) = \sum x_i y_i$ in a single branch-free inner-product loop without ever running modulo instructions inside the inner sum."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "If I take a repeating drum loop and nudge it three beats to the right around a circle, why does checking how well it lines up with itself give the exact same score as nudging it three beats to the left?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Picture two identical rings of glowing festival lanterns stacked right on top of each other! Whether you spin the top ring three lanterns clockwise or spin the bottom ring three lanterns clockwise—which looks just like spinning the top ring backwards—the exact same pairs of lanterns wind up shining through each other!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "And if you view that lantern spin through a frequency prism instead, something even cleaner happens: spinning the whole ring never changes how bright any pure tone is or blends one pitch into another—it simply rotates each pure tone's timing needle cleanly by a fixed angle!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Better yet for coding: because sliding forward matches comparing against the shifted ring, you can build the rotated ring with two clean memory slices and multiply straight across without slow wrap-around math inside the hot loop!",
            },
        ],
        "interactive_qa": [
            {
                "question": "What does it mean for a circular shift to be 'unitary' in everyday terms?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "It means spinning the ring preserves every bit of total energy and every angle between signals! Just like rotating a photograph on a turntable never stretches or shrinks the picture, a circular shift merely changes where each sample sits without distorting its strength.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "And spinning backwards by the same number of clicks undoes the spin completely—clean and lossless!",
                    },
                ],
            },
            {
                "question": "Why does a time shift never mix low notes into high notes in the frequency view?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "excited",
                        "text": "Because pure musical tones are smooth repeating waves! If you slide a smooth sine wave sideways by three beats, it is STILL the exact same pitch with the exact same height—only its starting crest shifted along the timeline!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "That is why the frequency transform turns every complicated circular shift into simple one-by-one phase twists—zero cross-talk between pitches!",
                    },
                ],
            },
            {
                "question": "How does replacing the lag formula with an inner product speed up real code?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Normally checking every lag pair forces the computer to run a remainder check on every single sample to wrap past the end of the array. Copying the tail and head once into a shifted buffer lets the processor blast straight through both arrays with SIMD vector math!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "One tidy rotation up front, then pure straight-line cruise control!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof establishes unitarity directly from the bijectivity of modular shift $i \mapsto (i - d) \bmod N$, then substitutes $m = (n - d) \bmod N$ inside the DFT sum to prove that $F_N$ diagonalizes $S_d$ into phase multipliers $\omega_N^{kd}$. "
            r"Finally, re-indexing the autocorrelation sum via $j = (i + d) \bmod N$ simultaneously proves both the inner-product identity $R(d) = \langle x, S_d x \rangle$ and the even circular lag symmetry $R(d) = R((N - d) \bmod N)$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because $i \mapsto (i - d) \bmod N$ is a one-to-one mapping on $\mathbb{Z}_N$, the matrix $S_d$ is a real permutation matrix, which immediately implies $S_d^* = S_d^\top = S_d^{-1}$. "
                    r"Composing $S_{(N - d) \bmod N}$ with $S_d$ shifts indices by $-(N - d) - d = -N \equiv 0 \pmod{N}$, proving $S_d^{-1} = S_{(N - d) \bmod N}$."
                ),
                "why_needed": (
                    r"Proving that $S_d$ is unitary guarantees it preserves Euclidean norms ($\|S_d x\|_2 = \|x\|_2$) and identifies its exact inverse as the complementary circular shift."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Spinning a twelve-hour carousel forward by three seats and then forward by nine more seats brings every horse right back to start!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly—and since nobody ever hops off the carousel, the total weight and energy never change by an ounce.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Evaluating the $k$-th DFT entry of $S_d x$ gives $(F_N S_d x)_k = \sum_{n=0}^{N-1} x_{(n-d) \bmod N} \omega_N^{kn}$. "
                    r"Substituting $m = (n - d) \bmod N$ (so $n \equiv m + d \pmod{N}$ and $\omega_N^{kn} = \omega_N^{kd} \omega_N^{km}$) factors out $\omega_N^{kd}$ to yield $\omega_N^{kd} (F_N x)_k$, proving $F_N S_d F_N^{-1} = \mathrm{diag}(1, \omega_N^d, \dots, \omega_N^{(N-1)d})$."
                ),
                "why_needed": (
                    r"This proves the discrete Fourier time-shift theorem: every circular shift operator shares the exact same Fourier eigenbasis and acts as pure diagonal phase multiplication in frequency space."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Relabeling the loop pulls one clean phase factor straight outside the sum—proving each frequency bin spins purely on its own axis!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "That diagonal phase twist is also how radar and wireless receivers measure tiny timing offsets straight from frequency phase slopes.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Starting from $R(d) = \sum_{i=0}^{N-1} x_i x_{(i+d) \bmod N}$, substitute $j = (i + d) \bmod N$. "
                    r"As $i$ traverses $\mathbb{Z}_N$ once, $j$ also traverses $\mathbb{Z}_N$ once with $i = (j - d) \bmod N$, so $x_i = (S_d x)_j = y_j$ and $R(d) = \sum_{j=0}^{N-1} y_j x_j = \langle x, S_d x \rangle$."
                ),
                "why_needed": (
                    r"Equating $R(d)$ with the inner product $\langle x, S_d x \rangle$ turns lag-$d$ autocorrelation into a simple vector dot product between $x$ and its already-computed circular right-shift $y = S_d x$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Just relabeling which seat you call 'start' proves that pairing each sample with a friend three steps ahead gives the exact same product as pairing the original array with our shifted copy!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "So once we build the shifted copy, we do not even need a single wrap-around check to get the correlation score.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $(j - d) \bmod N = (j + (N - d)) \bmod N$, the re-indexed sum $\sum_{j=0}^{N-1} x_j x_{(j-d) \bmod N}$ is literally the definition of $R((N - d) \bmod N)$. "
                    r"Therefore $R(d) = R((N - d) \bmod N)$ holds identically for every real signal $x$ and every lag $d \in \mathbb{Z}_N$."
                ),
                "why_needed": (
                    r"This establishes even circular symmetry of real autocorrelation, cutting unique lag values in half and providing a sharp sanity check for signal-processing pipelines."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Stepping backward by three seats around a circle lands on the exact same lantern as stepping forward by nine seats!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That symmetry is why autocorrelation graphs always look like mirror images around the midpoint of the circle.",
                    },
                ],
            },
        ],
    },
    "FE16-T2": {
        "deep_explanation": (
            r"The discrete Wiener–Khinchin theorem establishes a deep duality between time-domain self-similarity and frequency-domain power: for any real signal $x \in \mathbb{R}^N$ with DFT $X = F_N x$, the DFT of its circular autocorrelation vector $R$ equals the squared magnitude spectrum (power spectral density) $|X_k|^2$ bin-for-bin. "
            r"Equivalently, taking the inverse DFT of $|X|^2$ recovers every single lag $R(0), R(1), \dots, R(N - 1)$ simultaneously in $O(N \log N)$ time instead of computing $N$ separate inner products in $O(N^2)$ time. "
            r"Notice what vanishes in $|X_k|^2 = \overline{X_k} X_k$: all phase angles cancel out completely, proving that circular autocorrelation depends strictly on how much energy lives at each frequency and is completely blind to how those frequency components were shifted in time. "
            r"This explains why radar echo detectors, radio-astronomy pulsar pipelines, and speech pitch trackers can leap cleanly back and forth between rhythmic repetition in time and bright spectral peaks in frequency."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait—if I want to spot a hidden repeating beat in a noisy recording, why do audio engineers say sliding the song against itself in time and measuring the brightness bars on an equalizer are secretly the same thing?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Think of two totally different detectives solving the exact same rhythm mystery! Detective One slides a copy of the drum track past itself beat by beat to find where the kicks lock up. Detective Two just looks at the glowing volume bars on a stereo equalizer, squares every bar's height, and translates that brightness pattern right back into timing delays!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "And here is the astonishing twist: those two completely different methods give the EXACT same numbers down to the last decimal! Every bit of timing offset cancels out when you square the bar heights, leaving pure rhythmic structure behind.",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "triumphant",
                "text": "Whenever you need ALL possible delay scores at once—like scanning a radio telescope stream for a faint spinning pulsar—squaring the frequency bars and jumping back runs in one quick blink instead of checking thousands of shifts one by one!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does squaring each frequency bar erase the original timing offsets?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Each frequency bin has a brightness and a clock-hand angle. Multiplying a value by its mirror-flipped twin spins the clock hand forward and backward by the exact same angle—so the angle cancels straight to zero, leaving only pure brightness squared!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "And that makes total sense! Shifting a song two seconds later should never change its internal beat pattern, so the delay scores ought to ignore starting time!",
                    },
                ],
            },
            {
                "question": "If two different songs have the exact same frequency brightness bars, do they have the exact same self-similarity scores?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "thoughtful",
                        "text": "Yes! Even if you scramble the starting phases of every musical note so the two tracks sound totally different to your ear, as long as every pitch carries the same total energy, their circular self-similarity scores match identically at every single lag!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "amused",
                        "text": "That is also why you cannot uniquely reconstruct a melody from its autocorrelation alone—squaring the spectrum throws away the phase recipe.",
                    },
                ],
            },
            {
                "question": "When is this equalizer shortcut better than sliding the track directly?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Whenever you want the full curve across ALL delays—hundreds or thousands of lags at once! Computing every lag directly takes size-squared work, whereas taking one fast frequency transform, squaring every bar, and transforming back gives you every single lag together at near-linear speed.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "One lag at a time, slide directly; all lags at once, square the equalizer bars!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof computes the $N$-point DFT of the circular autocorrelation vector $R$ directly as a double sum over lag $d$ and index $i$. "
            r"Changing variables to $m = (i + d) \bmod N$ decouples the double sum cleanly into the product of two independent DFT sums $\overline{X_k} X_k = |X_k|^2$ for real $x$, and applying the inverse DFT immediately yields $R(d)$ in terms of the power spectral density."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Substitute the definition $R(d) = \sum_{i=0}^{N-1} x_i x_{(i+d) \bmod N}$ directly into the $k$-th bin of the forward DFT to write $(F_N R)_k = \sum_{d=0}^{N-1} \left(\sum_{i=0}^{N-1} x_i x_{(i+d) \bmod N}\right) \omega_N^{kd}$."
                ),
                "why_needed": (
                    r"Writing out the nested double sum exposes the coupling between $i$, $d$, and $(i + d) \bmod N$ so a clean index substitution can separate the two factors."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "We start by feeding the entire table of delay scores straight into the frequency analyzer to see what comes out?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yep! Put the two sums side by side first, and watch how neatly they untangle in the next step.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Swap the summation order so $i$ is outside, then replace the inner lag variable $d$ with $m = (i + d) \bmod N$. "
                    r"Because $d \equiv m - i \pmod{N}$ and $\omega_N^N = 1$, the phase weight splits cleanly into $\omega_N^{kd} = \omega_N^{km} \omega_N^{-ki}$, completely separating $m$ from $i$."
                ),
                "why_needed": (
                    r"This modular change of variables breaks the dependence between the two indices, converting a coupled double sum into a product of two independent single sums."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Instead of tracking 'start position plus gap', we simply track 'start position and landing position'—and suddenly the two loops untangle completely!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Splitting that rotation angle into landing minus start is the single algebraic move that unlocks the whole theorem.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Factoring the separated sums yields $(F_N R)_k = \left(\sum_{i=0}^{N-1} x_i \omega_N^{-ki}\right) \left(\sum_{m=0}^{N-1} x_m \omega_N^{km}\right)$. "
                    r"The second factor is $X_k$; because $x \in \mathbb{R}^N$ is real-valued and $\omega_N^{-ki} = \overline{\omega_N^{ki}}$, the first factor equals $\overline{X_k}$, giving $(F_N R)_k = \overline{X_k} X_k = |X_k|^2$."
                ),
                "why_needed": (
                    r"Using realness of $x$ identifies the negative-exponent sum as the exact complex conjugate $\overline{X_k}$, proving that every frequency bin of $R$ is nonnegative and equals $|X_k|^2$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "One sum spins forward to give the frequency bar, and the twin sum spins backward to give its exact mirror conjugate—multiply them together and you get pure squared bar brightness!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "All the angles cancel right out, leaving pure frequency power!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Applying the inverse DFT $F_N^{-1} = \frac{1}{N} F_N^*$ to both sides of $F_N R = |X|^2$ recovers the circular autocorrelation at every lag $d$: $R(d) = \frac{1}{N} \sum_{k=0}^{N-1} |X_k|^2 \omega_N^{-dk}$."
                ),
                "why_needed": (
                    r"Inverting $F_N$ completes the exact two-way duality, enabling $O(N \log N)$ computation of the entire autocorrelation sequence via two FFTs."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Flip back from frequency to time, and every single delay score drops out at once!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Self-similarity in time and power across frequencies are two faces of the exact same coin.",
                    },
                ],
            },
        ],
    },
    "FE16-C1": {
        "deep_explanation": (
            r"Corollary 1 combines Cauchy–Schwarz with shift unitarity (Theorem 1) to prove that circular autocorrelation can never exceed its zero-lag energy peak: $|R(d)| \leq R(0) = \|x\|_2^2$, with equality if and only if shifting $x$ by $d$ reproduces $+x$ (exact period-$d$ repetition) or $-x$ (exact anti-periodic sign flip). "
            r"Under FE16's scale limits ($N \leq 16{,}384$ and $|x_i| \leq 10^6$), this peak bound immediately guarantees $|R(d)| \leq 16{,}384 \times 10^{12} = 1.6384 \times 10^{16} < 2^{54} \ll 2^{63} - 1$, certifying that exact signed $64$-bit (and $128$-bit) integer accumulation can never overflow—whereas $64$-bit floating-point arithmetic (`f64`, exact only up to $2^{53} \approx 9.01 \times 10^{15}$) would already drop low-order bits on the worst-case peak. "
            r"Finally, it clarifies a vital algorithmic trade-off: while Wiener–Khinchin FFTs shine when computing all $N$ lags simultaneously in $\Theta(N \log N)$ time, querying a single lag $d$ takes just $N$ exact integer multiply-adds in $\Theta(N)$ time, strictly beating the two-FFT pipeline in both speed and exactness."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait—we just heard how amazing the frequency equalizer trick is for computing autocorrelation, so why would we skip it and just multiply directly when we only care about one single delay?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "First, picture overlapping two identical transparent photographs! No matter how far sideways you slide the top photo, the brightest, crispest alignment is ALWAYS right on top of itself at zero shift—unless the wallpaper literally repeats itself or flips light and dark cleanly!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "focused",
                "text": "And second, think about walking into a coffee shop for ONE cup of coffee versus hiring a catering truck! If you need all sixteen thousand delay scores, fire up the frequency catering truck. If you only need ONE single delay score, walking straight down the list once in exact whole numbers is faster AND never loses a single digit to decimal rounding!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "Even at maximum loudness across sixteen thousand samples, that zero-shift peak sits cleanly inside a sixty-four-bit whole-number counter—whereas standard computer decimals actually start dropping the last digit right near the peak!",
            },
        ],
        "interactive_qa": [
            {
                "question": "When can a shifted copy actually tie the zero-shift peak score?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Only in two special cases: either the pattern repeats itself identically after that shift—like a striped fence sliding over by one full stripe—or every single value flips to its exact negative twin, hitting the exact negative peak!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "So any pattern that is not a pure repeating loop is guaranteed to drop strictly below its zero-shift high score.",
                    },
                ],
            },
            {
                "question": "Why does standard decimal math fail right near the worst-case peak?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "urgent",
                        "text": "Standard sixty-four-bit decimals can only count every single whole number accurately up to around nine quadrillion. Our maximum peak reaches sixteen quadrillion—past that line, decimals start skipping odd numbers, whereas a sixty-four-bit whole-number counter stays razor-sharp all the way to nine quintillion!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Whole-number accumulation gives you exact answers with more than five hundred times extra headroom to spare.",
                    },
                ],
            },
            {
                "question": "How do engineers decide between direct multiplication and the frequency transform in practice?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "Count how many delays you actually need! Need one delay—or even a handful—run direct exact dot products in straight linear time. Need hundreds or all sixteen thousand delays at once, switch straight to Wiener–Khinchin FFTs!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Never use a bulldozer to plant one tulip, and never use a hand trowel to dig a swimming pool!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The corollary applies the Cauchy–Schwarz inequality together with shift unitarity ($\|S_d x\|_2 = \|x\|_2$) from Theorem 1 to bound $|R(d)| \leq R(0)$ and characterize equality as $S_d x = \pm x$. "
            r"Substituting the FE16 input caps into $R(0) = \|x\|_2^2$ certifies exact $64$-bit/$128$-bit integer evaluation, and comparing $N$ direct integer multiply-adds against two length-$N$ FFTs settles the single-lag complexity advantage."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"From Theorem 1, $R(d) = \langle x, S_d x \rangle$ and $S_d$ is unitary, so $\|S_d x\|_2 = \|x\|_2$. "
                    r"Applying the Cauchy–Schwarz inequality immediately gives $|R(d)| = |\langle x, S_d x \rangle| \leq \|x\|_2 \|S_d x\|_2 = \|x\|_2^2 = R(0)$."
                ),
                "why_needed": (
                    r"This two-line bound proves that zero lag always achieves the maximum autocorrelation magnitude across all $N$ circular shifts, establishing a tight upper envelope for overflow checks."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Because shifting never changes a signal's total energy, no shifted alignment can ever outscore lining the signal right up with itself!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Exact alignment at zero lag is the undisputed ceiling for every single shift.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Cauchy–Schwarz achieves equality if and only if $S_d x$ and $x$ are linearly dependent, i.e., $S_d x = \lambda x$ for some $\lambda \in \mathbb{R}$ (since $x \in \mathbb{R}^N$). "
                    r"Taking norms gives $\|x\|_2 = \|S_d x\|_2 = |\lambda| \|x\|_2$, forcing $|\lambda| = 1$ (for $x \neq 0$), hence $S_d x = +x$ or $S_d x = -x$."
                ),
                "why_needed": (
                    r"Pinning down the exact equality condition explains why radar and GPS synchronization codes are engineered to avoid periodicity ($S_d x = \pm x$), keeping off-peak lags strictly below the zero-lag spike."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "The only way a shifted photo ties the zero-shift match is if it lines up pixel-for-pixel identically—or flips every single light and dark pixel into its exact photographic negative!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "That is why satellite GPS codes are carefully scrambled so no nonzero shift ever comes close to repeating!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Under $N \leq 16{,}384$ and $|x_i| \leq 10^6$, every squared entry obeys $x_i^2 \leq 10^{12}$, so $|R(d)| \leq R(0) = \sum_{i=0}^{N-1} x_i^2 \leq 16{,}384 \times 10^{12} = 1.6384 \times 10^{16} < 2^{54}$. "
                    r"This value sits over $560\times$ safely below the signed $64$-bit limit $2^{63} - 1 \approx 9.22 \times 10^{18}$ (and even further below Rust's `i128`), guaranteeing exact integer evaluation."
                ),
                "why_needed": (
                    r"Checking the concrete worst-case numerical ceiling rules out silent integer overflow while highlighting that `f64` (exact only up to $2^{53}$) would fail on the largest legal inputs."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Sixteen quadrillion crosses the line where sixty-four-bit decimals start blurring, yet sixty-four-bit whole numbers hold it effortlessly with hundreds of times of headroom!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And in one hundred twenty-eight bits, you could practically count grains of sand on a planet without sweating!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Computing a single requested lag $d$ via $R(d) = \sum_{i=0}^{N-1} x_i y_i$ performs exactly $N$ integer multiply-accumulates in $\Theta(N)$ time and $O(1)$ extra arithmetic complexity. "
                    r"By contrast, Wiener–Khinchin FFTs execute two full length-$N$ complex transforms plus $N$ squarings in $\Theta(N \log N)$ floating-point time, making direct exact accumulation strictly faster and exact for single-lag queries."
                ),
                "why_needed": (
                    r"Comparing exact query costs justifies why FE16 uses a direct $\Theta(N)$ integer inner product rather than reflexively invoking an FFT."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "One clean pass of sixteen thousand whole-number multiply-adds finishes before an FFT even warms up its sine tables!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Simpler, faster, and one hundred percent exact—hard to argue with a triple win.",
                    },
                ],
            },
        ],
    },
    "XE18-T1": {
        "deep_explanation": (
            r"In the ring of Gaussian integers $\mathbb{Z}[i] = \{a + ib : a, b \in \mathbb{Z}\}$, the squared magnitude $\mathcal{N}(x + iy) = x^2 + y^2$ satisfies the classical Brahmagupta–Fibonacci multiplicativity identity $\mathcal{N}(u_k v_k) = \mathcal{N}(u_k)\mathcal{N}(v_k)$ with exact integer arithmetic. "
            r"Summing across all $N$ frequency bins of a pointwise Hadamard spectrum product $z = u \odot v$ shows that total spectral energy equals $E = \sum_{k=0}^{N-1} (a_k^2 + b_k^2)(c_k^2 + d_k^2)$, providing an independent algebraic cross-check on the multiplied spectrum. "
            r"Furthermore, when $u = F_N x$ and $v = F_N h$ are the DFTs of time-domain signals $x$ and $h$, the circular convolution theorem gives $z = F_N(x *_N h)$ and Parseval's unitary energy theorem yields $E = N \|x *_N h\|_2^2$. "
            r"Thus the exact Gaussian-integer sum $E$ directly tracks the physical energy of the filtered time-domain signal, letting wireless equalizers and matched filters certify gain conservation without ever leaving the frequency domain."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "When a wireless receiver multiplies two frequency profiles bin by bin to clean up a noisy signal, why does the total energy at the end match the energy of the filtered audio back in real time?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Picture every frequency lane holding two little compass arrows—one for your incoming radio signal and one for your filter—each with its own length and compass heading! When you combine two arrows, the new arrow's intensity is simply the first intensity times the second intensity, completely unaffected by which way the compass needles were pointing!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "And because the frequency transform is like rotating a wooden beam without stretching or shrinking it, adding up all those lane intensities across the equalizer gives you the exact scaled energy of the filtered sound wave in real time!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "triumphant",
                "text": "That gives engineers an awesome free sanity check! Compute the total energy by multiplying input lane powers directly, compare it to the energy of your multiplied output bins, and any silent arithmetic bug jumps right off the screen!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do the messy cross-terms vanish completely when you measure a combined compass arrow's energy?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Think of two perpendicular shadows cast by an arrow—east-west and north-south! When you multiply two arrows and square both new shadows to add them up, the forward cross-twist gets subtracted out by the exact equal-and-opposite cross-twist, leaving pure clean length-squared times length-squared!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "A minus two-something and a plus two-something walk straight into each other and vanish into thin air!",
                    },
                ],
            },
            {
                "question": "Why is there an extra factor of the signal length between frequency energy and time energy?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "In the standard unscaled transform, every frequency bin sums across all samples without dividing by the length yet, which scales every frequency amplitude up by the square root of the length—so squared energy naturally picks up one clean factor of the length!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Divide the total equalizer energy by the number of lanes, and you recover the exact time-domain energy down to the last drop.",
                    },
                ],
            },
            {
                "question": "How do real cell-tower receivers use this exact energy balance?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Automatic gain control watches total subband energy right in the frequency domain! Tracking exact energy after filtering tells the receiver immediately if a fading signal needs boosting or if a sudden burst is about to clip the amplifier—without running an extra inverse transform just to measure volume.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "You can check the speaker's volume right on the equalizer board before even sending the sound to the speakers!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof verifies norm multiplicativity by directly expanding $\mathcal{N}(z_k) = (a_k c_k - b_k d_k)^2 + (a_k d_k + b_k c_k)^2$ and canceling the opposite cross terms $\pm 2 a_k b_k c_k d_k$ to factor into $(a_k^2 + b_k^2)(c_k^2 + d_k^2)$. "
            r"Summing over $k = 0, \dots, N - 1$ yields the exact spectral energy formula, which then links directly to time-domain cyclic convolution energy $N \|x *_N h\|_2^2$ via the circular convolution theorem and Parseval's identity."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Substitute the real and imaginary parts of $z_k = u_k v_k$, namely $\mathrm{re}_k = a_k c_k - b_k d_k$ and $\mathrm{im}_k = a_k d_k + b_k c_k$, directly into the Gaussian integer norm $\mathcal{N}(z_k) = \mathrm{re}_k^2 + \mathrm{im}_k^2$."
                ),
                "why_needed": (
                    r"Writing $\mathcal{N}(z_k)$ explicitly in terms of the four integer coordinates $a_k, b_k, c_k, d_k$ sets up a purely elementary algebraic expansion valid over $\mathbb{Z}$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So we just square the east-west part and the north-south part of the combined product and add them together?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right—pure Pythagorean right-triangle math on the combined arrow!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Expanding the two squares yields $(a_k^2 c_k^2 - 2 a_k b_k c_k d_k + b_k^2 d_k^2) + (a_k^2 d_k^2 + 2 a_k b_k c_k d_k + b_k^2 c_k^2)$. "
                    r"The opposite middle terms $-2 a_k b_k c_k d_k$ and $+2 a_k b_k c_k d_k$ cancel identically, and grouping the four remaining terms factors into $(a_k^2 + b_k^2)(c_k^2 + d_k^2) = \mathcal{N}(u_k)\mathcal{N}(v_k)$."
                ),
                "why_needed": (
                    r"This exact cancellation proves the Brahmagupta–Fibonacci identity, guaranteeing that per-bin product energy equals the product of the two input bin energies without any approximation."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Watch those two identical middle terms cancel right on cue—leaving four pure squared terms that fold neatly into first energy times second energy.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "That exact identity is also what gives us our razor-sharp upper bound on peak energy in the very next theorem!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Summing $\mathcal{N}(z_k) = (a_k^2 + b_k^2)(c_k^2 + d_k^2)$ across all frequency bins $k = 0, \dots, N - 1$ yields the exact total spectral energy $E = \sum_{k=0}^{N-1} (a_k^2 + b_k^2)(c_k^2 + d_k^2)$."
                ),
                "why_needed": (
                    r"Aggregating across all $N$ bins connects the individual Gaussian norm property to the global spectral energy scalar $E$ tracked by XE18."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Add up all the lane intensities across the entire equalizer board, and every single lane just multiplies its two input powers together.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No lane ever interferes with any other lane—clean addition all the way down the board.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"When $u = F_N x$ and $v = F_N h$, the circular convolution theorem states $F_N(x *_N h) = u \odot v = z$. "
                    r"Because $\frac{1}{\sqrt{N}} F_N$ is unitary, Parseval's identity guarantees $\|x *_N h\|_2^2 = \left\|\frac{1}{\sqrt{N}} F_N(x *_N h)\right\|_2^2 = \frac{1}{N} \|z\|_2^2 = \frac{E}{N}$, proving $E = N \|x *_N h\|_2^2$."
                ),
                "why_needed": (
                    r"Linking $E$ directly to $\|x *_N h\|_2^2$ gives the integer spectral sum its concrete physical meaning: exact scaled energy of the circularly filtered time-domain signal."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Because the scaled frequency transform preserves length perfectly, total equalizer energy mirrors total time-domain signal energy with zero leakage.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Energy conservation verified mathematically and ready to double-check every hardware filter!",
                    },
                ],
            },
        ],
    },
    "XE18-T2": {
        "deep_explanation": (
            r"When multiplying two length-$N$ Gaussian integer spectra with $N \leq 4{,}096$ and coordinate cap $M = 3{,}000$, individual output coordinates stay moderate ($|\mathrm{re}_k|, |\mathrm{im}_k| \leq 2M^2 = 1.8 \times 10^7 < 2^{25}$), easily fitting inside signed $32$-bit integers. "
            r"However, squaring and summing across all $4{,}096$ bins drives total spectral energy up dramatically: using Theorem 1's sharp multiplicative norm bound (since $|\mathrm{re}_k|$ and $|\mathrm{im}_k|$ cannot both hit $2M^2$ simultaneously), each bin reaches $\mathcal{N}(z_k) \leq 4M^4 = 3.24 \times 10^{14}$ and the grand total hits $E_{\max} = 4NM^4 = 1.327104 \times 10^{18}$. "
            r"That sharp ceiling exposes a classic numerical pitfall: IEEE-754 `f64` floating-point arithmetic can only represent consecutive integers accurately up to $2^{53} \approx 9.007 \times 10^{15}$—falling short of $E_{\max}$ by $147\times$ and losing up to $8$ low-order bits (ULP spacing $256$) near the maximum! "
            r"Conversely, signed $64$-bit integers (`i64`, max $\approx 9.22 \times 10^{18}$) hold $E_{\max}$ with $6.95\times$ exact headroom, while `i128` scales effortlessly to $1.7 \times 10^{38}$ with zero precision loss."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "The input numbers here only go up to three thousand—tiny everyday numbers! How on earth could multiplying them break a high-precision scientific decimal computer?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "dramatic",
                "text": "Watch how fast fourth powers sneak up on you! Multiply two numbers around three thousand and you jump into the millions; square that to measure energy and you blast into the hundreds of trillions; add four thousand bins together and suddenly you are weighing a cargo ship in the quintillions!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "urgent",
                "text": "And standard sixty-four-bit computer decimals run out of fine ruler ticks way back at nine quadrillion! Up at one point three quintillion, the decimal scale literally jumps in rough chunks of two hundred fifty-six—quietly wiping out the last eight bits of your true answer!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Meanwhile, exact sixty-four-bit whole numbers keep every single unit crisp with almost seven times of safety room left over—and one-hundred-twenty-eight-bit counters could absorb a storm a trillion times larger without flinching.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why can't both the real and imaginary parts of a product hit their maximum at the same time?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Picture two compass arrows pointing forty-five degrees northeast! When you multiply them, their angles add up to ninety degrees straight north—so the north-south part hits maximum height while the east-west part drops cleanly to zero!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Oh! If you naively assumed both shadows could max out together, you would overestimate the peak energy by double! Using the multiplicative rule nails the true sharp ceiling.",
                    },
                ],
            },
            {
                "question": "What does it mean that standard decimal math has a step size of two hundred fifty-six near the maximum?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "It means out at one point three quintillion, two neighboring storable decimal numbers sit two hundred fifty-six integers apart! Any true total landing in between gets forcefully snapped to a multiple of two hundred fifty-six, scrambling the last eight binary digits.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "amused",
                        "text": "Like trying to weigh individual strawberries on a highway truck scale that only ticks in two-hundred-fifty-six-pound jumps!",
                    },
                ],
            },
            {
                "question": "Why do individual output values fit in thirty-two-bit counters even though the final energy needs sixty-four bits?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Each output coordinate tops out at eighteen million—comfortably below two billion! It is the squaring step for energy and summing across four thousand lanes that blasts past thirty-two bits and past decimal precision, so promoting to sixty-four-bit or one-hundred-twenty-eight-bit whole numbers before squaring keeps everything spotless.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "thoughtful",
                        "text": "Checking every stage of the pipeline—not just the inputs and not just the individual bins—catches those sneaky explosions early.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof bounds output coordinates first via the triangle inequality, then sharpens the per-bin squared norm using Theorem 1's exact multiplicativity to avoid a factor-of-$2$ overestimate. "
            r"Summing across $N \leq 4{,}096$ yields the attainable ceiling $E_{\max} = 1.327104 \times 10^{18}$, which directly contrasts IEEE-754 `f64`'s $2^{53}$ exact-integer limit against the exact capacity of `i64` and `i128`."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Applying the triangle inequality to $\mathrm{re}_k = a_k c_k - b_k d_k$ and $\mathrm{im}_k = a_k d_k + b_k c_k$ with $|a_k|, |b_k|, |c_k|, |d_k| \leq M = 3{,}000$ gives $|\mathrm{re}_k| \leq M^2 + M^2 = 2M^2 = 1.8 \times 10^7 < 2^{25}$, and identically $|\mathrm{im}_k| \leq 2M^2$."
                ),
                "why_needed": (
                    r"This certifies that every individual complex product coordinate fits easily inside a $32$-bit signed integer while revealing the exact scale fed into the energy squares."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Eighteen million per coordinate is super manageable—well under even a basic thirty-two-bit limit.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right—the calm before the squaring storm!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"A naive bound $\mathrm{re}_k^2 + \mathrm{im}_k^2 \leq (2M^2)^2 + (2M^2)^2 = 8M^4$ is loose by $2\times$ because $\mathrm{re}_k$ and $\mathrm{im}_k$ cannot simultaneously reach $2M^2$. "
                    r"Using Theorem 1 instead, $a_k^2 + b_k^2 \leq 2M^2$ and $c_k^2 + d_k^2 \leq 2M^2$ yield the exact sharp ceiling $\mathcal{N}(z_k) = (a_k^2 + b_k^2)(c_k^2 + d_k^2) \leq 4M^4 = 3.24 \times 10^{14}$, attained when $a_k = b_k = c_k = d_k = 3{,}000$."
                ),
                "why_needed": (
                    r"Proving the tight, attainable per-bin norm ceiling $4M^4$ avoids wasting a full bit of headroom and pinpoints the exact worst-case witness input."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Setting all four inputs to three thousand spins the combined arrow straight onto the vertical axis—zero horizontal part, maximum vertical part, hitting three hundred twenty-four trillion on the nose!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Knowing the exact worst-case input means we can also drop it straight into our test suite to catch any buggy implementation!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Summing the sharp bin bound $\mathcal{N}(z_k) \leq 3.24 \times 10^{14}$ over at most $N = 4{,}096$ bins produces the exact attainable maximum $E_{\max} = 4{,}096 \times 3.24 \times 10^{14} = 1{,}327{,}104{,}000{,}000{,}000{,}000 = 1.327104 \times 10^{18}$."
                ),
                "why_needed": (
                    r"Computing this exact worst-case grand total directly determines which machine number formats preserve exact integer arithmetic and which ones fail."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Multiply three hundred twenty-four trillion by four thousand ninety-six bins, and suddenly we are staring at one point three two seven quintillion!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "From humble inputs of three thousand straight into the quintillions in just two steps!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"IEEE-754 `f64` has a $53$-bit significand and loses unit integer spacing past $2^{53} \approx 9.007 \times 10^{15}$; since $E_{\max} \approx 147.3 \times 2^{53} \in (2^{60}, 2^{61})$, its unit in the last place (ULP) near $E_{\max}$ is $2^{60 - 52} = 256$, dropping up to $8$ low-order bits. "
                    r"By contrast, $E_{\max} < 2^{63} - 1 \approx 9.22 \times 10^{18}$ gives `i64` a $6.95\times$ exact safety margin, and `i128` ($< 1.7 \times 10^{38}$) remains completely overflow-proof."
                ),
                "why_needed": (
                    r"Quantifying the exact $8$-bit `f64` precision loss versus `i64`/`i128` headroom proves why exact integer arithmetic is mandatory for XE18."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "A hundred forty-seven times past the edge of exact sixty-four-bit decimals means standard floats drop eight full bits right at the finish line!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Exact sixty-four-bit or one-hundred-twenty-eight-bit whole numbers keep every single bit intact, guaranteeing zero rounding drift.",
                    },
                ],
            },
        ],
    },
    "XE18-T3": {
        "deep_explanation": (
            r"Multiplying two Gaussian integers $(a_k + i b_k)(c_k + i d_k)$ naively requires $4$ multiplications ($a_k c_k, b_k d_k, a_k d_k, b_k c_k$) and $2$ additions/subtractions. "
            r"Gauss's $3$-multiplication identity computes only $p_1 = a_k c_k$, $p_2 = b_k d_k$, and $p_3 = (a_k + b_k)(c_k + d_k)$, recovering $\mathrm{re}_k = p_1 - p_2$ and $\mathrm{im}_k = p_3 - p_1 - p_2$—eliminating one full multiplication at the expense of three additional additions/subtractions ($3$ mults $+ 5$ adds $= 8$ total ops versus $4$ mults $+ 2$ adds $= 6$ total ops). "
            r"Theorem 3 proves both the exact algebraic identity and the modern hardware engineering trade-off behind it: on FPGA DSP48 slices (where hardware multipliers are scarce) or multi-precision big-integer rings (where multiplication dominates addition), Gauss's $25\%$ multiplier cut is a major win. "
            r"On modern desktop and server CPUs with SIMD/FMA pipelines, however, multiplication and addition execute at nearly identical throughput while shorter dependency chains dominate—making the direct $4$-multiplication bilinear form faster and easier to vectorize."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Wait—if a clever century-old trick cuts the number of multiplications in every single complex product from four down to three, why wouldn't every computer program on earth use it automatically?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Imagine running a neighborhood bakery! Suppose you can bake a tray using either three big ovens and five quick mixing steps, or four ovens and only two quick mixing steps. If ovens are super expensive and scarce—like on a tiny custom chip—saving one oven is huge! If your kitchen already has rows of ultra-fast ovens sitting idle, doing three extra mixing steps actually slows you down!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "That nails modern hardware! On custom radar FPGAs or gigantic multi-thousand-digit arithmetic, multipliers are precious gold, so Gauss's three-product shortcut saves a full quarter of your multiplier budget. On a modern laptop chip with wide vector lanes, four straight multiplications run cleanly in parallel with fewer waiting steps!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "thoughtful",
                "text": "The math is identical down to the last integer, yet picking the winner depends completely on the kitchen you are cooking in.",
            },
        ],
        "interactive_qa": [
            {
                "question": "How does multiplying the two sums magically produce the missing imaginary part?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "When you multiply the sum of the first pair by the sum of the second pair, all four cross-pieces pop out together! Since you already computed the two straight-across pieces for the real part, simply subtracting both of those leaves the exact two cross-pieces you wanted for the imaginary part!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Wait—that is the exact same algebraic flavor as Karatsuba's three-product shortcut for polynomials!",
                    },
                ],
            },
            {
                "question": "What is a 'dependency chain' and why do modern chips care about it?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "In the direct four-product way, all four multiplications can fire off simultaneously on beat one, and the two final combinations finish on beat two! In Gauss's trick, you have to WAIT for the two pre-additions to finish before the third multiplication can even start, and then wait through two subtractions afterward—stretching out the assembly line.",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Fewer total instructions AND a flatter schedule—modern parallel processors love short, wide pipelines.",
                    },
                ],
            },
            {
                "question": "Does Gauss's trick ever risk overflowing an extra bit compared to the direct four-product formula?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Good eye! Adding two inputs bounded by three thousand can reach six thousand before multiplying, so that third product can briefly reach thirty-six million—twice the size of each direct product. Still tiny for sixty-four-bit whole numbers, though worth checking on tight sixteen-bit DSP chips!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Every clever shortcut has a small footprint to check—glad we peeked under the hood!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof verifies Gauss's identity directly by substituting $p_1 = a_k c_k$, $p_2 = b_k d_k$, and $p_3 = (a_k + b_k)(c_k + d_k)$ into $p_1 - p_2$ and $p_3 - p_1 - p_2$. "
            r"It then tallies exact operation counts ($3$ multiplications and $5$ additions/subtractions versus $4$ multiplications and $2$ additions/subtractions) and compares critical-path depth across FPGA DSP slices, big-integer arithmetic, and SIMD CPUs."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"By definition, $p_1 = a_k c_k$ and $p_2 = b_k d_k$, so their difference $p_1 - p_2 = a_k c_k - b_k d_k$ recovers the real part $\mathrm{re}_k$ immediately with zero extra algebra."
                ),
                "why_needed": (
                    r"This confirms the real component matches identically while setting up $p_1$ and $p_2$ for reuse when extracting the imaginary component."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "The real part does not even change—just first product minus second product as usual.",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Right! The real cleverness shows up in how we recycle those exact two numbers on the next line.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Expand $p_3 = (a_k + b_k)(c_k + d_k) = a_k c_k + a_k d_k + b_k c_k + b_k d_k$. "
                    r"Subtracting $p_1 = a_k c_k$ and $p_2 = b_k d_k$ cancels the two diagonal terms identically, leaving $p_3 - p_1 - p_2 = a_k d_k + b_k c_k = \mathrm{im}_k$."
                ),
                "why_needed": (
                    r"This proves Gauss's exact algebraic identity over any commutative ring (including $\mathbb{Z}$), confirming zero rounding error or approximation."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Multiplying the two sums bundles all four pieces into one package, and subtracting the two we already know unwraps the exact imaginary cross-sum.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Not an approximation—exact integer equality down to the very last bit!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Counting primitive integer operations per bin: Gauss computes $2$ input sums ($a_k + b_k$, $c_k + d_k$), $3$ multiplications ($p_1, p_2, p_3$), and $3$ final subtractions ($p_1 - p_2$, $p_3 - p_1$, then minus $p_2$), totaling $3$ mults $+ 5$ adds/subs $= 8$ ops. "
                    r"The direct bilinear formula computes $4$ multiplications and $2$ add/subs $= 6$ ops."
                ),
                "why_needed": (
                    r"An exact operation inventory exposes the true trade-off: Gauss saves $1$ multiplication at the cost of $3$ extra additions/subtractions ($+2$ net scalar operations)."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Three ovens and five mixing bowls equals eight kitchen steps; four ovens and two bowls equals only six steps!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Seeing six total steps versus eight makes the whole speed debate crystal clear.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"When multiplications are substantially costlier than additions—such as FPGA DSP48 multiplier blocks (25% fewer DSP slices) or high-precision big-integer arithmetic—saving one multiplication easily outweighs three additions. "
                    r"On modern superscalar SIMD/FMA CPUs, where integer multiplies and adds share single-cycle pipelined throughput and can fuse into multiply-accumulate instructions, the direct $4$-mult form wins with $25\%$ fewer total ops ($6$ vs. $8$) and a shorter critical path."
                ),
                "why_needed": (
                    r"Connecting the algebraic op count to concrete hardware architectures guides engineers to choose the fastest implementation for their target processor."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "On an FPGA or huge cryptographic numbers, Gauss's trick is a superpower; on a modern SIMD desktop CPU, straight four-multiply vector code flies right past it!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Always match the algebra to the metal running it.",
                    },
                ],
            },
        ],
    },
    "FM01-T1": {
        "deep_explanation": (
            r"Standard FFT-based polynomial multiplication transforms $a$, transforms $b$, multiplies their spectra pointwise, and runs one inverse FFT—costing $3$ full length-$L$ complex FFTs even though both input sequences are purely real. "
            r"Theorem 1 cuts that cost by one-third in a single stroke: after zero-padding both real vectors to the alias-free power of two $L = 2^{\lceil \log_2(N + M - 1) \rceil}$, pack them together into one complex vector $z_n = a_n + i b_n$, compute a single forward FFT $Z = \mathcal{F}_L\{z\}$, square every frequency bin pointwise ($Z \odot Z$), and take one inverse FFT $W = \mathcal{F}_L^{-1}\{Z \odot Z\}$. "
            r"Because squaring $(a + ib)$ in the cyclic convolution algebra yields $(a *_L a - b *_L b) + 2i(a *_L b)$, taking half the imaginary part $\frac{1}{2}\mathrm{Im}(W_k)$ extracts the exact cyclic convolution $(a *_L b)_k$. "
            r"Since $L \geq N + M - 1$ prevents any circular wrap-around, $\frac{1}{2}\mathrm{Im}(W_k)$ equals the exact linear polynomial product $c_k$ across all $0 \leq k \leq N + M - 2$ using only $2$ FFTs instead of $3$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Multiplying two lists through a fast frequency transform normally takes three full trips—transform the first list, transform the second list, then transform the product back. How can you possibly cut out an entire trip?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Because complex numbers are like a two-pocket travel briefcase! When your two lists are plain real numbers, the standard method ships each list in its own half-empty suitcase. Pack the first list in the front pocket and the second list in the side pocket of ONE briefcase, send it through once, square the result, and bring it home!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Remember squaring a sum back in school—when you square two pockets together, the front-times-front and side-times-side pieces stay tucked in the real pocket, while TWICE the front-times-side blend lands cleanly all by itself in the imaginary pocket!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "Just open the side pocket, divide every number by two, and your exact blended polynomial falls straight into your lap—one-third of the entire transform workload vanished without a single shortcut in accuracy!",
            },
        ],
        "interactive_qa": [
            {
                "question": "What happens to the two unwanted self-products hiding in the real pocket?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "amused",
                        "text": "They sit completely quarantined in the real half of the output where we can simply ignore them! Because multiplying real by real or imaginary by imaginary always stays strictly real, they never leak a single drop into the imaginary pocket.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "Like packing dirty laundry in a zippered side compartment so your clean clothes stay spotless on the trip home!",
                    },
                ],
            },
            {
                "question": "Why do we have to divide the imaginary part by two at the end?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "When the briefcase blends with itself, list A meets list B AND list B meets list A—two identical copies of the exact same cross-blend! Adding both copies doubles every entry in the imaginary pocket, so cutting by half restores the exact single product.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "And better yet, dividing by two in binary floating-point is literally just subtracting one from the exponent—zero extra rounding error!",
                    },
                ],
            },
            {
                "question": "Does this two-trip packing trick work if the input lists are already complex numbers?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "skeptical",
                        "text": "Nope! The whole trick relies on both inputs being purely real so that real and imaginary pockets stay strictly separated. If your inputs already fill both pockets of a complex number, there is no spare pocket left to piggyback the second list!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "thoughtful",
                        "text": "Makes total sense—you can only share a suitcase when each person only needed half a suitcase in the first place.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof invokes the cyclic convolution theorem to identify $W = \mathcal{F}_L^{-1}\{Z \odot Z\}$ with the self-convolution $z *_L z$, then expands $(a + ib) *_L (a + ib)$ using bilinearity and commutativity of cyclic convolution to isolate $2i(a *_L b)$ as the exact imaginary part. "
            r"Dividing the imaginary part by $2$ and checking that zero-padding to $L \geq N + M - 1$ eliminates all circular wrap-around pairs immediately yields $c_k = \frac{1}{2}\mathrm{Im}(W_k)$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because $Z = \mathcal{F}_L\{z\}$, the cyclic convolution theorem states that pointwise squaring in frequency ($Z \odot Z$) corresponds to length-$L$ cyclic self-convolution in time: $W = \mathcal{F}_L^{-1}\{Z \odot Z\} = z *_L z$."
                ),
                "why_needed": (
                    r"Translating $W$ back into the time-domain cyclic self-convolution $z *_L z$ lets us expand the real and imaginary components algebraically without touching any trigonometric sums."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Squaring every frequency lane and hopping back to time is identical to circularly blending the packed briefcase with itself?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yes! That is the classic convolution theorem doing all the heavy lifting in one single line.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Substituting $z_m = a_m + i b_m$ into $W_k = \sum_{m=0}^{L-1} z_m z_{(k-m) \bmod L}$ gives $\sum_{m=0}^{L-1} (a_m + i b_m)(a_{(k-m) \bmod L} + i b_{(k-m) \bmod L})$. "
                    r"Grouping real and imaginary pieces and using $a *_L b = b *_L a$ yields $W_k = [(a *_L a)_k - (b *_L b)_k] + 2i(a *_L b)_k$."
                ),
                "why_needed": (
                    r"This quadratic separation proves that the desired cross-convolution $(a *_L b)$ lands exclusively in the imaginary component with clean factor $2$, completely isolated from the self-convolutions in the real component."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Because blending A with B gives the exact same result as blending B with A, the two cross-pieces team up cleanly into twice our target inside the imaginary slot.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Meanwhile the two self-blends stay locked safely inside the real slot where we never have to touch them!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Since $a$ and $b$ are purely real vectors, $(a *_L a)_k - (b *_L b)_k$ and $(a *_L b)_k$ are both purely real numbers. "
                    r"Taking half of the imaginary part therefore extracts $\frac{1}{2}\mathrm{Im}(W_k) = (a *_L b)_k$ with exact algebraic identity."
                ),
                "why_needed": (
                    r"Confirming that the real and imaginary parts do not mix relies critically on $a, b \in \mathbb{R}^L$ and yields the exact extraction rule $\frac{1}{2}\mathrm{Im}(W_k)$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Open the side pocket, divide by two, and out pops the exact circular product!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "Now we just need to make sure circular matches straight-line with no wrap-around.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $a_m = 0$ for $m \geq N$, $b_j = 0$ for $j \geq M$, and $L \geq N + M - 1$, any pair $(m, j)$ with nonzero $a_m b_j$ satisfies $m + j \leq (N - 1) + (M - 1) = N + M - 2 < L$. "
                    r"Thus no wrap-around pair satisfies $m + j = k + L$, proving $(a *_L b)_k = c_k$ for all $0 \leq k \leq N + M - 2$ while using only $2$ FFTs ($1$ forward, $1$ inverse) instead of $3$."
                ),
                "why_needed": (
                    r"Verifying alias-free padding completes the proof that $\frac{1}{2}\mathrm{Im}(W_k)$ equals the exact linear polynomial coefficients $c_k$, cutting FFT runtime by $33\%$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "With enough empty buffer chairs at the end of the packed array, zero wrap-around occurs—so two transforms deliver the exact same polynomial as three!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "A thirty-three percent speed boost purely from packing two real lists into one complex slot.",
                    },
                ],
            },
        ],
    },
    "FM01-T2": {
        "deep_explanation": (
            r"Floating-point FFTs feel risky when you need exact integer polynomial coefficients, because every butterfly adds tiny IEEE-754 rounding errors ($u = 2^{-53} \approx 1.11 \times 10^{-16}$) that accumulate across $\log_2 L$ stages. "
            r"Theorem 2 turns hope into a rigorous mathematical guarantee: using Schatzman's sharp $\ell_2$ normwise error bound for radix-2 FFTs with accurate direct trigonometric twiddles, Parseval's energy identity, and Cauchy–Schwarz, it bounds the worst-case absolute error in $\frac{1}{2}\mathrm{Im}(\widehat{W}_k)$ across all FM01 inputs ($N, M \leq 16{,}384$, $L \leq 32{,}768$, $|a_i|, |b_j| \leq 1{,}000$). "
            r"Because the combined signal energy satisfies $\|z\|_2^2 \leq 3.2768 \times 10^{10}$ and $\log_2 L \leq 15$, the final error never exceeds $6 u (\log_2 L) \|z\|_2^2 \approx 3.27 \times 10^{-4}$—sitting more than $1{,}500\times$ below the $0.5$ half-integer rounding boundary! "
            r"Therefore, rounding each floating-point output to the nearest integer is mathematically guaranteed to recover every single exact coefficient $c_k$ with zero failures on any legal input."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "skeptical",
                "text": "Hold on—we just warned earlier that computer decimals can lose accuracy on huge numbers! How can we trust a decimal-based fast Fourier transform to hand back exact whole-number polynomial coefficients without ever being off by one?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "warm",
                "text": "Picture walking down a straight avenue where every true lamppost stands on an EXACT whole meter mark—one meter, two meters, three meters—and you measure them with a laser tape measure whose worst-case wobble is less than a third of a millimeter!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "You can only pick the wrong lamppost if your wobble drifts past half a meter! Here, even if every single one of sixteen thousand input numbers hits its absolute loudest limit of one thousand, our proved worst-case wobble stays over fifteen hundred times smaller than half a step!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "That is the beauty of a rigorous error ceiling: rounding to the nearest whole number stops being a hopeful guess and becomes a rock-solid mathematical certainty.",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does it matter that we compute the rotation angles directly instead of multiplying them over and over?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "urgent",
                        "text": "If you generate rotation angles by multiplying a tiny starting step thousands of times in a row, tiny rounding errors snowball like a crooked compass walking across a desert! Computing each angle directly from sine and cosine keeps every single twiddle dead-on accurate so Schatzman's tight error bound actually holds.",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "thoughtful",
                        "text": "Measure each post from the starting zero mark instead of stepping end-to-end with a wobbly ruler—smart!",
                    },
                ],
            },
            {
                "question": "When WOULD sixty-four-bit floating-point FFTs actually start making rounding mistakes?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "Watch the error formula: wobble grows with the square of the input values times the length! If your inputs jumped from one thousand up to a million, squared energy would shoot up a million times, blowing straight past the half-unit safety fence—which is when engineers switch to split-FFT or exact modular transforms!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "amused",
                        "text": "Knowing the exact safety fence tells you both when rounding is bulletproof AND the exact moment you need a heavier tool.",
                    },
                ],
            },
            {
                "question": "How is the worst-case wobble less than half a thousandth across thirty-two thousand points?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Sixty-four-bit decimals carry almost sixteen full digits of precision! Even multiplying by fifteen stages and thirty-two billion units of total signal energy only nudges the fourth decimal place—leaving a giant fifteen-hundred-fold safety moat before hitting zero point five!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "A fifteen-hundred-times safety margin is the kind of proof I can sleep soundly on!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof bounds the worst-case floating-point error of the entire two-FFT squaring pipeline end to end: first bounding signal energy $\|z\|_2^2 \leq (N + M)V^2$ and linking it to spectral energy $\|Z\|_2^2 = L \|z\|_2^2$ via Parseval's identity. "
            r"Combining Schatzman's radix-2 $\ell_2$ FFT error bounds ($\epsilon_f, \epsilon_b \leq c_1 u \log_2 L$) with pointwise squaring error and Cauchy–Schwarz bounds every output entry's error by $6 u (\log_2 L)\|z\|_2^2 \approx 3.27 \times 10^{-4} \ll \frac{1}{2}$, proving exact rounding."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"With $z_n = a_n + i b_n$, $N, M \leq 16{,}384$, and $|a_i|, |b_j| \leq V = 1{,}000$, the total squared energy satisfies $\|z\|_2^2 = \|a\|_2^2 + \|b\|_2^2 \leq (N + M) V^2 \leq 32{,}768 \times 10^6 = 3.2768 \times 10^{10}$. "
                    r"By Parseval's theorem for the unnormalized length-$L$ DFT, the spectral energy equals $\|Z\|_2^2 = L \|z\|_2^2$."
                ),
                "why_needed": (
                    r"Bounding $\|z\|_2^2$ and expressing $\|Z\|_2^2 = L \|z\|_2^2$ anchors all downstream normwise FFT rounding perturbations to the worst-case input size."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "First we figure out the loudest total energy our packed briefcase can ever hold across both lists?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! And thanks to energy conservation, the frequency spectrum carries that exact same energy scaled cleanly by the transform length.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"In IEEE-754 `f64` ($u = 2^{-53}$) with direct `sin_cos` twiddles, Schatzman's normwise stability bound guarantees relative $\ell_2$ errors $\epsilon_f = \|\widehat{Z} - Z\|_2 / \|Z\|_2 \leq c_1 u \log_2 L$ for the forward FFT and $\epsilon_b \leq c_1 u \log_2 L$ for the inverse FFT (with $c_1 \leq 4$). "
                    r"Additionally, each pointwise complex squaring $\widehat{Z}_r^2$ introduces at most $|\delta_r| \leq 4u |\widehat{Z}_r|^2$ local rounding error."
                ),
                "why_needed": (
                    r"Quantifying the exact relative error of all three pipeline stages (forward FFT, pointwise square, inverse FFT) allows us to propagate every rounding perturbation rigorously into the final output."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Notice how gracefully FFT rounding grows: only linearly with the number of stages—just fifteen tiny nudges for thirty-two thousand points—not thirty-two thousand nudges!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "The same divide-and-conquer tree that makes the FFT fast also makes it astonishingly stable numerically.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Propagating forward error through squaring (which doubles relative perturbation to $2\epsilon_f$) plus squaring error ($4u$) and inverse error ($\epsilon_b$) yields total spectral error bounded via Cauchy–Schwarz and $|\omega_L^{-kr}| = 1$: "
                    r"$|\mathrm{Im}(\widehat{W}_k - W_k)| \leq |\widehat{W}_k - W_k| \leq (2\epsilon_f + \epsilon_b + 5u) \|Z\|_2^2 / L = (2\epsilon_f + \epsilon_b + 5u)\|z\|_2^2$ (absorbing negligible $O(u^2)$ terms)."
                ),
                "why_needed": (
                    r"Applying Cauchy–Schwarz converts global $\ell_2$ FFT stability into a uniform pointwise error bound valid simultaneously at every single coefficient index $k$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Squaring doubles the tiny forward wobble, then the inverse transform adds one more tiny wobble, and the factor of length cancels right back out cleanly!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "And that guarantees NOT ONE individual output entry can hide a bad spike!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Dividing by $2$ (for $c_k = \frac{1}{2}\mathrm{Im}(W_k)$) and plugging in $c_1 = 4$, $\log_2 L \leq 15$, $u = 2^{-53}$, and $\|z\|_2^2 \leq 3.2768 \times 10^{10}$ yields $\left|\frac{1}{2}\mathrm{Im}(\widehat{W}_k) - c_k\right| \leq 6 u (\log_2 L) \|z\|_2^2 \approx 3.27 \times 10^{-4} \ll \frac{1}{2}$. "
                    r"Because every true $c_k$ is an integer and error stays over $1{,}500\times$ below $0.5$, $\mathrm{round}(\frac{1}{2}\mathrm{Im}(\widehat{W}_k)) = c_k$ holds identically for all $k$."
                ),
                "why_needed": (
                    r"Proving the numerical upper bound sits strictly below $0.5$ turns approximate floating-point FFT execution into a provably exact integer polynomial multiplier."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Zero point zero zero zero three two seven—over fifteen hundred times shy of the halfway mark!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Round to the nearest whole number and you get guaranteed bit-perfect integers on every single legal test case!",
                    },
                ],
            },
        ],
    },
    "FM01-T3": {
        "deep_explanation": (
            r"While Rust achieves peak speed on FM01 via exact `f64` two-FFT squaring, Python's arbitrary-precision integers are implemented in highly optimized C (using Karatsuba and Toom–Cook/NTT under the hood), making signed Kronecker substitution extraordinarily fast and 100% free of floating-point arithmetic. "
            r"Theorem 3 packs $A(x)$ and $B(x)$ into two giant base-$\beta$ integers $\tilde{A} = \sum a_i \beta^i$ and $\tilde{B} = \sum b_j \beta^j$ with $\beta = 2^{36} = 16^9$, multiplies them in one native C call, and adds the uniform bias $\sum H \beta^k$ with $H = 2^{35}$. "
            r"Because every product coefficient satisfies $|c_k| \leq \min(N, M) V^2 \leq 1.6384 \times 10^{10} < 2^{34}$, shifting by $H = 2^{35}$ pins every single limb strictly inside $(2^{34}, 3 \cdot 2^{34}) \subset [0, 2^{36} - 1]$ with a full bit of safety cushion on both sides. "
            r"Better yet, because $\beta = 2^{36} = 16^9$ is an exact power of $16$, converting $\tilde{P}$ to hexadecimal slices every exact coefficient $c_k = d_k - 2^{35}$ out in uniform $9$-character blocks with zero inter-limb carries."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "In Python, writing loops to run a whole fast Fourier transform can be kind of sluggish—how can multiplying just ONE gigantic whole number beat writing a custom transform loop?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Picture handing an entire thirty-page spreadsheet of positive and negative entries to a lightning-fast accountant who ONLY multiplies single giant numbers! You line up all your entries into one mega-number with nine-digit hex lanes between columns, multiply ONCE at C speed, and slice the giant receipt right back into nine-character coupons!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And here is the neatest trick of all: because entries can be negative, we add a big halfway deposit into every output column right after multiplying! Even the most negative product stays comfortably positive in the middle of its nine-character slot, so zero carries or borrows ever leak between neighbors!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "Zero decimals, zero rounding risk, and because thirty-six bits equals exactly nine hexadecimal characters, unpacking sixteen thousand answers is literally just slicing a string nine characters at a time!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why pick thirty-six bits per slot instead of thirty-five or forty?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Each coefficient sits under thirty-four bits in size, so storing both positive and negative values needs thirty-five bits—and bumping up one extra bit to thirty-six gives us BOTH an extra safety guardrail AND an exact multiple of four bits, which means every single slot maps cleanly to exactly nine hexadecimal characters!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Safety cushion AND crisp nine-character alignment for just one spare bit—that is sweet!",
                    },
                ],
            },
            {
                "question": "Wait—if the inputs themselves have negative numbers, how can you pack them into one positive giant number BEFORE multiplying?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Great catch! You do not even have to avoid borrows inside the packed inputs—because the exact polynomial packing rule works identically for negative numbers too! As long as we add the uniform halfway deposit into every output column of the product, every single output slot lands cleanly positive and completely carry-free!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "The packing identity holds with signs intact; the halfway deposit only has to keep the final output slots safely between zero and the top of each lane.",
                    },
                ],
            },
            {
                "question": "Why does slicing a hexadecimal string unpack faster than dividing by the lane width in a loop?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "Converting a base-two giant integer to base sixteen in Python runs in linear time inside C because four bits map directly to one hex character! Doing sixteen thousand giant divisions in a Python loop would take quadratic work, whereas slicing nine characters at a time finishes in a single brisk pass!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Turning sixteen thousand giant divisions into one clean paper-cutter slice—brilliant!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof evaluates the polynomial product $C(x) = A(x)B(x)$ at $x = \beta = 2^{36}$ and adds the bias sum $H \sum_{k=0}^{N+M-2} \beta^k$ to express $\tilde{P} = \sum_{k=0}^{N+M-2} (c_k + H) \beta^k$. "
            r"Bounding $|c_k| < 2^{34}$ proves every shifted digit $c_k + 2^{35}$ sits strictly inside $(2^{34}, 3 \cdot 2^{34}) \subset [0, 2^{36} - 1]$, so uniqueness of base-$\beta$ representation guarantees zero carries and exact limb recovery."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because $\tilde{A} = A(\beta)$ and $\tilde{B} = B(\beta)$, ring evaluation at $x = \beta$ yields $\tilde{A}\tilde{B} = C(\beta) = \sum_{k=0}^{N+M-2} c_k \beta^k$. "
                    r"Adding $H \sum_{k=0}^{N+M-2} \beta^k$ combines term-by-term into $\tilde{P} = \sum_{k=0}^{N+M-2} (c_k + H)\beta^k$."
                ),
                "why_needed": (
                    r"This identity holds unconditionally over $\mathbb{Z}$ regardless of the signs of $a_i$, $b_j$, or $c_k$, expressing $\tilde{P}$ as a base-$\beta$ polynomial whose coefficients are the shifted answers $c_k + H$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So evaluating the two lists at our wide lane spacing and adding the deposit across every column builds a giant sum whose columns hold each shifted answer?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly! Now all we need to prove is that no column overflows its lane or dips below zero.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Each product coefficient $c_k = \sum_{i+j=k} a_i b_j$ sums at most $\min(N, M) \leq 16{,}384$ terms, each bounded by $V^2 = 1{,}000^2 = 10^6$. "
                    r"Hence $|c_k| \leq 16{,}384 \times 10^6 = 1.6384 \times 10^{10}$, which lies strictly below $2^{34} = 17{,}179{,}869{,}184$."
                ),
                "why_needed": (
                    r"Establishing $|c_k| < 2^{34}$ fixes the exact maximum swing of every output coefficient in both the positive and negative directions."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Sixteen point three eight billion sits snugly below seventeen point one eight billion—so thirty-four bits holds the absolute biggest positive or negative swing!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Every coefficient stays safely inside plus-or-minus one quarter of our full thirty-six-bit lane.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Adding the half-lane bias $H = 2^{35}$ shifts the interval $(-2^{34}, +2^{34})$ squarely into $(2^{34}, 3 \cdot 2^{34})$. "
                    r"Since $0 < 2^{34}$ and $3 \cdot 2^{34} < 4 \cdot 2^{34} = 2^{36} = \beta$, every biased coefficient $c_k + H$ is a strictly legal base-$\beta$ digit inside $[0, \beta - 1]$."
                ),
                "why_needed": (
                    r"Keeping every coefficient strictly inside $[0, \beta - 1]$ is the exact necessary and sufficient condition for base-$\beta$ digits to stay carry-free and borrow-free."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Drop every column right into the middle half of its lane—a massive empty buffer below zero and a massive empty buffer below the top wall!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "No column can ever tip over into its neighbor to the left or borrow from the right.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because every nonnegative integer has a unique base-$\beta$ positional expansion with digits in $\{0, \dots, \beta - 1\}$, the $k$-th limb $d_k = \lfloor \tilde{P} / \beta^k \rfloor \bmod \beta$ equals $c_k + H$ identically, so $c_k = d_k - H$ recovers every exact coefficient. "
                    r"Because $\beta = 2^{36} = 16^9$, each limb $d_k$ corresponds cleanly to $9$ hexadecimal digits."
                ),
                "why_needed": (
                    r"Positional uniqueness certifies exact zero-carry extraction across all $N + M - 1$ limbs and justifies $O(N)$ hexadecimal string slicing in Python."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Uniqueness of base notation seals the proof: those nine-character hex chunks are guaranteed to be the exact shifted polynomial coefficients.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Subtract the halfway bias from each chunk, and we have exact integer convolution at C speed without a single floating-point operation!",
                    },
                ],
            },
        ],
    },
    "FM02-L1": {
        "deep_explanation": (
            r"The Number Theoretic Transform (NTT) replaces complex floating-point roots of unity with exact whole-number roots inside a finite prime field $\mathbb{F}_p$, eliminating rounding error completely—provided $p$ is genuinely prime, $p - 1$ contains a large power of two, and we possess a proven primitive root $g$ generating $\mathbb{F}_p^\times$. "
            r"Lemma 1 certifies the industry-standard NTT prime $p = 998{,}244{,}353 = 119 \cdot 2^{23} + 1$ and generator $g = 3$ entirely from first principles without relying on trial division or probabilistic primality tests. "
            r"Using Proth's theorem—which applies because the odd multiplier $m = 119$ is strictly less than $2^{23}$—a single modular exponentiation verifying $3^{(p-1)/2} \equiv -1 \pmod{p}$ forces every prime factor $q$ of $p$ to exceed $2^{23} > \sqrt{p}$, instantaneously proving $p$ is prime! "
            r"Then factoring $p - 1 = 2^{23} \cdot 7 \cdot 17$ and checking that $3^{(p-1)/r} \not\equiv 1 \pmod{p}$ for all three prime divisors $r \in \{2, 7, 17\}$ certifies that $g = 3$ achieves full multiplicative order $p - 1$, unlocking exact NTTs of every power-of-two size up to $2^{23} = 8{,}388{,}608$."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Why does every cryptography and competitive math programmer seem to have the exact bizarre nine-digit number nine hundred ninety-eight million, two hundred forty-four thousand, three hundred fifty-three memorized by heart?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Because it is the ultimate magic clock face! Imagine a giant clock with almost a billion ticks that cannot be divided evenly by ANY smaller number, AND the number of ticks minus one splits cleanly in half TWENTY-THREE times in a row! That lets us run fast Fourier transforms using pure exact whole numbers with zero decimals!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And here is the wildest shortcut: you do NOT have to test thirty thousand possible divisors to prove that giant clock is prime, or walk a billion steps to prove multiplying by three visits every single tick! Just THREE quick modular power checks certify both facts with absolute mathematical certainty!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "One carefully chosen prime and the humble number three power zero-knowledge proofs, post-quantum cryptography, and exact polynomial multiplication around the world.",
            },
        ],
        "interactive_qa": [
            {
                "question": "How can ONE single check prove a nearly billion-sized number is prime without dividing by anything?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Because our number is one more than a giant power of two times a small odd number! When raising three to the halfway exponent lands right on minus one, any hidden prime factor would have to be bigger than that whole giant power of two—which is ALREADY bigger than the square root of our number! No smaller factor can exist!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "Wait—if every possible factor is forced to be larger than the square root, then the number itself HAS to be prime! That feels like a magic trick!",
                    },
                ],
            },
            {
                "question": "Why does checking only three numbers—two, seven, and seventeen—prove that multiplying by three visits almost a billion ticks?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "focused",
                        "text": "Think of a looping train track whose full length factors into twos, a seven, and a seventeen! If a train ever returned to Grand Central early, its shortcut loop length would have to skip at least one of those three prime ingredients. Since skipping two, skipping seven, or skipping seventeen NEVER lands back at one, the train MUST visit every single station!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "Three quick exponent checks rule out every single premature cycle across nearly a billion stations!",
                    },
                ],
            },
            {
                "question": "Why do we need the clock size minus one to divide by such a huge power of two?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Remember how a fast transform keeps splitting signals in half over and over? To run a transform of size thirty-two thousand—or up to eight million—our clock face needs exact whole-number roots that divide the circle into that exact power-of-two number of slices! Twenty-three factors of two handle transforms up to eight million points cleanly!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "warm",
                        "text": "No wonder this single prime became a celebrity across whole-number signal processing!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof certifies primality first via Proth's criterion: writing $p = 119 \cdot 2^{23} + 1$ ($119 < 2^{23}$) and verifying $3^{(p-1)/2} \equiv -1 \pmod{p}$ forces every prime divisor $q \mid p$ to satisfy $q \geq 2^{23} + 1 > \sqrt{p}$, leaving $p$ itself as its only prime divisor. "
            r"It then factors the group order $|\mathbb{F}_p^\times| = p - 1 = 2^{23} \cdot 7 \cdot 17$ and verifies $3^{(p-1)/r} \not\equiv 1 \pmod{p}$ for all three prime factors $r \in \{2, 7, 17\}$, proving $\mathrm{ord}_p(3) = p - 1$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Factor $p - 1 = 998{,}244{,}352 = 119 \cdot 2^{23}$, verifying that $m = 119$ is odd and $m < 2^{23} = 8{,}388{,}608$ (the Proth condition). "
                    r"By binary modular exponentiation, compute $3^{(p-1)/2} = 3^{499{,}122{,}176} \bmod p = 998{,}244{,}352 \equiv -1 \pmod{p}$."
                ),
                "why_needed": (
                    r"Establishing $3^{(p-1)/2} \equiv -1 \pmod{p}$ immediately supplies both $3^{p-1} \equiv (-1)^2 = 1 \pmod{p}$ and the crucial non-triviality witness $3^{(p-1)/2} \not\equiv 1 \pmod{p}$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Raising three to the halfway power lands squarely on minus one around the giant clock!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "And squaring minus one gives plus one—so on the next step, that single halfway hit corners every possible divisor!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Let $q$ be any prime divisor of $p$. Reducing the congruences modulo $q$ gives $3^{p-1} \equiv 1 \pmod{q}$ while $3^{(p-1)/2} \equiv -1 \not\equiv 1 \pmod{q}$ (since $q \neq 2$ as $p$ is odd). "
                    r"Therefore the multiplicative order $\mathrm{ord}_q(3)$ divides $p - 1 = 119 \cdot 2^{23}$ yet does not divide $119 \cdot 2^{22}$, forcing $2^{23} \mid \mathrm{ord}_q(3) \mid (q - 1)$. "
                    r"Hence $q \geq 2^{23} + 1 = 8{,}388{,}609 > 2^{15} = 32{,}768 > \sqrt{p}$ (since $p < 2^{30}$), proving $p$ cannot have two prime factors and is therefore prime."
                ),
                "why_needed": (
                    r"This elementary order argument is the complete proof of Proth's primality test for $p$, guaranteeing $\mathbb{F}_p$ is genuinely a field where every nonzero element has a multiplicative inverse."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Any prime divisor of our nine-digit number gets forced past eight million—yet the square root of a billion is only around thirty-two thousand! Two factors that big would multiply to tens of trillions, which is impossible.",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Zero trial division, zero probability—one hundred percent certified prime!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $p$ is prime, the multiplicative group $\mathbb{F}_p^\times$ is cyclic of order $p - 1 = 119 \cdot 2^{23} = 2^{23} \cdot 7 \cdot 17$. "
                    r"The order $\mathrm{ord}_p(3)$ divides $p - 1$, so it is strictly less than $p - 1$ if and only if it divides $(p - 1)/r$ for at least one prime factor $r \in \{2, 7, 17\}$."
                ),
                "why_needed": (
                    r"Reducing primitivity to just the three maximal proper divisors $(p - 1)/r$ makes testing whether $g = 3$ generates all $998{,}244{,}352$ elements instantaneous."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Since one hundred nineteen breaks into just seven times seventeen, our entire billion-station ring only has three distinct prime gears: two, seven, and seventeen!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "So checking just three maximal shortcut stops is enough to rule out every smaller loop!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Direct binary exponentiation modulo $p = 998{,}244{,}353$ yields $3^{(p-1)/2} \equiv 998{,}244{,}352 \neq 1$, $3^{(p-1)/7} \equiv 779{,}057{,}549 \neq 1$, and $3^{(p-1)/17} \equiv 337{,}827{,}833 \neq 1$. "
                    r"Since none equals $1$, $\mathrm{ord}_p(3)$ cannot divide any proper divisor of $p - 1$, proving $\mathrm{ord}_p(3) = p - 1$ and certifying $g = 3$ as a primitive root."
                ),
                "why_needed": (
                    r"Confirming $g = 3$ generates $\mathbb{F}_p^\times$ guarantees we can construct an exact primitive $N$-th root of unity $\omega_N = 3^{(p-1)/N} \bmod p$ for every power of two $N \leq 2^{23}$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "All three checkpoints miss one cleanly—nine hundred ninety-eight million, seven hundred seventy-nine million, and three hundred thirty-seven million!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That locks in the number three as a full generator of the entire clock face—our exact whole-number transform has a rock-solid foundation.",
                    },
                ],
            },
        ],
    },
    "FM02-T1": {
        "deep_explanation": (
            r"For a transform over the finite field $\mathbb{F}_p$ ($p = 998{,}244{,}353$) to behave like a true Fourier transform with exact invertibility, its modular root $\omega_N = g^{(p-1)/N} \bmod p$ must satisfy two algebraic pillars: exact multiplicative order $N$ and geometric-series orthogonality. "
            r"Theorem 1 proves both pillars for every power of two $N = 2^k$ ($0 \leq k \leq 23$): because $N$ divides $p - 1$ and $g = 3$ has order $p - 1$ (Lemma 1), $\omega_N$ takes exactly $N$ steps to return to $1$, ensuring $\omega_N^d \not\equiv 1 \pmod{p}$ for every nonzero shift $0 < |d| < N$. "
            r"In the prime field $\mathbb{F}_p$ (which has zero divisors only at $0$), the geometric identity $(1 - \omega_N^d)\sum_{k=0}^{N-1} \omega_N^{kd} \equiv 1 - \omega_N^{Nd} \equiv 0 \pmod{p}$ immediately forces every off-diagonal frequency sum to collapse cleanly to $0$, while the diagonal term sums to $N$. "
            r"Finally, because $N < p$ guarantees $\gcd(N, p) = 1$, Fermat's Little Theorem supplies the exact modular inverse $N^{-1} \equiv N^{p-2} \pmod{p}$, proving $\mathcal{T}_N^{-1}(\mathcal{T}_N(a)) = a$ identically with zero floating-point rounding error."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "In normal sound waves, transforming forward and transforming back works because spinning arrows around a circle pull in opposite directions and balance out to zero! How can whole numbers jumping around a giant clock face possibly cancel out to zero like balanced pinwheel spokes?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Even though whole-number clock steps look wild and jagged on the surface, they obey the EXACT same pinwheel balance rule! Multiply a full round of clock-face spokes by one tiny spin, and every spoke just slides into its neighbor's slot—leaving the grand sum unchanged!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "And think about what happens when a number equals itself after being multiplied by something OTHER than one on a prime clock face: the ONLY number on earth that stays put when stretched by a non-one multiplier is ZERO!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "triumphant",
                "text": "So every mismatched index cancels dead to zero, every matching index stacks up neatly to the exact array length, and multiplying by the modular reciprocal restores your original data bit-for-bit with zero rounding dust—ever!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why does it matter so much that the clock size is PRIME for that cancellation trick?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "On a non-prime clock like twelve, three times four equals zero even though neither three nor four is zero! On a prime clock, two nonzero numbers can NEVER multiply to zero—so when one minus the spin is nonzero and their product is zero, the sum is strictly forced to be zero!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "No sneaky zero-divisors allowed—being prime closes every single loophole!",
                    },
                ],
            },
            {
                "question": "What is a 'modular reciprocal' of the array length, since we cannot use fractions like one-fourth?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "playful",
                        "text": "Even without decimals or fractions, every nonzero number on a prime clock has a secret twin that multiplies with it to land right on one! For example, multiplying four by seven hundred forty-eight million and change wraps neatly around our prime clock and lands squarely on one!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "So instead of dividing by four and risking ugly decimals, you multiply by that exact whole-number twin and wrap modulo the prime—instant exact division!",
                    },
                ],
            },
            {
                "question": "Does this mean running forward and backward transforms a million times in a row never drifts by even one bit?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "triumphant",
                        "text": "Not even after a billion round trips! That is why post-quantum encryption and zero-knowledge proofs rely on whole-number transforms—floating-point drift would shatter a cryptographic proof instantly, whereas modular arithmetic stays mathematically eternal!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "awe",
                        "text": "A completely lossless mirror between time and frequency, built purely out of whole numbers.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof first computes the exact cyclic group order $\mathrm{ord}_p(\omega_N) = N$ from Lemma 1's primitive root $g = 3$, then uses the finite-field geometric series identity $(1 - \omega_N^d)S(d) \equiv 0 \pmod{p}$ to establish Kronecker-delta orthogonality $S(d) \equiv N \delta_{d, 0} \pmod{p}$. "
            r"Substituting the forward NTT into the inverse NTT collapses the inner sum to $N a_j$, and multiplying by $N^{-1} \equiv N^{p-2} \pmod{p}$ via Fermat's Little Theorem recovers $\tilde{a} = a$ identically."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Because Lemma 1 proved $\mathrm{ord}_p(g) = p - 1$ and $N = 2^k \mid (p - 1)$ for $0 \leq k \leq 23$, the power $\omega_N \equiv g^{(p-1)/N} \pmod{p}$ has exact multiplicative order $\mathrm{ord}_p(\omega_N) = (p - 1)/\gcd(p - 1, (p - 1)/N) = N$. "
                    r"In particular, $\omega_N^N \equiv 1 \pmod{p}$ while $\omega_N^d \not\equiv 1 \pmod{p}$ for every $1 \leq |d| \leq N - 1$."
                ),
                "why_needed": (
                    r"Guaranteeing that no smaller positive power of $\omega_N$ collapses to $1$ ensures all $N$ frequencies stay distinct and that $1 - \omega_N^d$ is strictly nonzero for every $d \neq 0$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Choosing our step as the right power of three guarantees our pinwheel has the exact target number of distinct spokes without ever landing back on one early!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Every single spoke hits a fresh spot until the final step brings it cleanly home.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Define the geometric sum $S(d) = \sum_{k=0}^{N-1} \omega_N^{kd} \pmod{p}$ for $d \in \{-(N - 1), \dots, N - 1\}$. "
                    r"When $d = 0$, every term is $1$, so $S(0) \equiv N \pmod{p}$. When $d \neq 0$, multiplying by $(1 - \omega_N^d)$ telescopes to $(1 - \omega_N^d)S(d) \equiv 1 - \omega_N^{Nd} \equiv 1 - 1 = 0 \pmod{p}$; since $1 - \omega_N^d \not\equiv 0$ and $\mathbb{F}_p$ is a field (an integral domain), we must have $S(d) \equiv 0 \pmod{p}$."
                ),
                "why_needed": (
                    r"Proving exact orthogonality $S(d) \equiv N \delta_{d, 0} \pmod{p}$ provides the cancellation engine that isolates each single sample $a_j$ during inversion."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Look how clean that telescoping trick is: every shifted sum cancels itself completely to zero, while the aligned zero-shift sum stacks up to one full copy of the array length!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Because the field is prime, nonzero times sum equals zero leaves zero as the ONLY possible answer!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Plug $A_k \equiv \sum_{m=0}^{N-1} a_m \omega_N^{mk} \pmod{p}$ into the inverse NTT formula and swap the sums: $\tilde{a}_j \equiv N^{-1} \sum_{m=0}^{N-1} a_m \left(\sum_{k=0}^{N-1} \omega_N^{k(m-j)}\right) \pmod{p}$. "
                    r"By Step 2, the inner sum $S(m - j)$ vanishes for all $m \neq j$ and equals $N$ when $m = j$, collapsing the sum to $\tilde{a}_j \equiv N^{-1} \cdot N a_j \equiv a_j \pmod{p}$."
                ),
                "why_needed": (
                    r"Collapsing the double sum proves that every cross-talk term $a_m$ ($m \neq j$) vanishes identically, leaving only $N a_j$ ready for exact scaling."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Every single unwanted neighbor vanishes into thin air, leaving only the exact original slot multiplied by the length!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "One last multiplication by the modular twin of the length, and we are home!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Since $1 \leq N \leq 2^{23} < p$ and $p$ is prime, $\gcd(N, p) = 1$, so $N$ is invertible in $\mathbb{F}_p^\times$. "
                    r"By Fermat's Little Theorem ($N^{p-1} \equiv 1 \pmod{p}$), its unique inverse is $N^{-1} \equiv N^{p-2} \pmod{p}$ (and similarly $\omega_N^{-1} \equiv \omega_N^{p-2} \pmod{p}$), certifying $\tilde{a} = a$ identically for all $a \in \mathbb{F}_p^N$."
                ),
                "why_needed": (
                    r"Explicitly guaranteeing the existence and constructive formula for $N^{-1}$ and $\omega_N^{-1}$ completes exact invertibility across all valid transform sizes."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Fermat's little theorem hands us the exact modular inverse of any transform length in one fast exponentiation!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Forward and backward transforms lock together with zero error, powering exact polynomial convolution and modern cryptography.",
                    },
                ],
            },
        ],
    },
    "FM02-T2": {
        "deep_explanation": (
            r"While a standard radix-2 iterative NTT sweeps across the entire array $\log_2 N$ times (combining pairs of sub-transforms at every pass), modern CPUs are frequently bottlenecked by memory traffic and modular-reduction overhead rather than raw arithmetic. "
            r"Theorem 2 unlocks radix-4 decimation-in-time (DIT) butterflies over $\mathbb{F}_p$ ($p = 998{,}244{,}353$) by grouping four length-$q$ sub-transforms ($N = 4q$) simultaneously and harnessing the finite-field quarter-turn root $j_{\mathrm{NTT}} = \omega_N^q \equiv 3^{(p-1)/4} \equiv 911{,}660{,}635 \pmod{p}$, which satisfies $j_{\mathrm{NTT}}^2 \equiv -1 \pmod{p}$ just like the complex imaginary unit $i$. "
            r"Each $4$-point butterfly performs only $3$ twiddle multiplications plus $1$ quarter-turn multiplication by $j_{\mathrm{NTT}}$ (or $j_{\mathrm{NTT}}^{-1} \equiv p - j_{\mathrm{NTT}} = 86{,}583{,}718$ for the inverse NTT) alongside $8$ additions/subtractions, merging $4$ sub-blocks in one cache-resident pass. "
            r"This halves total memory passes from $\log_2 N$ down to $\lceil \frac{1}{2}\log_2 N \rceil$—for $N = 32{,}768 = 2^{15}$, executing $1$ radix-2 stage plus $7$ radix-4 stages ($8$ passes instead of $15$), yielding a dramatic real-world speedup."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "We already saw how merging two halves at a time makes transforms blazingly fast! Why go to the trouble of merging FOUR quarters at once inside our prime clock face?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Picture hauling groceries up from your car! Carrying two bags per trip takes fifteen trips up the stairs; carrying FOUR bags per trip cuts the stair climbs nearly in half to just eight! On fast modern processors, walking back and forth to memory is the real bottleneck—so cutting memory trips in half is a huge win!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And here is the super cool trick: to merge four quarters smoothly in complex audio math, you use the ninety-degree quarter-turn imaginary unit! Our prime clock face has its OWN exact whole-number quarter-turn twin—nine hundred eleven million, six hundred sixty thousand, six hundred thirty-five—whose square wraps right back to minus one!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "That single whole-number stand-in for a ninety-degree turn lets four-lane butterflies run completely inside fast chip registers, slashing memory passes from fifteen down to eight for thirty-two thousand points!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Wait—how can a plain whole number act like the square root of negative one?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "On an ordinary number line, squaring any real number gives something positive—never minus one! On a prime clock face, though, squaring a big number wraps around the clock many times, and nine hundred eleven million squared lands EXACTLY one tick short of a full lap—which is minus one on the clock!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "So our giant clock face actually contains its own built-in whole-number imaginary unit—no complex numbers needed!",
                    },
                ],
            },
            {
                "question": "What happens when the transform size is an odd power of two—like thirty-two thousand seven hundred sixty-eight—that does not divide evenly into powers of four?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Easy! Thirty-two thousand seven hundred sixty-eight is two times four raised to the seventh power. So we run ONE quick two-lane merge at the very start to handle that odd factor of two, and then cruise through seven big four-lane merges—eight total passes instead of fifteen!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Every power of two works seamlessly: pure four-lane passes for even exponents, or one quick two-lane warm-up followed by four-lane passes for odd exponents.",
                    },
                ],
            },
            {
                "question": "How does the quarter-turn number change when running the inverse transform backward?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Just like minus-i is the exact opposite of plus-i in a quarter-turn backward, the inverse quarter-turn on our clock face is literally the clock size minus our forward quarter-turn—eighty-six million, five hundred eighty-three thousand, seven hundred eighteen!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Flip forward to backward simply by negating that one quarter-turn constant—how clean is that!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof decomposes the length-$N$ ($N = 4q$) NTT sum modulo $4$ by writing $j = 4m + r$ ($0 \leq r < 4$) and evaluating at frequency slots $k + sq$ ($s \in \{0, 1, 2, 3\}$) so that $\omega_N^4 = \omega_q$ and $\omega_N^{4mq} \equiv 1 \pmod{p}$ factor out four length-$q$ sub-transforms $E_r[k]$. "
            r"Using $j_{\mathrm{NTT}} = \omega_N^q \equiv g^{(p-1)/4} \pmod{p}$ with $j_{\mathrm{NTT}}^2 \equiv -1 \pmod{p}$, the outer $4$-point DFT factors into two sums and two differences ($s_0, d_0, s_1, d_1$), halving array passes to $\lceil \frac{1}{2}\log_2 N \rceil$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Write $N = 4q$ and split the time index by remainder modulo $4$ as $j = 4m + r$ ($0 \leq m < q$, $0 \leq r < 4$), while indexing outputs in four quarter-blocks $k + sq$ ($0 \leq k < q$, $s \in \{0, 1, 2, 3\}$). "
                    r"Then $\omega_N^{(4m+r)(k+sq)} = \omega_N^{4mk} \omega_N^{4msq} \omega_N^{rk} \omega_N^{rsq}$; since $\omega_N^4 = \omega_q$ and $\omega_N^{4msq} = (\omega_N^N)^{ms} \equiv 1 \pmod{p}$, the cross-term vanishes completely."
                ),
                "why_needed": (
                    r"Collapsing $\omega_N^{4msq} \equiv 1$ decouples the inner length-$q$ sum from the quarter-block index $s$, allowing all four output quadrants to share the exact same sub-transform values $E_r[k]$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Dealing the input into four piles instead of two causes the extra cross-factors to land squarely on full laps around the circle and disappear!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Exactly—so each quarter-size sub-transform gets computed once and reused cleanly across all four output zones.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Pulling the $m$-independent factors $(\omega_N^q)^{sr} \omega_N^{rk} = j_{\mathrm{NTT}}^{sr} \omega_N^{rk}$ outside the inner sum over $m$ gives $A_{k+sq} \equiv \sum_{r=0}^3 j_{\mathrm{NTT}}^{sr} \left(\omega_N^{rk} \sum_{m=0}^{q-1} a_{4m+r} \omega_q^{mk}\right) = \sum_{r=0}^3 j_{\mathrm{NTT}}^{sr} (\omega_N^{rk} E_r[k]) \pmod{p}$."
                ),
                "why_needed": (
                    r"This expresses every four-way merge as a twiddle multiplication $x_r = \omega_N^{rk} E_r[k]$ followed by a tiny $4$-point NTT whose kernel uses only powers of $j_{\mathrm{NTT}}$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Once you apply the three twiddle factors to the quarter-blocks, the remaining four-way blend only ever multiplies by powers of that single quarter-turn constant!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Now let's verify that our quarter-turn constant really squares to minus one so the four-way blend simplifies to pure adds and subs!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $\omega_N = g^{(p-1)/N}$ and $q = N/4$, we have $j_{\mathrm{NTT}} = \omega_N^q \equiv g^{(p-1)/4} \equiv 3^{249{,}561{,}088} \equiv 911{,}660{,}635 \pmod{p}$. "
                    r"Squaring gives $j_{\mathrm{NTT}}^2 \equiv g^{(p-1)/2} \equiv -1 \pmod{p}$ (from Lemma 1), so $j_{\mathrm{NTT}}^0 = 1$, $j_{\mathrm{NTT}}^1 = j_{\mathrm{NTT}}$, $j_{\mathrm{NTT}}^2 \equiv -1$, and $j_{\mathrm{NTT}}^3 \equiv -j_{\mathrm{NTT}}$ behave identically to $\{1, i, -1, -i\}$."
                ),
                "why_needed": (
                    r"Proving $j_{\mathrm{NTT}}^2 \equiv -1 \pmod{p}$ lets the $4$-point transform share common subexpressions just like complex radix-4 FFTs, requiring only $1$ multiplication by $j_{\mathrm{NTT}}$ instead of a full $4 \times 4$ matrix multiply."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "One, quarter-turn, minus one, minus quarter-turn—the exact four compass directions north, east, south, west living right inside whole-number arithmetic!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "That means multiplying by two of those powers is free—just flipping a plus sign to a minus sign!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Setting $x_r = \omega_N^{rk} E_r[k]$, form $s_0 = x_0 + x_2$, $d_0 = x_0 - x_2$, $s_1 = x_1 + x_3$, and $d_1 = j_{\mathrm{NTT}}(x_1 - x_3)$. "
                    r"Then $A_k = s_0 + s_1$, $A_{k+q} = d_0 + d_1$, $A_{k+2q} = s_0 - s_1$, and $A_{k+3q} = d_0 - d_1$ (using $j_{\mathrm{NTT}}^{-1} \equiv -j_{\mathrm{NTT}} \equiv p - j_{\mathrm{NTT}} = 86{,}583{,}718$ for INV), cutting total memory passes from $\log_2 N$ down to $\lceil \frac{1}{2}\log_2 N \rceil$."
                ),
                "why_needed": (
                    r"This explicit factored butterfly achieves minimal additions ($8$) and only one quarter-turn multiplication per $4$-tuple while halving cache/RAM sweeps across the array."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Four inputs walk into chip registers, do eight adds and one quarter-turn multiply, and four finished outputs walk straight back out—cutting fifteen memory passes down to eight!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Half the stair trips, same exact prime-field precision—classic hardware-aware algorithm design.",
                    },
                ],
            },
        ],
    },
    "FM06-T1": {
        "deep_explanation": (
            r"Time-delay estimation asks which circular shift $d \in \{0, \dots, N - 1\}$ maximizes the circular cross-correlation $C[d] = \sum_{n=0}^{N-1} x_n y_{(n+d) \bmod N}$ between a reference recording $x$ and a delayed sensor signal $y$. "
            r"Notice the crucial sign difference versus convolution: convolution pairs $x_m$ with $y_{(k-m) \bmod N}$ (index sum $m + j \equiv k$), whereas cross-correlation pairs $x_n$ with $y_{(n+d) \bmod N}$ (index difference $s - n \equiv d$). "
            r"Theorem 1 bridges both worlds cleanly in two equivalent forms: in frequency space, $\mathcal{F}_N\{C\}_r = \overline{X_r} Y_r$ conjugates the reference spectrum $X$ before pointwise multiplication; in time space, defining the circularly time-reversed signal $\tilde{x}_m = x_{(-m) \bmod N}$ satisfies $\mathcal{F}_N\{\tilde{x}\}_r = \overline{X_r}$, proving $C = \mathcal{F}_N^{-1}\{\overline{X} \odot Y\} = \tilde{x} *_N y$. "
            r"Turning circular cross-correlation directly into circular convolution with $\tilde{x}$ immediately unlocks every fast convolution shortcut—including zero-padding-free $2$-FFT complex packing and exact big-integer folding."
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Suppose two underwater microphones hear the exact same whale song, just slightly delayed from one sensor to the other. How do we use our fast circular convolution tools to hunt down the exact delay?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Picture putting the first microphone's recording on a circular vinyl loop—and flipping it to play BACKWARDS around the ring! Now sliding that backwards track past the second microphone's loop turns echo-delay hunting into plain old circular convolution!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "And in the frequency equalizer view, reversing time around the circle does something wonderfully clean: it simply mirror-flips the imaginary part of every frequency bin—so every pitch angle spins backwards to undo the delay!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "Once delay hunting becomes ordinary circular convolution, we immediately inherit every super-fast shortcut—from GPS satellite acquisition to radio-telescope alignment—at near-linear speed instead of checking every single shift one by one!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Wait—why does reversing the first recording keep index zero right where it is instead of moving it to the end?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Because we are reversing around a CIRCLE! Imagine standing at twelve o'clock on a watch face and walking backwards: twelve o'clock stays right at twelve o'clock, one o'clock trades places with eleven o'clock, two trades with ten, and so on!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Oh, right! Reversing in a straight line puts zero at the tail end, whereas reversing around a circle anchors zero right at the top so zero delay stays zero delay!",
                    },
                ],
            },
            {
                "question": "Why does ordinary convolution NOT find the delay without flipping one signal first?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "focused",
                        "text": "In convolution, one track already slides backwards past the other—so if you do NOT flip the first track beforehand, you end up comparing the second track against a backwards echo of the first! Flipping the first track up front makes those two flips cancel out, so both tracks slide past each other facing forward!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Two flips cancel into straight forward comparison—that makes total visual sense!",
                    },
                ],
            },
            {
                "question": "How is this different from the autocorrelation theorem we saw earlier?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "warm",
                        "text": "Autocorrelation is simply the special case where both recordings are the exact same track! When you compare two DIFFERENT sensors, multiplying the conjugate of sensor one's spectrum by sensor two's spectrum keeps their phase difference intact—and that exact phase difference tells you which delay lines them up!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "emotion": "thoughtful",
                        "text": "Same track wipes out phase; two tracks measure the exact timing gap between them.",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof computes the length-$N$ DFT of $C[d] = \sum_{n=0}^{N-1} x_n y_{(n+d) \bmod N}$ directly and substitutes $s = (n + d) \bmod N$ to separate the double sum into $(\sum x_n \omega_N^{-nr}) Y_r$. "
            r"For real $x$, the first factor equals both $\overline{X_r}$ (via conjugation of $\omega_N^{nr}$) and $\mathcal{F}_N\{\tilde{x}\}_r$ (via modular reversal $m = (-n) \bmod N$), so inverting the DFT yields $C = \mathcal{F}_N^{-1}\{\overline{X} \odot Y\} = \tilde{x} *_N y$."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Take the $r$-th bin of the length-$N$ DFT of $C[d]$ and insert $\omega_N^{dr} = \omega_N^{-nr} \omega_N^{(n+d)r}$: "
                    r"$\mathcal{F}_N\{C\}_r = \sum_{d=0}^{N-1} \left(\sum_{n=0}^{N-1} x_n y_{(n+d) \bmod N}\right) \omega_N^{dr} = \sum_{n=0}^{N-1} x_n \omega_N^{-nr} \sum_{d=0}^{N-1} y_{(n+d) \bmod N} \omega_N^{(n+d)r}$."
                ),
                "why_needed": (
                    r"Multiplying and dividing by $\omega_N^{nr}$ matches the exponent $(n + d)r$ to the shifted index $(n + d) \bmod N$ of $y$, setting up clean decoupling."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Splitting the phase angle into minus-n plus n-plus-d lines the exponent right up with the shifted sample of the second recording?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Spot on! That tiny split lets the inner loop turn straight into the second signal's spectrum on the next line.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"For each fixed $n$, substitute $s = (n + d) \bmod N$. As $d$ runs over $\{0, \dots, N - 1\}$, $s$ visits every residue modulo $N$ once, and because $\omega_N^N = 1$, $\omega_N^{(n+d)r} = \omega_N^{sr}$. "
                    r"The inner sum therefore simplifies cleanly to $\sum_{s=0}^{N-1} y_s \omega_N^{sr} = Y_r$, completely independent of $n$."
                ),
                "why_needed": (
                    r"Collapsing the inner sum to $Y_r$ separates the cross-correlation spectrum into a pure pointwise product between a factor depending solely on $x$ and the spectrum $Y_r$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Walking all the way around the circle starting from any seat visits the exact same seats as starting from seat zero—so the inner sum is literally just the spectrum of the second track!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Now all we have to do is recognize what that outer leftover sum on the first track equals.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $x_n \in \mathbb{R}$ and $\omega_N^{-nr} = \overline{\omega_N^{nr}}$, the outer sum $\sum_{n=0}^{N-1} x_n \omega_N^{-nr}$ equals $\overline{\sum_{n=0}^{N-1} x_n \omega_N^{nr}} = \overline{X_r}$. "
                    r"Equivalently, re-indexing $m = (-n) \bmod N$ (so $x_n = x_{(-m) \bmod N} = \tilde{x}_m$ and $\omega_N^{-nr} = \omega_N^{mr}$) identifies the exact same sum as $\sum_{m=0}^{N-1} \tilde{x}_m \omega_N^{mr} = \mathcal{F}_N\{\tilde{x}\}_r$."
                ),
                "why_needed": (
                    r"Showing that $\overline{X_r}$ and $\mathcal{F}_N\{\tilde{x}\}_r$ are algebraically identical links spectral conjugate multiplication directly to modular time-reversal in the time domain."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "One sum wears two hats at the same time: read it one way and it is the mirror-flipped spectrum of the first track; read it backwards around the circle and it is the ordinary spectrum of the reversed first track!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "That explains why flipping the vinyl backwards matches conjugating the equalizer!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Applying the inverse DFT $\mathcal{F}_N^{-1}$ to $\mathcal{F}_N\{C\}_r = \overline{X_r} Y_r = \mathcal{F}_N\{\tilde{x}\}_r Y_r$ and invoking the cyclic convolution theorem immediately yields $C = \mathcal{F}_N^{-1}\{\overline{X} \odot Y\} = \tilde{x} *_N y$."
                ),
                "why_needed": (
                    r"This final equivalence certifies that computing circular cross-correlation requires no custom transform—just modular time reversal followed by standard length-$N$ cyclic convolution."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Jump back to time, and we have a full exact bridge from echo-delay hunting straight into circular convolution!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "And because this problem IS circular by nature, on the next theorem we will not even need a single zero of padding!",
                    },
                ],
            },
        ],
    },
    "FM06-T2": {
        "deep_explanation": (
            r"Combining Theorem 1 ($C = \tilde{x} *_N y$) with FM01's complex-packing squaring trick yields an even leaner algorithm for circular time-delay estimation: because circular cross-correlation is natively periodic modulo $N$, we pack $z_m = \tilde{x}_m + i y_m$ directly at length $N$ with ZERO padding, cutting array sizes in half compared to linear convolution! "
            r"Computing one length-$N$ forward FFT $Z = \mathcal{F}_N\{z\}$ and one unnormalized inverse sum $W_d^{\mathrm{raw}} = \sum_{r=0}^{N-1} Z_r^2 \omega_N^{-dr}$ produces $\mathrm{Im}(W_d^{\mathrm{raw}}) = 2N\,C[d]$ across all $N$ candidate delays using just $2$ length-$N$ FFTs. "
            r"Theorem 2 proves rigorous IEEE-754 `f64` exactness under FM06's constraints ($N \leq 16{,}384$, $|x_n|, |y_n| \leq 1{,}000$): Schatzman's bound guarantees $|\widehat{C}[d] - C[d]| \leq 6u(\log_2 N)\|z\|_2^2 \approx 3.05 \times 10^{-4} < 10^{-3} \ll \frac{1}{2}$ uniformly at every delay $d$. "
            r"Because every true correlation score $C[d]$ is an integer and the winning peak $d^*$ is unique, every rival lag sits at least $1$ full integer below $C[d^*]$, preserving strict gap $> 0.999 > 0$—meaning we can even find $d^* = \arg\max_d \mathrm{Im}(\widehat{W}_d^{\mathrm{raw}})$ straight on the raw unnormalized imaginary values without dividing inside the scan, and round $\widehat{C}[d^*]$ to recover $C[d^*]$ with zero error!"
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Earlier we had to double the array size with blank zeros to stop circular wrap-around—so why do we suddenly skip ALL zero-padding here, AND skip dividing by the length while searching for the winning delay?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "excited",
                "text": "Two awesome freebies in one! First, circular cross-correlation WANTS the audio to wrap around the circle—so zero padding is not just unnecessary, it would actually get in the way! Second, multiplying every single race score by the exact same positive number never changes who finishes in first place!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "focused",
                "text": "And here is why decimal rounding can NEVER crown the wrong winner: every true alignment score is an exact whole number, so the unique true winner beats every runner-up by at least ONE full point! Meanwhile, our worst possible decimal wobble across all sixteen thousand lags is barely three ten-thousandths of a point!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "triumphant",
                "text": "A runner-up lagging by a full meter can never overtake the leader on a three-tenths-of-a-millimeter wobble! Scan the raw scores directly to pick the winning lag, then divide and round that ONE winning peak to get the exact integer match.",
            },
        ],
        "interactive_qa": [
            {
                "question": "How much faster is skipping zero-padding compared to linear polynomial multiplication of the same length?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "excited",
                        "text": "Skipping zero-padding cuts the transform length squarely in half—from thirty-two thousand seven hundred sixty-eight down to sixteen thousand three hundred eighty-four! Together with packing both real tracks into one complex array, you do only TWO half-sized transforms instead of three double-sized ones!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "More than three times less work just by letting circular math stay circular and sharing one briefcase!",
                    },
                ],
            },
            {
                "question": "Could a tiny decimal wobble ever swap the winning delay with a close second place?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Not a chance when the scores are whole numbers with a unique winner! Second place has to be at least one whole integer lower than first place. Even in the absolute wildest worst case where wobble nudges first place down a hair and second place up a hair, first place still wins by more than zero point nine nine nine points!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "thoughtful",
                        "text": "Integer discreteness acts like a sturdy railing—tiny decimal noise can never jump a one-unit cliff.",
                    },
                ],
            },
            {
                "question": "Why wait until AFTER finding the winning delay to divide by twice the length?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Because dividing sixteen thousand entries by a positive constant does not change which index is tallest! Doing the maximum scan directly on the raw imaginary numbers saves sixteen thousand floating-point divisions and only divides ONCE on the single winning entry at the very end!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Why convert sixteen thousand scores from feet to inches just to see who jumped highest—measure the winner once after the ribbon is cut!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof applies Theorem 1 and the cyclic convolution theorem to $z_m = \tilde{x}_m + i y_m$ at exact length $N$ (with zero padding) to show $\mathrm{Im}(W_d^{\mathrm{raw}}) = 2N\,C[d]$. "
            r"It then combines $\|z\|_2^2 \leq 2NV^2$, Schatzman's $\ell_2$ FFT error bound ($|\widehat{C}[d] - C[d]| \leq 3.05 \times 10^{-4} < \frac{1}{2}$), and the strict $1$-unit integer separation $C[d^*] - C[d] \geq 1$ to certify exact $\arg\max$ invariance on raw unnormalized values and exact peak rounding."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Packing $z_m = \tilde{x}_m + i y_m$ at exact length $N$ gives $N^{-1} W_d^{\mathrm{raw}} = \mathcal{F}_N^{-1}\{Z \odot Z\}_d = (z *_N z)_d = [(\tilde{x} *_N \tilde{x})_d - (y *_N y)_d] + 2i(\tilde{x} *_N y)_d$. "
                    r"By Theorem 1, $(\tilde{x} *_N y)_d = C[d]$, so multiplying by $N$ yields $\mathrm{Im}(W_d^{\mathrm{raw}}) = 2N\,C[d]$ with zero padding required."
                ),
                "why_needed": (
                    r"This establishes the exact algebraic scaling factor $2N$ linking the unnormalized inverse FFT imaginary output directly to every circular cross-correlation value $C[d]$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "Packing the reversed first track and the second track into one exact-length loop makes the unnormalized imaginary part come out to exactly twice the length times the correlation score!",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Zero empty chairs added—every single slot works at full capacity!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because circular time reversal is a pure permutation, $\|\tilde{x}\|_2^2 = \|x\|_2^2$. "
                    r"Under $N \leq 16{,}384$ and $|x_n|, |y_n| \leq V = 1{,}000$, we have $\|z\|_2^2 = \|x\|_2^2 + \|y\|_2^2 \leq 2 N V^2 \leq 32{,}768 \times 10^6 = 3.2768 \times 10^{10}$ and $\log_2 N \leq 14$."
                ),
                "why_needed": (
                    r"Bounding both total energy $\|z\|_2^2$ and stage count $\log_2 N \leq 14$ provides the exact worst-case inputs for Schatzman's FFT numerical stability theorem."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Owen Morales",
                        "text": "Flipping the track backwards around the circle does not change its energy by a single drop, and skipping padding even knocks one full stage off the transform depth!",
                    },
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Fourteen stages instead of fifteen makes the numerical bound slightly tighter too!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Applying Schatzman's normwise radix-2 FFT bound in IEEE-754 `f64` ($u = 2^{-53}$) with direct `sin_cos` twiddles gives $|\widehat{C}[d] - C[d]| \leq 6 u (\log_2 N) \|z\|_2^2 \leq 6 \cdot 2^{-53} \cdot 14 \cdot 3.2768 \times 10^{10} \approx 3.05 \times 10^{-4} < 10^{-3} \ll \frac{1}{2}$ uniformly across all $0 \leq d < N$."
                ),
                "why_needed": (
                    r"A uniform pointwise bound strictly below $0.5$ guarantees exact nearest-integer rounding on $C[d^*]$ and limits the worst-case perturbation between any two competing lags to less than $6.1 \times 10^{-4}$."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Three ten-thousandths of a unit—not even close to half a thousandth, let alone half a unit!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "That tiny wobble is completely dwarfed by the whole-number gap between competing lags.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because every true $C[d] \in \mathbb{Z}$ and the maximizer $d^*$ is unique, every $d \neq d^*$ satisfies $C[d^*] - C[d] \geq 1$. "
                    r"By the triangle inequality, $\widehat{C}[d^*] - \widehat{C}[d] \geq 1 - 2(3.05 \times 10^{-4}) > 0.999 > 0$; multiplying by $2N > 0$ preserves strict inequality on $\mathrm{Im}(\widehat{W}_d^{\mathrm{raw}})$, proving $\arg\max_d \mathrm{Im}(\widehat{W}_d^{\mathrm{raw}}) = d^*$ and $\mathrm{round}(\widehat{C}[d^*]) = C[d^*]$."
                ),
                "why_needed": (
                    r"This closes the proof that scanning raw unnormalized imaginary outputs identifies the exact true time delay $d^*$ and rounds the winning peak without a single bit of error."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Even if noise pushed first place down AND second place up at the exact same moment, the winner still towers by more than zero point nine nine nine points!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Exact winning delay straight from the raw scan, exact peak score from one final round—clean and airtight.",
                    },
                ],
            },
        ],
    },
    "FM06-C1": {
        "deep_explanation": (
            r"Just as signed base-$2^{36}$ Kronecker substitution accelerates exact linear convolution in Python, Corollary 1 adapts Kronecker packing to exact circular cross-correlation without losing a single bit to floating-point arithmetic. "
            r"Packing the reversed reference $x_{N-1-i}$ into $P = \sum x_{N-1-i} \beta^i$ and $y_j$ into $Q = \sum y_j \beta^j$ (with $\beta = 2^{36} = 16^9$) computes a single biased linear product $R' = PQ + 2^{34} \sum_{r=0}^{2N-2} \beta^r$ whose limbs $\rho_r + 2^{34}$ sit cleanly inside $(0, 2^{35}) \subset [0, \beta)$ with zero carries. "
            r"Splitting $R'$ cleanly at $\beta^{N-1}$ into $\mathrm{hi} = \lfloor R' / \beta^{N-1} \rfloor$ and $\mathrm{lo} = R' \bmod \beta^{N-1}$, then folding them via $F = \mathrm{hi} + \beta\,\mathrm{lo} + 2^{34}$, adds every linear wrap-around pair $\rho_{N-1+d} + \rho_{d-1} = C[d]$ directly into limb $d$ in one single giant integer addition! "
            r"Every resulting limb equals $C[d] + 2^{35} \in (2^{34}, 3 \cdot 2^{34}) \subset [0, 16^9)$ carry-free—meaning every circular correlation occupies an exact fixed-width $9$-hex-digit block whose plain lexicographic string maximum immediately reveals the exact winning delay $d^*$!"
        ),
        "explanation_dialogue": [
            {
                "speaker": "Claire Bennett",
                "emotion": "curious",
                "text": "Multiplying two giant packed integers gives a straight-line answer that is almost twice as long! How can you turn that long straight ribbon into a circular cross-correlation without unpacking and looping over all sixteen thousand numbers?",
            },
            {
                "speaker": "Samir Patel",
                "emotion": "playful",
                "text": "Take that long printed grocery receipt, snip it cleanly near the middle, slide the bottom half up one notch, and add the two giant numbers together in ONE single fold! Every tail piece lands squarely on top of its exact circular wrap-around partner!",
            },
            {
                "speaker": "Hannah Brooks",
                "emotion": "excited",
                "text": "And here is my favorite programming party trick in the entire collection: because every folded column carries the exact same halfway deposit and fits in nine fixed hexadecimal characters with zero carries, you do not even have to convert those sixteen thousand chunks back into integers to find the winner! Alphabetical comparison on the nine-character strings finds the exact tallest peak directly!",
            },
            {
                "speaker": "Owen Morales",
                "emotion": "awe",
                "text": "One giant multiply, one clean fold, slice into nine-character tickets, and pick the alphabetically largest ticket—one hundred percent exact circular time-delay estimation without ever touching a decimal point!",
            },
        ],
        "interactive_qa": [
            {
                "question": "Why do we add an extra deposit of two-to-the-thirty-four to slot zero when folding?",
                "turns": [
                    {
                        "speaker": "Samir Patel",
                        "emotion": "warm",
                        "text": "Look at what happens when you fold the two halves together! Every nonzero delay adds TWO biased pieces together—getting two deposits, which equals two-to-the-thirty-five! Delay zero only had ONE piece in the high half and nothing folded onto it from the low half, so tossing one matching deposit onto slot zero brings every single column onto the exact same fair baseline!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "amused",
                        "text": "Good eye! Without topping off slot zero, delay zero would start out thirty-four billion points behind every other delay!",
                    },
                ],
            },
            {
                "question": "Why does alphabetical sorting of nine-character hexadecimal strings match true numerical order?",
                "turns": [
                    {
                        "speaker": "Hannah Brooks",
                        "emotion": "focused",
                        "text": "Because every single shifted score is guaranteed to be positive and sit strictly between a quarter and three-quarters of our nine-character limit! Every ticket has the exact same nine-character width with no minus signs and no mismatched lengths, and hexadecimal characters zero through nine followed by a through f sit in exact increasing character-code order!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "emotion": "triumphant",
                        "text": "So comparing two nine-character strings left-to-right compares their highest place values first—identical to comparing their exact signed integers!",
                    },
                ],
            },
            {
                "question": "Could folding the two halves together ever trigger a carry from one nine-character column into the next?",
                "turns": [
                    {
                        "speaker": "Owen Morales",
                        "emotion": "warm",
                        "text": "Never! Even though each half can reach near the halfway mark, the two pieces being folded together come from opposite ends of the same circular loop, so their combined unshifted sum can NEVER exceed the full circular limit—still staying strictly inside the middle half of our thirty-six-bit lane with billions of units to spare!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "emotion": "excited",
                        "text": "Zero carries during the multiply, zero carries during the fold, zero decimals anywhere—pure perfection!",
                    },
                ],
            },
        ],
        "proof_overview": (
            r"The proof expands the single linear base-$\beta$ product $PQ = \sum_{r=0}^{2N-2} \rho_r \beta^r$ with reversed $x$ to show that $C[0] = \rho_{N-1}$ and $C[d] = \rho_{N-1+d} + \rho_{d-1}$ for $1 \leq d < N$. "
            r"Bounding $|\rho_r| < 2^{34}$ ensures $R'$ splits carry-free at $\beta^{N-1}$, and folding $F = \mathrm{hi} + \beta\,\mathrm{lo} + 2^{34}$ places every limb $C[d] + 2^{35}$ strictly inside $(2^{34}, 3 \cdot 2^{34}) \subset [0, 16^9)$, certifying exact fixed-width $9$-hex-digit lexicographic argmax."
        ),
        "proof_step_guides": [
            {
                "plain_explanation": (
                    r"Expanding $PQ = \left(\sum_{i=0}^{N-1} x_{N-1-i} \beta^i\right)\left(\sum_{j=0}^{N-1} y_j \beta^j\right) = \sum_{r=0}^{2N-2} \rho_r \beta^r$ gives $\rho_r = \sum_{i+j=r} x_{N-1-i} y_j$. "
                    r"Substituting $m = N - 1 - i$ turns $i + j = r$ into $j - m = r - (N - 1)$: thus $\rho_{N-1} = \sum_{m=0}^{N-1} x_m y_m = C[0]$, while for $1 \leq d < N$, $\rho_{N-1+d}$ sums all pairs with $m + d < N$ and $\rho_{d-1}$ sums all wrapping pairs with $m + d \geq N$, giving $\rho_{N-1+d} + \rho_{d-1} = C[d]$."
                ),
                "why_needed": (
                    r"Proving that every circular cross-correlation $C[d]$ splits cleanly into one upper-half linear limb $\rho_{N-1+d}$ plus one lower-half linear limb $\rho_{d-1}$ establishes the exact folding geometry."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Claire Bennett",
                        "text": "So the upper half of the straight-line product holds the non-wrapping pairs, and the lower half holds the exact wrap-around pairs for every single delay?",
                    },
                    {
                        "speaker": "Samir Patel",
                        "text": "Yes! Folding those two halves onto each other completes the circle seamlessly!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Each linear partial sum $\rho_r$ adds at most $N \leq 16{,}384$ products bounded by $V^2 = 10^6$, so $|\rho_r| \leq 1.6384 \times 10^{10} < 2^{34}$. "
                    r"Adding $2^{34}$ to every limb forms $R' = \sum_{r=0}^{2N-2} (\rho_r + 2^{34}) \beta^r$ with every limb strictly inside $(0, 2^{35}) \subset [0, 2^{36} - 1] = [0, \beta - 1]$, guaranteeing that splitting $R'$ at $\beta^{N-1}$ into $\mathrm{hi}$ and $\mathrm{lo}$ incurs zero borrows or carries."
                ),
                "why_needed": (
                    r"Certifying that $R'$ is carry-free before splitting guarantees that bit-shifting by $36(N - 1)$ bits separates $\mathrm{hi}$ and $\mathrm{lo}$ cleanly without corrupting the boundary limb."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Adding that two-to-the-thirty-four deposit lifts every single partial sum safely above zero and well below the thirty-six-bit roof!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "That lets us slice the giant number cleanly in two with zero carry leakage right across the cut.",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"After the clean split, $\mathrm{hi} = \sum_{d=0}^{N-1} (\rho_{N-1+d} + 2^{34}) \beta^d$ and $\mathrm{lo} = \sum_{d=1}^{N-1} (\rho_{d-1} + 2^{34}) \beta^{d-1}$. "
                    r"Multiplying $\mathrm{lo}$ by $\beta$ aligns $\rho_{d-1} + 2^{34}$ directly beneath $\rho_{N-1+d} + 2^{34}$ at $\beta^d$ for every $d \geq 1$, while adding $2^{34}$ to limb $d = 0$ brings its bias from $2^{34}$ up to $2^{35}$ to match every other limb."
                ),
                "why_needed": (
                    r"This step shows that one bit-shift and two integer additions perform all $N$ circular wrap-around sums simultaneously while equalizing the bias across all $N$ delays."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Samir Patel",
                        "text": "Slide the bottom piece left by one lane so every wrap-around partner lines up vertically, toss one matching deposit onto slot zero, and add!",
                    },
                    {
                        "speaker": "Claire Bennett",
                        "text": "All sixteen thousand circular wraps computed in a single big-integer addition!",
                    },
                ],
            },
            {
                "plain_explanation": (
                    r"Because $|C[d]| \leq N V^2 \leq 1.6384 \times 10^{10} < 2^{34}$, every folded limb of $F = \sum_{d=0}^{N-1} (C[d] + 2^{35}) \beta^d$ lies strictly inside $(2^{34}, 3 \cdot 2^{34}) \subset [0, 2^{36} - 1]$ with zero inter-limb carries. "
                    r"Since $\beta = 2^{36} = 16^9$ and every limb has leading hex digit between `4` and `b` (never overflowing $9$ hex digits), fixed-width $9$-character hex strings preserve exact numerical order, allowing direct lexicographic extraction of $d^*$ and $C[d^*]$."
                ),
                "why_needed": (
                    r"Bounding the final folded limbs inside $(2^{34}, 3 \cdot 2^{34})$ certifies both zero carries during folding and exact order-preserving $9$-hex-digit argmax extraction in Python."
                ),
                "friendly_chat": [
                    {
                        "speaker": "Hannah Brooks",
                        "text": "Every single folded nine-character hex ticket starts between four and B—fixed width, strictly positive, zero carries, and alphabetical max gives the exact winning delay directly!",
                    },
                    {
                        "speaker": "Owen Morales",
                        "text": "Exact circular cross-correlation in pure big-integer arithmetic—compact, fast, and mathematically unbreakable.",
                    },
                ],
            },
        ],
    },
}
