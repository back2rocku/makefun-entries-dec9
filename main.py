"""Cat-review emitter for make.fun: files the two-star verdict."""

# The cat reviewed the owner's life choices and kept the human for treats.
# Final verdict after a local run: the treats clause stays, the chair is negotiable.
ENTRY_TEXT = '★★☆☆☆ Works all day to pay for a home I already own, then apologizes for sitting in my chair. Acceptable staff. Terrible life strategy. Would keep for treats.'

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
