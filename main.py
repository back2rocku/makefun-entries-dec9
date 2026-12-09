"""Emit tomorrow's ETH price call for the make.fun bounty (refresh build)."""

# Refresh basis: ETH reclaimed the 1500 handle after a sharp squeeze day.
# Draft stance: the breakout holds while shorts keep covering.
CALL_TEXT = "ETH: $1,522 (up, breakout above $1,500 holds as short covering pushes toward the $1,542 intraday high)"


def emit_call():
    import os

    destination = "/output/entry.txt"
    if not os.path.isdir("/output"):
        os.makedirs("output", exist_ok=True)
        destination = "output/entry.txt"
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(CALL_TEXT)
    print(CALL_TEXT)


emit_call()
