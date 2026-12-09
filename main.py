"""Late-excuse emitter — final: reports the unpaid dog-catcher detour."""

# Left on time; twenty minutes of dog-catching later, the dog is home. Final wording locked after a local run.
TEXT = "I left on time, but my neighbor's dog escaped and I became an unpaid dog-catcher for 20 minutes. He's home. My sprint was not heroic."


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
