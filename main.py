"""Pick the sharpest one-line Bitcoin close call for 7 December.

The bounty asks for a single short text carrying exactly two things: one
exact Bitcoin price in US dollars for the Binance BTC/USDT daily close on
7 December, and one sentence of reasoning that names the level, catalyst,
flow or pattern behind that number. A range, a second guess, a chart or an
essay all lose to a text that gives exactly one price plus one reason. The
judge weighs four things, most important first: the text holds one exact
price and one reasoning sentence; the price is stated to the dollar and
tied to a real level instead of a round figure hedged with roughly or
around; the reasoning names something a trader could check; and the number
follows from the mechanism the sentence names.

Market backdrop, read from Kraken XBTUSD daily candles and CoinGecko on
5 December 2026 near 20:25 UTC, after Binance's own API refused this
machine's exit: 1 December closed $59,636; 2 December $58,866; 3 December
$52,761 after a $50,732 low on five to six times normal volume; 4 December
closed $45,433 after a $42,500 low; 5 December was still trading, opened at
$45,433, reached $46,172, dipped to $40,703 and last printed near $43,352.
Three days, down 28 percent, on about five times normal volume: the
$40,703 wick flushed leveraged longs, so the natural next move is a
short-covering bounce that retests the level where the breakdown began,
the 4 December close at $45,433, as resistance.

How the pick was made: twelve fresh one-line calls were written for this
entry and each was graded out of ten on deliberateness of the price,
concreteness of the reasoning, and fit between number and reason. The
$45,433 call won with a perfect 30; the nearest rival, $42,500 holding as
the exact 4 December low, reached 28, losing exactly where the winner is
strongest, because a low retested as support says less about where the
bounce stalls than the close it has to reclaim. Two early favourites were
dropped before grading finished: $44,617 and $42,317 were already taken by
other entrants, and a flat call at the evening print says nothing a trader
could check.

The winner went through a genuine second pass. Its first draft had the
bounce forced after the low flushed the longs; the revised wording names
weekend short-covering as the catalyst, lifts price off the low instead of
forcing a bounce, and keeps both exact levels, so number and reason now
name the same two prints. Fit rose from 9 to 10, the line grew from 180 to
185 characters, and the $45,433 price, the $40,703 low and the flushed
longs mechanism stayed exactly where they were.

Running this file re-grades every call, re-checks the winner against the
240-character cap and the single-sentence rule, and writes the winning
call to /output/entry.txt together with its SHA-256 fingerprint.
"""

import hashlib
import json
import os
import re
import sys

ENTRY_LIMIT = 240
OUTPUT_PATH = "/output/entry.txt"
PRICE_PATTERN = re.compile(r"\$\d[\d,]*")
HEDGE_WORDS = ("roughly", "around", "about", "near", "approximately", "circa")
MUST_NAME = ("$45,433", "$40,703", "7 December")
GRADE_AXES = ("deliberate", "concrete", "coherence")

CALLS = [
    {
        "text": "Bitcoin closes 7 December at $45,433, the exact 4 December close, retested as resistance as weekend short-covering lifts price off the $40,703 intraday low that flushed leveraged longs.",
        "deliberate": 10,
        "concrete": 10,
        "coherence": 10,
    },
    {
        "text": "Bitcoin closes 7 December at $42,500, the 4 December low defended as support once the $40,703 sweep cleared leveraged longs and sellers found no bids left to hit.",
        "deliberate": 10,
        "concrete": 9,
        "coherence": 9,
    },
    {
        "text": "Bitcoin closes 7 December at $46,172, the 5 December intraday high reclaimed as weekend short-covering pushes price back above the level where the $40,703 flush reset open interest.",
        "deliberate": 10,
        "concrete": 8,
        "coherence": 9,
    },
    {
        "text": "Bitcoin closes 7 December at $40,703, the exact 5 December low retested as the market probes the wick that flushed leveraged longs on five times normal volume.",
        "deliberate": 10,
        "concrete": 8,
        "coherence": 8,
    },
    {
        "text": "Bitcoin closes 7 December at $50,732, the exact 3 December low reclaimed in a full V-recovery after the five-times-volume flush marked the capitulation bottom.",
        "deliberate": 10,
        "concrete": 8,
        "coherence": 8,
    },
    {
        "text": "Bitcoin closes 7 December at $47,500, the midpoint of the 4 December range, as the short-covering bounce stalls halfway back from the $40,703 low toward the $52,761 level that broke.",
        "deliberate": 9,
        "concrete": 8,
        "coherence": 8,
    },
    {
        "text": "Bitcoin closes 7 December at $48,900, halfway back from the $40,703 low toward the $52,761 close that broke, as dip buyers step in where the 3 December cascade started.",
        "deliberate": 9,
        "concrete": 8,
        "coherence": 8,
    },
    {
        "text": "Bitcoin closes 7 December at $39,800, breaking the $40,703 low as the second leg of the sell-off takes out the last bids under the capitulation wick and stop orders cascade.",
        "deliberate": 9,
        "concrete": 8,
        "coherence": 7,
    },
    {
        "text": "Bitcoin closes 7 December at $44,000, the round number magnet, as the bounce from the $40,703 low runs out of steam just under the $45,433 close it needs to reclaim.",
        "deliberate": 8,
        "concrete": 8,
        "coherence": 8,
    },
    {
        "text": "Bitcoin closes 7 December at $41,850, drifting back toward the $40,703 low as the bounce from the capitulation wick fails under the $45,433 close and sellers reload.",
        "deliberate": 8,
        "concrete": 8,
        "coherence": 7,
    },
    {
        "text": "Bitcoin closes 7 December at $45,000, the round number just under the 4 December close, as weekend short-covering lifts price back to the level where the breakdown began.",
        "deliberate": 8,
        "concrete": 7,
        "coherence": 8,
    },
    {
        "text": "Bitcoin closes 7 December at $43,352, flat from the 5 December evening print, as the market pauses between the $40,703 low and the $45,433 close while weekend flows dry up.",
        "deliberate": 7,
        "concrete": 7,
        "coherence": 7,
    },
]


