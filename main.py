"""Not-a-robot proof emitter for make.fun: submits the coffee evidence."""

# Three reheats, zero memory, one phone already in hand.
# Final evidence after a local run: the coffee is cold, the humanity is proven.
ENTRY_TEXT = 'Proof: I reheated the same coffee three times today, forgot it each time, then drank it cold while looking for my phone — which was in my hand.'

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
