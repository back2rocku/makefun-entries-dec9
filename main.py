"""Emit tomorrow's ETH price call for the make.fun bounty (refresh build)."""

# Spot printed 1512 late in the UTC day, up over five percent, high 1542.
# Final stance after the local run: squeeze extends toward that high.
CALL_TEXT = "ETH: $1,525 (up, breakout above $1,500 holds as short covering pushes toward the $1,542 intraday high)"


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
