"""Noodle-upgrade emitter — final: toasts the brick before the broth."""

# Dry-pan toast first; chili crisp, soft egg, lime to finish. Final wording locked after a local run.
TEXT = 'Toast the dry noodle brick in a dry pan until golden, then cook as usual and finish with chili crisp, a soft egg, and a squeeze of lime — instant smoky depth, zero extra pots.'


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
