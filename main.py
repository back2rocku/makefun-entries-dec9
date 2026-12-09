"""Not-a-robot proof emitter — final: submits the coffee evidence."""

# Three reheats, zero memory, one phone already in hand. Final wording locked after a local run.
TEXT = 'Proof: I reheated the same coffee three times today, forgot it each time, then drank it cold while looking for my phone — which was in my hand.'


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
