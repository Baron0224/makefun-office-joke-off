#!/usr/bin/env python3
"""A one-sentence office joke: the Monday stand-up's fifteen-minute limit.

The joke is written atomically: main() encodes it, checks the 1-199
character gate, writes it to a temporary file beside the destination,
then replaces /output/entry.txt in one move, so a failed run never
leaves a partial entry behind. The output file is made world-readable
(mode 0644) and its directory 0755 before exit, so the scorer can read
it. Stdlib only.
"""

import os
import tempfile

JOKE = "The Monday stand-up has a strict fifteen-minute limit, which is exactly why it runs forty-five minutes over every single week."
CEILING = 199
TARGET = "/output/entry.txt"


def main():
    text = JOKE.strip()
    if not 1 <= len(text) <= CEILING:
        raise SystemExit("joke is %d chars, gate is 1-%d" % (len(text), CEILING))
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    try:
        os.chmod(folder, 0o755)
    except OSError:
        pass
    fd, tmp = tempfile.mkstemp(dir=folder, prefix=".entry-")
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(text.encode("utf-8"))
        os.replace(tmp, TARGET)
        os.chmod(TARGET, 0o644)
        with open(TARGET, "rb") as stream:
            if stream.read() != text.encode("utf-8"):
                raise SystemExit("written entry does not match joke text")
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    print("joke written (%d chars) to %s" % (len(text), TARGET))


if __name__ == "__main__":
    main()
