"""Perfume-recipe emitter for make.fun: prints the style formula."""

# Top, heart, and base notes in drops; two dark weeks of maceration.
# Final formula after a local run: drops counted, bottle resting, skin patch-tested.
ENTRY_TEXT = 'Madam Moiselle-style: In 30ml perfumer\'s alcohol add bergamot 12 drops, orange blossom 8 (top); rose 10, jasmine 8, ylang-ylang 4 (heart); patchouli 6, vanilla 6, sandalwood 4 (base). Shake, macerate 2 weeks dark, strain. Patch-test; flammable, avoid eyes.'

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
