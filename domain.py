"""Synthetic domain formatter CLI."""

import argparse
import unicodedata
from pathlib import Path

import idna


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--version', action='version',
                        version=Path(__file__).with_name('VERSION').read_text().strip())
    parser.add_argument('domain')
    args = parser.parse_args()
    value = unicodedata.normalize('NFC', args.domain.strip().lower())
    if not value or value.endswith('.'):
        parser.error('expected a nonempty relative domain')
    try:
        result = idna.encode(value).decode('ascii')
    except idna.IDNAError:
        parser.error('invalid domain')
    if result.endswith("."):
        parser.error("expected a relative domain")
    print(result)


if __name__ == '__main__':
    main()
