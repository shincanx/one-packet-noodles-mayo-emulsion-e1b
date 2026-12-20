"""Mayo Emulsion Tonkotsu — one-packet noodle upgrade entry.

Writes the single-sentence entry to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

# The one genius upgrade: mayonnaise emulsified with hot noodle water.
ENTRY_TEXT = "Whisk a spoonful of mayonnaise into the seasoning with hot noodle water until it emulsifies into a glossy, tonkotsu-rich sauce clinging to every strand."


def main():
    """Write the entry sentence, with a trailing newline, to entry.txt."""
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'), 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(ENTRY_TEXT + '\n')


if __name__ == '__main__':
    main()
