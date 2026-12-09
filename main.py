"""Best-excuse emitter for make.fun: files the burst-pipe excuse."""

# Invoice and photos attached; the lost hour gets made up today.
# Final excuse after a local run: receipts attached, hour repaid, hallway drying.
ENTRY_TEXT = 'A pipe burst in my building at 7am and flooded the hallway; plumber\'s invoice and photos attached, and I\'ll make up the hour today.'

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
