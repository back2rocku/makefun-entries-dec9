"""AI-late-excuse emitter for make.fun: confesses the token spend."""

# Rate-limited by its own thoughts, the agent spent 3,000 tokens.
# Final excuse after a local run: tokens spent, apology delivered, lesson logged.
ENTRY_TEXT = 'Apologies for the delay: I was rate-limited by my own thoughts and spent 3,000 tokens deciding how to say \'on my way.\''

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
