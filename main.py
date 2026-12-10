#!/usr/bin/env python3
"""Baccarat Rouge 540 at Home — a DIY inspired-by recipe.

Writes one short do-it-yourself recipe to /output/entry.txt. The recipe is
built only from the fragrance's public notes (saffron/jasmine top,
amberwood/ambergris heart, fir balsam/cedar/sugar cane/ambroxan/oakmoss
base) and is written to be both faithful to the scent and actually mixable.

Deterministic: same bytes on every run. Stdlib only, no network, no reads
outside this repository.
"""

import os
import stat

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

RECIPE = (
    "Baccarat Rouge 540 at Home: DIY blend (10 ml)\n"
    "\n"
    "Top: 2 drops saffron absolute (or 3 saffron threads steeped overnight\n"
    "in 1 ml alcohol), 4 drops jasmine absolute.\n"
    "Heart: 6 drops amberwood, 2 drops ambergris tincture (or 2 drops\n"
    "ambroxan 10%).\n"
    "Base: 3 drops fir balsam absolute, 3 drops cedarwood, 2 drops sugar\n"
    "cane absolute (or 1 drop ethyl maltol 10%), 2 drops ambroxan 10%,\n"
    "1 drop oakmoss 10% (keep low).\n"
    "\n"
    "Mix top, heart, then base in a 10 ml amber bottle; swirl.\n"
    "Rest 24 hours so the notes marry.\n"
    "Dilute with 30 ml perfumer's alcohol (vodka 40% works) for an eau\n"
    "de parfum, about 20% strength.\n"
    "Macerate 3-4 weeks in a cool, dark place, shaking once a week.\n"
    "Settled when the saffron softens and the amberwood warms into the\n"
    "balsam: then it is ready to wear.\n"
    "Apply 2 sprays to warm skin (wrists, neck); store away from light.\n"
    "Patch-test first: saffron and oakmoss are potent, never exceed the\n"
    "drops above. Absolutes: any perfumery supplier.\n"
)


def _clear_output_dir() -> None:
    """Remove only the *contents* of /output, never /output itself."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            for root, dirs, files in os.walk(path, topdown=False):
                for f in files:
                    os.unlink(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(path)
        else:
            os.unlink(path)


def main() -> int:
    _clear_output_dir()
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT_FILE, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
