"""Verify all finite comparisons for the paper. No third-party packages are used."""
import sys

if not __debug__:
    raise SystemExit("Run without -O or -OO.")
if sys.version_info < (3, 9):
    raise SystemExit("Use Python 3.9 or newer.")
sys.dont_write_bytecode = True

import bounds
import exchanges
import identities
import scalars
import witness


def main():
    scalars.run()
    witness.run()
    identities.run()
    required = bounds.run()
    exchanges.run(required)
    print("PASS: all finite checks in the supplement.")


if __name__ == "__main__":
    main()
