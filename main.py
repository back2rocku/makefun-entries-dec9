"""Perfume-recipe emitter — final: prints the Madam Moiselle-style formula."""

# Top, heart, base in drops; two dark weeks; patch-test first. Final wording locked after a local run.
TEXT = "Madam Moiselle-style: In 30ml perfumer's alcohol add bergamot 12 drops, orange blossom 8 (top); rose 10, jasmine 8, ylang-ylang 4 (heart); patchouli 6, vanilla 6, sandalwood 4 (base). Shake, macerate 2 weeks dark, strain. Patch-test; flammable, avoid eyes."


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
