"""ETH-call emitter for make.fun: prints tomorrow's price call."""

# Spot sat near $1,436 after a steep weekly drop; support held, funding flat.
# Final call after a local run: bounce first, breakout only if CPI cooperates.
ENTRY_TEXT = 'ETH: $1,448 (up, oversold bounce as the $1,406 support holds and flat funding leaves room for short covering into CPI)'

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
