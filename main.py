# CSV column count: count fields per line under the brief's quote scanner.
import os
import re


# One quoted stretch exactly as the scanner walks it: an opening
# double-quote, then any mix of non-quote bytes and doubled
# double-quotes (a literal quote while inside), then the closing
# double-quote if there is one. With no closing quote the stretch
# runs to the end of the line, so the closing quote is optional and
# the greedy body consumes the rest of an unclosed stretch. A quote
# counts wherever it stands, so stretches may start mid-field.
# Deleting every stretch leaves only the commas that stood outside
# quotes; the field count is those commas plus one. Working on
# bytes is safe: comma, quote and LF are ASCII and never occur
# inside a multi-byte UTF-8 sequence, and lines end at LF only.
QUOTED = re.compile(rb'"(?:[^"]|"")*"?')
QUOTE = b'"'
COMMA = b","


def process(data):
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        # The final LF ends the last line; it does not start another.
        # An empty last line still survives: it ends in two LFs.
        lines.pop()
    answers = []
    append = answers.append
    sub = QUOTED.sub
    for line in lines:
        if QUOTE in line:
            line = sub(b"", line)
        append(str(line.count(COMMA) + 1))
    return ("\n".join(answers) + "\n").encode("ascii")


def main():
    name = [n for n in os.listdir("/input") if n.endswith(".in")][0]
    with open("/input/" + name, "rb") as handle:
        data = handle.read()
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "wb") as handle:
        handle.write(process(data))


if __name__ == "__main__":
    main()