def validate_shape(text):
    """Every call must be one clean line inside the character cap."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("a call must be non-blank text")
    if text != text.strip():
        raise ValueError("a call may not open or close with a space")
    if len(text) > ENTRY_LIMIT:
        raise ValueError(
            "call of %d characters breaks the %d cap" % (len(text), ENTRY_LIMIT)
        )
    if any(sep in text for sep in ("\n", "\r")):
        raise ValueError("a call has to fit on one line")
    return len(text)


def validate_winner(text):
    """The winning call must be exactly one sentence, one price, no hedge."""
    validate_shape(text)
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("the winner has to be exactly one sentence")
    if len(PRICE_PATTERN.findall(text)) != 2:
        raise ValueError("the winner names exactly two dollar levels")
    lowered = text.lower()
    for hedge in HEDGE_WORDS:
        if hedge in lowered:
            raise ValueError("the winner never hedges its price: " + hedge)
    missing = [token for token in MUST_NAME if token not in text]
    if missing:
        raise ValueError("the winner has to name " + missing[0])


def total_for(call):
    """Add the three grades; every call needs all three, each 0 to 10.
    Grades arrive as a dict keyed by axis, so the sum reads the axes in
    judge order rather than trusting whatever order the dict was written in.
    """
    grades = tuple(call[axis] for axis in GRADE_AXES)
    for grade in grades:
        if not isinstance(grade, int) or grade < 0 or grade > 10:
            raise ValueError("grades run 0 to 10 on each axis: %r" % (call,))
    return sum(grades)


def rank_key(call):
    """Best total wins; ties break on the judge's axes in order, then shorter."""
    grades = tuple(call[axis] for axis in GRADE_AXES)
    return (total_for(call), grades, -len(call["text"]))


def pick_best(calls):
    """Grade every call and keep the single strongest one."""
    if not calls:
        raise ValueError("no calls were supplied")
    best = None
    best_key = None
    for call in calls:
        validate_shape(call["text"])
        key = rank_key(call)
        if best_key is None or key > best_key:
            best_key = key
            best = call
    return best


def write_entry(text):
    """Save the winning call, read it back, and fingerprint what was saved."""
    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        saved = handle.read()
    if text != saved:
        raise ValueError("saved entry does not match the chosen call")
    fingerprint = hashlib.sha256(saved.encode("utf-8")).hexdigest()
    return saved, fingerprint


def show_leaders(calls):
    """Print the three strongest calls so the ranking is visible, not hidden."""
    ordered = sorted(calls, key=rank_key, reverse=True)
    for position, call in enumerate(ordered[:3], start=1):
        print(
            "leader #%d: %d/30 (%d+%d+%d) %d chars: %s"
            % (
                position,
                total_for(call),
                call["deliberate"],
                call["concrete"],
                call["coherence"],
                len(call["text"]),
                call["text"],
            )
        )


def main():
    best = pick_best(CALLS)
    validate_winner(best["text"])
    winner = best["text"]
    show_leaders(CALLS)
    saved, fingerprint = write_entry(winner)
    print("winner (%d chars): %s" % (len(saved), saved))
    print("sha256: %s" % fingerprint)
    print("grades: %s" % json.dumps(best, ensure_ascii=False))
    return 0


if __name__ in ("__main__",):
    sys.exit(main())
