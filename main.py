"""ETH call emitter — final: prints tomorrow's ETH price call for the analyst judge."""

# Spot near $1,436 after a steep weekly drop; support holds, funding flat. Final wording locked after a local run.
TEXT = 'ETH: $1,448 (up, oversold bounce as the $1,406 support holds and flat funding leaves room for short covering into CPI)'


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
