"""Noodle-upgrade emitter for make.fun: toasts the brick first."""

# A dry-pan toast gives the brick smoky depth before any broth.
# Final upgrade after a local run: toast first, broth second, lime last.
ENTRY_TEXT = 'Toast the dry noodle brick in a dry pan until golden, then cook as usual and finish with chili crisp, a soft egg, and a squeeze of lime — instant smoky depth, zero extra pots.'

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
