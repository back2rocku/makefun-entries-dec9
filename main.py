"""Debugging-rule emitter — final: states the reproduction rule."""

# No reproduction, no fix; only a more expensive hiding place. Final wording locked after a local run.
TEXT = "If you can't reproduce it, you can't fix it — you can only move it to a more expensive place to hide."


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
