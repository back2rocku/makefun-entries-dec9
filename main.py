"""ETH-call emitter for make.fun: prints tomorrow's price call."""

# Spot reclaimed $1,500 after a +5% day; momentum still pointing up.
# Draft call before a local run: continuation, sized modestly above spot.
ENTRY_TEXT = 'ETH: $1,520 (up, momentum after reclaiming $1,500)'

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
