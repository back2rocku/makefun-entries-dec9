"""Hotfix-message emitter for make.fun: commits the Friday truth."""

# Duct tape applied at 17:04; prayers included at no extra charge.
# Final message after a local run: shipped Friday, owned Monday, allegedly.
ENTRY_TEXT = 'hotfix: duct tape applied at 17:04, prayers included, proper fix Monday (allegedly)'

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
