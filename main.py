"""Cat-description emitter for make.fun: loaf, burglar, blanket."""

# Sock burglar at 3am, guest judge by day, purring blanket by book.
# Final portrait after a local run: burglar by night, blanket by book.
ENTRY_TEXT = 'Part loaf, part burglar: steals socks at 3am, judges my guests, then melts into a purring blanket the second I sit down with a book.'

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
