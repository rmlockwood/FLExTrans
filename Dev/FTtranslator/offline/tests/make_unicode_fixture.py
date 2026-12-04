#
#   offline/tests/make_unicode_fixture
#
#   Ron Lockwood
#   SIL International
#   12/3/26
#
#   Version 3.17 - 12/3/26 - Ron Lockwood
#    Initial version. Records Python's str behaviour for every code point, so a test can hold PyStr.cs and FullCase.cs to it.
#
#   OVERVIEW (AI generated, then edited)
#
#   PyStr.cs and FullCase.cs reproduce Python's str methods in C# with tables of where Python and .NET disagree. Those tables go stale in two ways: a newer Python brings a newer Unicode with new
#   mappings, or a newer .NET changes its own Unicode data so a table entry is no longer needed or now conflicts. This script writes what this Python does for every code point to
#   fixtures/unicode/python-str.json, and FixtureTests.PythonStrForEveryCodePoint() runs the C# over every code point and compares. A .NET change fails the test the next time it runs; a Python
#   change fails it once this script is run again under the newer Python (make_fixtures.py runs it too).
#
#   The fixture also records the Python and Unicode versions. The test checks the Unicode version against PyStr.UnicodeVersion, so a fixture made with a newer Python fails even if nothing it
#   compares changed, and someone looks at the tables and bumps the constant on purpose.
#
#   WHAT IT RECORDS
#
#   For each code point (all of 0-10FFFF except the surrogates, which a .NET string can't hold alone): c.upper(), c.lower() and c.title() where they aren't c itself, and as range lists in
#   PyStr.cs's format the code points where c.isupper(), c.islower(), c.istitle() and c.isspace() are true, where c is cased (c + "A" title-cases to end in "a", the only way Python shows its
#   Cased property), and where splitlines() breaks ("a" + c + "b" splits in two). Final sigma depends on context, so the hand-written test in PythonCaseMappings() covers it instead.
#
#   CODE STRUCTURE
#
#   ranges() compacts a list of code points; hexes() writes a string as code points; makeUnicode() builds and writes the fixture and is what make_fixtures.py calls; main() runs it alone.
#

import json
import sys
import unicodedata
from pathlib import Path

FIXTURE = Path(__file__).resolve().parent / "fixtures" / "unicode" / "python-str.json"

def codePoints():
    '''Every code point a .NET string can hold as a whole character: all but the surrogates.'''

    return [cp for cp in range(0x110000) if not 0xD800 <= cp <= 0xDFFF]

def ranges(cps):
    '''Sorted code points as "XXXX-YYYY" and "XXXX" tokens, the format of PyStr.cs's constants.'''

    tokens = []
    i = 0

    while i < len(cps):

        j = i

        while j + 1 < len(cps) and cps[j + 1] == cps[j] + 1:

            j += 1

        tokens.append(f"{cps[i]:04X}" if i == j else f"{cps[i]:04X}-{cps[j]:04X}")
        i = j + 1

    return " ".join(tokens)

def hexes(s):

    return " ".join(f"{ord(ch):04X}" for ch in s)

def makeUnicode():
    '''Write fixtures/unicode/python-str.json. See the OVERVIEW above.'''

    allCps = codePoints()
    fixture: dict[str, str | dict[str, str]] = {"python": sys.version.split()[0], "unicode": unicodedata.unidata_version}

    # Case mappings: only where the result isn't the character itself, keyed by code point
    for name in ("upper", "lower", "title"):

        mapping = {}

        for cp in allCps:

            ch = chr(cp)
            result = getattr(ch, name)()

            if result != ch:

                mapping[f"{cp:04X}"] = hexes(result)

        fixture[name] = mapping

    # The character tests, as range lists
    tests = {
        "isupper": lambda ch: ch.isupper(),
        "islower": lambda ch: ch.islower(),
        "istitle": lambda ch: ch.istitle(),
        "isspace": lambda ch: ch.isspace(),
        "cased": lambda ch: (ch + "A").title().endswith("a"),
        "linebreak": lambda ch: len(("a" + ch + "b").splitlines()) == 2,
    }

    for name, test in tests.items():

        fixture[name] = ranges([cp for cp in allCps if test(chr(cp))])

    FIXTURE.parent.mkdir(parents=True, exist_ok=True)
    FIXTURE.write_bytes((json.dumps(fixture, indent=1) + "\n").encode("utf-8"))
    print(f"{FIXTURE.name} written from Python {fixture['python']} (Unicode {fixture['unicode']}).")

def main():

    makeUnicode()

if __name__ == "__main__":

    main()
