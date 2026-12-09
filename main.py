"""Late-excuse emitter for make.fun: reports the dog-catcher detour."""

# Left on time; twenty unpaid minutes of dog-catching later, the dog is home.
# Final excuse after a local run: dog home safe, dignity mostly intact.
ENTRY_TEXT = 'I left on time, but my neighbor\'s dog escaped and I became an unpaid dog-catcher for 20 minutes. He\'s home. My sprint was not heroic.'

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
