"""Cat-review emitter — final: files the cat's verdict on the owner's life choices."""

# Two stars for effort; the treats budget keeps the human employed. Final wording locked after a local run.
TEXT = '★★☆☆☆ Works all day to pay for a home I already own, then apologizes for sitting in my chair. Acceptable staff. Terrible life strategy. Would keep for treats.'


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
