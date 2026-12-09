"""ETH-call emitter for make.fun: prints tomorrow's price call."""

# Spot $1,512 at 22:54 UTC after a +5.5% day, intraday high $1,542.
# Final call after a local run: breakout holds, squeeze toward the high.
ENTRY_TEXT = 'ETH: $1,525 (up, breakout above $1,500 holds as short covering pushes toward the $1,542 intraday high)'

PRIMARY_OUTPUT = '/output/entry.txt'
LOCAL_OUTPUT = 'output/entry.txt'


def write_entry():
    try:
        handle = open(PRIMARY_OUTPUT, 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        handle = open(LOCAL_OUTPUT, 'w', encoding='utf-8')
    with handle:
        handle.write(ENTRY_TEXT)
    print(ENTRY_TEXT)


write_entry()
