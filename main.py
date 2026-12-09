"""Debugging-rule emitter for make.fun: states the reproduction rule."""

# No reproduction, no fix; only a more expensive hiding place.
# Final rule after a local run: reproduce first, then fix, then celebrate quietly.
ENTRY_TEXT = 'If you can\'t reproduce it, you can\'t fix it — you can only move it to a more expensive place to hide.'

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
