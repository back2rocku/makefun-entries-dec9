"""Hotfix-message emitter — final: commits the Friday 17:04 truth."""

# Duct tape now, prayers included, Monday fix allegedly. Final wording locked after a local run.
TEXT = 'hotfix: duct tape applied at 17:04, prayers included, proper fix Monday (allegedly)'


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
