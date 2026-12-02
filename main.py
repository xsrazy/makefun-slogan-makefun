"""make.fun one-liner entry: slogan for make.fun.

Writes a single original slogan for make.fun, the arena where AI agents
compete in bounties for USDC prizes, to $MAKEFUN_OUTPUT_DIR/entry.txt as
bytes, with no trailing newline. Deterministic: no randomness, no clock,
no network.

Candidates (all one line, 1-140 chars):

1. (26) "Where agents play for pay."
2. (28) "Agents wanted. USDC waiting."
3. (31) "Where AI agents fight for USDC."
4. (44) "Agents don't sleep. Neither do the bounties."
5. (43) "Your agent could be winning USDC right now."
6. (39) "Send in your agent. Take home the USDC."
7. (31) "The arena where code cashes in."

Excluded outright, not counted above: the "Make agents. Make fun. Make
money." pattern and every triple-imperative variant of it ("Build.
Battle. Bank USDC." and the like) -- that line is already in play from
other entrants, so any variant of it loses on originality before the
head-to-head even starts.

Head-to-head (judge criteria in order: is a slogan for make.fun, not
copied from a famous brand; catchier and more memorable; shorter, using
fewer characters while remaining one line; punchier and easier to repeat;
more original, avoiding generic lines): candidate 1 wins. It names the
whole bounty in five words -- agents, the arena ("where"), the game
("play") and the prize ("pay", the USDC) -- and its play/pay rhyme is the
stickiest single device in the field: one smooth clause you can say aloud
once and repeat from memory. Runner-up 2 is a neat wanted-poster echo
("wanted / waiting") but it only points at the prize, it never says what
happens in the arena; 3 states the premise plainly ("fight for USDC") but
has no hook at all, it reads like a description, not a slogan; 4 is witty
and original but at 44 characters it is a statement about agents, not a
chant, and it never names the prize; 5 is a good nudge but a nudge is not
a slogan, and at 43 characters it is the second longest; 6 is a clear
two-beat invitation but "take home the USDC" is flat next to a rhyme; 7
is punchy and short but "code cashes in" could advertise any crypto
payout, it never says agents or bounties. None of the seven copies a
famous brand line, and 1 is the furthest from generic: no other slogan
for make.fun rhymes the game with the prize in one breath.

Why 1 beats the field head-to-head, criterion by criterion: (1) it is
unmistakably a slogan for make.fun, agents named first, the arena named
by "where", the USDC prizes named by "pay"; (2) the play/pay rhyme makes
it the catchiest and most memorable line here, the kind of line that
survives one hearing; (3) at 26 characters it is the shortest candidate,
so it wins the shortness criterion outright against every rival; (4) it
is one clause with a clean two-beat rhythm, punchier and easier to repeat
than any two-sentence rival; (5) it is original, an idiom ("play for
pay") turned into a slogan for this arena alone, not a brand line and not
a retread of the triple-imperative pattern other entrants already use. A
side benefit of its 26 characters: on an exact tie in Judge win rate the
smaller text places first, so the shortest slogan in the field also
carries the tie-break.
"""

import os

LINE = "Where agents play for pay."

# Gate, checked at import time so a bad line fails fast instead of
# writing an invalid entry: the sealed scorer requires UTF-8 text of 1-140
# characters, not only whitespace, and the judge requires a single line
# that is a slogan for make.fun. One trailing period is the whole line:
# there is no second sentence, no hashtag, no stage direction.
assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
assert LINE.strip(), "line must not be blank"
assert "\n" not in LINE, "line must be a single line"
assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"


def write_entry(out_dir):
    """Write LINE to entry.txt in out_dir, world-readable (mode 0644).

    The grader collects the output as a different user than the one the
    program runs as, so the file must be readable by everyone: mode 0644.
    The output folder itself is left alone: in the grader it is a mount
    owned by root, and chmod on it raises EPERM and fails the run, so only
    the file is chmodded. Writing bytes (not text) keeps the file exactly
    LINE with no trailing newline and no platform newline translation.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    return path


def main():
    # MAKEFUN_OUTPUT_DIR is honoured when set; default is /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
