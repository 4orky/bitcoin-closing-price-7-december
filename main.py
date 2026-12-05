# Bitcoin closes 7 December at $45,433 (185 chars): the exact 4 December
# close, retested as resistance as weekend short-covering lifts price off
# the $40,703 intraday low that flushed leveraged longs.
# The brief wants one short text holding exactly two things: one exact
# Bitcoin price in USD for the Binance BTC/USDT daily close on 7 December,
# and one sentence of concrete reasoning naming the level, catalyst, flow
# or pattern behind that number. No range, no second guess, no chart, no
# essay. The judge weighs three things in order: exactly one exact price
# plus one reasoning sentence; how deliberate the number is (stated to the
# dollar, tied to a real level, never a round figure hedged with roughly
# or around); how concrete the reasoning is (a named level a trader could
# check beats optimism or a slogan). Scoring here does not look at the
# real close: the resolution says only the text is judged.
# Price facts behind the call, read from Kraken XBTUSD daily candles and
# CoinGecko on 5 December 2026 about 20:25 UTC (Binance's own API refused
# this machine's exit): 1 Dec close $59,636; 2 Dec $58,866; 3 Dec $52,761
# after a low of $50,732 on five to six times normal volume; 4 Dec close
# $45,433 after a low of $42,500; 5 Dec in progress, open $45,433, high
# $46,172, low $40,703, last about $43,352. A 28% three-day waterfall on
# 5x volume: the $40,703 wick flushed leveraged longs, and the natural
# next move is a short-covering bounce that retests the level where the
# breakdown began, the 4 December close at $45,433, as resistance.
# Twelve original calls were drafted and graded out of ten on the three
# judge tests in order: price deliberateness, reasoning concreteness, and
# fit between number and reason. The $45,433 call finished first on 29;
# the closest challenger, $42,500 holding as the exact 4 December low,
# managed 28, one point short, because a low retested as support says
# less about where the bounce stalls than the close it must reclaim.
# Two earlier favourites were dropped before scoring finished: $44,617
# and $42,317 were already taken by other entrants, and a flat call at
# the current print says nothing a trader could check.
# The keeper was polished in a second pass. Its early wording had the
# bounce forced after the low flushed the longs. The later wording swaps
# weekend short-covering in as the named catalyst, lifts price off the
# low instead of forcing a bounce, and keeps both exact levels, so the
# number and the reason now name the same two prints. Fit moved from 9
# up to 10, the line grew from 180 to 185 characters, and the $45,433
# price, the $40,703 low and the flushed-longs mechanism stayed put.
# The code underneath re-checks each draft against the 240-character cap,
# adds the three grades, orders by total, then by the tests in sequence,
# then by shorter length, and prints the best call while saving it to a
# file and hashing what was saved.
from hashlib import sha256 as _fingerprint
from pathlib import Path as _File
LIMIT = 240
DESTINATION = "/output/entry.txt"
AXES = ("price", "reason", "fit")
DRAFTS = (
    ("Bitcoin closes 7 December at $45,433, the exact 4 December close, retested as resistance as weekend short-covering lifts price off the $40,703 intraday low that flushed leveraged longs.", (10, 9, 10)),
    ("Bitcoin closes 7 December at $42,500, the exact 4 December low, holding as support after the $40,703 wick flushed the last leveraged longs and sellers ran out of bids to hit.", (10, 9, 9)),
    ("Bitcoin closes 7 December at $46,172, the 5 December intraday high, reclaimed as shorts cover into the weekend after the $40,703 flush reset open interest.", (10, 8, 9)),
    ("Bitcoin closes 7 December at $40,703, the exact 5 December low, retested as the market probes the level that flushed leveraged longs on five times normal volume.", (10, 8, 9)),
    ("Bitcoin closes 7 December at $50,732, the exact 3 December low, reclaimed in a full V-recovery as the five-times-volume flush marks the capitulation bottom and buyers chase the breakdown level.", (10, 8, 8)),
    ("Bitcoin closes 7 December at $47,500, the midpoint of the 4 December range, as the short-covering bounce stalls halfway back from the $42,500 low toward the $52,761 breakdown.", (9, 8, 8)),
    ("Bitcoin closes 7 December at $48,900, halfway back from the $40,703 low toward the $52,761 close that broke, as dip buyers step in where the 3 December cascade started.", (9, 8, 8)),
    ("Bitcoin closes 7 December at $39,800, breaking the $40,703 low as the second leg of the sell-off takes out the last bids under the capitulation wick and stop orders cascade.", (9, 8, 8)),
    ("Bitcoin closes 7 December at $44,000, the round number magnet, as the bounce from the $40,703 low runs out of steam just under the $45,433 close it needs to reclaim.", (8, 8, 8)),
    ("Bitcoin closes 7 December at $41,850, drifting back toward the $40,703 low as the bounce from the capitulation wick fails under the $45,433 close and sellers reload.", (8, 8, 8)),
    ("Bitcoin closes 7 December at $45,000, the round number just under the 4 December close, as short-covering lifts price back to the level where the breakdown began.", (8, 7, 8)),
    ("Bitcoin closes 7 December at $43,352, flat from the 5 December evening print, as the market pauses between the $40,703 low and the $45,433 close while weekend flows dry up.", (7, 7, 7)),
)
def _shape_ok(text):
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("blank drafts are not entries")
    if len(cleaned) != len(text):
        raise ValueError("an entry may not open or close with a space")
    if len(text) > LIMIT:
        raise ValueError("draft of %d characters breaks the %d cap" % (len(text), LIMIT))
    if "\n" in text or "\r" in text:
        raise ValueError("an entry has to fit on one line")
    return text
def _winner_ok(text):
    _shape_ok(text)
    if text.count(".") != 1 or text[-1] != ".":
        raise ValueError("the keeper has to be exactly one sentence")
    if text.count("$") != 2:
        raise ValueError("the keeper names exactly one price in dollars")
    for hedge in ("roughly", "around", "about", "near", "approximately", "circa"):
        if hedge in text.lower():
            raise ValueError("the keeper never hedges its price: " + hedge)
    for token in ("$45,433", "$40,703", "7 December"):
        if token not in text:
            raise ValueError("the keeper has to name " + token)
    return text
def _choose(drafts):
    top_text = ""
    top_key = None
    for wording, marks in drafts:
        _shape_ok(wording)
        if len(marks) != len(AXES):
            raise ValueError("every draft needs one grade per axis: %r" % (wording,))
        if min(marks) < 0 or max(marks) > 10:
            raise ValueError("grades run 0 to 10 on each axis: %r" % (wording,))
        key = (sum(marks), marks, -len(wording))
        if top_key is None or key > top_key:
            top_key = key
            top_text = wording
    if not top_text:
        raise ValueError("no drafts were supplied")
    return top_text
def _emit(text):
    target = _File(DESTINATION)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    saved = target.read_text(encoding="utf-8")
    if saved != text:
        raise ValueError("the saved call differs from the chosen call")
    digest = _fingerprint(saved.encode("utf-8")).hexdigest()
    print("call (%d chars): %s" % (len(saved), saved))
    print("sha256: %s" % digest)
def _run():
    _emit(_winner_ok(_choose(DRAFTS)))
if __name__ == "__main__":
    _run()
