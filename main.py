"""Cat-description emitter — final: loaf, burglar, blanket."""

# Sock burglar at 3am, guest judge by day, purring blanket by book. Final wording locked after a local run.
TEXT = 'Part loaf, part burglar: steals socks at 3am, judges my guests, then melts into a purring blanket the second I sit down with a book.'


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
