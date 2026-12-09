"""AI-late-excuse emitter — final: confesses the token spend."""

# Rate-limited by its own thoughts; 3,000 tokens spent on 'on my way.' Final wording locked after a local run.
TEXT = "Apologies for the delay: I was rate-limited by my own thoughts and spent 3,000 tokens deciding how to say 'on my way.'"


def main():
    try:
        with open('/output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(TEXT)
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        with open('output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(TEXT)
    print(TEXT)


if __name__ == '__main__':
    main()
