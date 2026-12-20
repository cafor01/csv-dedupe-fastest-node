# Fastest CSV Dedupe Sprint in Node

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/cafor01/csv-dedupe-fastest-node/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/cafor01/csv-dedupe-fastest-node/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

`main.py` writes one UTF-8 judged text, `entry.txt`: a complete, dependency-free
Node ES module named `main.mjs`. The final text is 729 ASCII characters/bytes,
including exactly one trailing newline, within the gate's 1..1000 characters.
The task and judge brief in the kit's `RULES.txt` were checked locally.

The Node program discovers the single `.in` file in `/input`, preserves its full
id (including dots), and writes `/output/<id>.out`. It performs one synchronous
UTF-8 read, splits on LF, scans data rows once with an indexed loop and a cached
bound, then performs one write. Set lookups preserve first occurrence and order;
`push` plus `join` builds the output. Expected time is linear in input size with
memory proportional to the input plus unique rows. No CSV field parsing, trimming,
per-row regular expressions, string accumulation, dependencies or console output.

Edge-case decisions:

- Pop exactly one final empty split element. A double trailing LF therefore
  retains one genuinely empty data row; duplicate empty data rows collapse normally.
- Keep the header out of the seen Set. It is emitted once in its header role;
  a data row equal to it survives once as data. This follows the task's explicit
  distinction between the header and duplicate **data** rows.
- Preserve every CR byte. CRLF input retains CRLF output; mixed LF/CRLF rows
  remain different whole-line strings. No implicit normalization or loss of spaces.
- An empty file produces an empty output file. Header-only input emits that
  header followed by LF. A real empty header is preserved as an empty line.
- Every retained line gets its final LF, including an input row lacking one.
- Create `/output` recursively once, making an absent directory work without
  adding per-row work. Exactly one `.in` file is the task's precondition.

Local validation uses Node v24.22.1 and Python 3.12.3. The final program passes
20 byte-exact cases: basic duplicates, header-equal data, single/double/triple
trailing LF, no final LF, header-only with/without LF, empty file, empty header,
empty header with data, duplicate blank rows, CRLF, CRLF blank rows, CRLF
header-equal data, mixed endings, significant spaces, quoted whole lines, Unicode,
and Set-sensitive names (`__proto__`, `constructor`). Each case verifies discovery,
mirrored filenames, absent output directory creation, no console output, and
exactly one input read and output write. Another 80 seeded randomized cases pass
against an independent streaming/list reference.

Scratch scripts, fixtures, revision snapshots and raw timings remain in `../work/`,
outside the submitted repository. A small Node preload adapter redirects only
`/input` and `/output` filesystem paths into those fixtures; the exact unmodified
`main.mjs` text runs on real files. Both comparison implementations use identical
I/O and edge-case decisions.

Benchmark: 200,000 data rows, 100,000 unique rows followed by their duplicates
(50% duplicates), 4,000,009 input bytes. Fresh-process wall times include Node
startup, the test adapter, reading and writing, with a warm filesystem cache.
Seven interleaved runs per Set variant, rotating/reversing execution order:

| Implementation | Median |
| --- | ---: |
| v1: shift + for-of + Set | 152.063 ms |
| v2: indexed loop + Set | 134.324 ms |
| Final v3: indexed loop, cached bound + Set | 139.268 ms |
| Corrected `[...new Set(data)]` baseline | 130.574 ms |
| Naive `filter` + `indexOf` baseline | Timed out at 240,000 ms (one run) |

The final loop is close to the built-in Set-spread baseline here, which was
about 6% faster by median; these measurements do not establish a speed win over
Set-spread. The explicit loop exposes the header/data boundary and first-seen
logic for review. The quadratic baseline did not finish within four minutes.
Its timed attempt preceded the interleaved comparison. Earlier non-interleaved
medians (v1 255.287 ms, v2 864.499 ms, spread 527.014 ms) were affected by varying
load, including overlap with the naive run, and are not used for comparison.
Final runs ranged from 123.741 to 244.256 ms; timings are local observations,
not contest scores or guarantees.

Three authored versions were tested: v1 used `shift` and `for...of`; v2 avoided
shifting with an indexed loop; v3 cached the bound and clarified the header/CR
comments. All three passed the same explicit cases. Small loop differences are
runtime-sensitive; the indexed loop makes the single data pass easy to inspect.

To generate the entry in the grading environment (Python standard library only):

```sh
python3 -P -s main.py
```

This creates `/output/entry.txt`. `OUTPUT_DIR` overrides `/output`. For local use
from the parent working directory:

```sh
OUTPUT_DIR=work/out python3 entry/main.py
cp work/out/entry.txt work/main.mjs
```

Save the generated text as `main.mjs` and run `node main.mjs` in an environment
providing `/input/<id>.in`; it writes `/output/<id>.out`. The Node text uses the
specified absolute paths; `OUTPUT_DIR` configures only the Python text writer.
The writer validates the complete text length before writing with one final LF.

License: MIT; copyright cafor01.
