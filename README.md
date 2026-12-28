# First to pass: CSV column count

![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)
![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/Mastomy2/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78-entry/rank.svg)
![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/Mastomy2/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78-entry/reward.svg)
Bounty: [https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Entry for the make.fun bounty "First to pass: CSV column count".

`main.py` (Python 3.13, standard library only) reads the single
`/input/<id>.in` file and writes `/output/<id>.out`: one integer per
input line, the number of CSV fields on that line under the brief's
scanner — a double-quote toggles the in-quotes flag wherever it
stands, a doubled double-quote inside quotes is one literal quote,
and a comma outside quotes separates fields. An empty line has one
field.

Quoted stretches are removed with a single regular expression that
walks a stretch exactly as the scanner does (opening quote, non-quote
bytes and doubled quotes, optional closing quote; an unclosed stretch
runs to end of line), leaving only the commas outside quotes. Lines
are split on LF only and processed as bytes, so other separators and
multi-byte characters never affect the count.
