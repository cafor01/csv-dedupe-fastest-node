# Fastest CSV Dedupe Sprint in Node

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/cafor01/csv-dedupe-fastest-node/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/cafor01/csv-dedupe-fastest-node/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

`main.py` writes one UTF-8 judged text, `entry.txt`: a complete Node ES module
named `main.mjs`, with no dependencies. The final text is **700 ASCII
characters/bytes including exactly one trailing LF**, within the 1..1000-character
gate. The task and judge brief in the kit's `RULES.txt` were checked locally.

The Node text handles each `.in` file in `/input`, preserving its full id including
dots and writing `/output/<id>.out`. It creates the output directory once, reads
each file once with synchronous UTF-8 I/O, splits on LF, scans the data rows with
an indexed Set `has`/`add` loop, and writes once using array `push` and `join`.
The Set is new for each file. Expected time is linear in input bytes; memory is
proportional to one input file plus its retained rows. This is a whole-file batch
program, not a streaming implementation. No field parsing, trimming, regex in the
row loop, string accumulation or console output.

Edge-case decisions:

- Drop exactly one final empty split element. Double trailing LF retains one
  genuine blank data row; repeated blank data rows deduplicate normally.
- Keep the header separate from the data Set. A row equal to the header survives
  once as data: the task specifically deduplicates **data** rows.
- Preserve CR bytes. CRLF input retains CRLF output, and mixed LF/CRLF rows stay
  distinct. Spaces and all other row characters remain unchanged.
- Empty input produces empty output. Input consisting only of `"\n"` produces
  `"\n"`, preserving its empty header. The previous entry already did this:
  empty input split to `['']`, the pop left `[]`, and `header` was undefined.
  GPT's claimed empty-file defect was incorrect; no bug fix was needed.
- Every retained line receives its final LF, even if the input lacked one.
- Process all matching input files with independent seen Sets. The required
  single-file case works identically. No matching files produces no `.out` file.
  Inputs are assumed to be regular UTF-8 files as specified by the task; a
  directory ending in `.in` is outside this assumption.

Local verification uses Node v24.22.1 and Python 3.12.3. All seven benchmark
variants passed the same **54 byte-exact single-file cases**: the previous 20
explicit cases, four additional empty-header/CR cases, and 30 seeded randomized
cases checked against an independent streaming/list reference. These include
empty input, lone LF, header-equal data, CRLF, double/triple trailing LF, duplicate
blank rows, header-only input, no final LF, significant spaces, Unicode, mixed
endings and quoted whole lines. Tests check no console output, output-directory
creation, id mirroring, ignored non-input files, and one read/write per file.

A four-input fixture includes duplicate rows shared across files, empty input,
and a lone LF. All three multi-file variants produce all four correct outputs;
the four original single-file variants produce only one, as their code specifies.
The chosen final text also passed the earlier 20-case suite again. Entry generation
was tested normally and with `python3 -P -s`; output equals `work/main.mjs`
byte-for-byte, with exactly one trailing newline and a checked character budget.

Benchmark: 200,000 data rows, 100,000 unique rows followed by their duplicates,
50% duplicates, 4,000,009 input bytes. One unmeasured warmup per variant, then two
blocks of 15 interleaved fresh-process runs per variant, rotating and reversing
execution order (30 measurements each). Wall time includes Node startup, a
filesystem-path test adapter, and real synchronous I/O on a warm filesystem cache.
Every timed output was checked byte-for-byte. Block medians show substantial
load variation; small aggregate differences should not be treated as guarantees.

| Variant | Characters | Median ms | Block 1 ms | Block 2 ms |
| --- | ---: | ---: | ---: | ---: |
| Previous entry | 729 | 142.992 | 150.085 | 139.180 |
| Gemini unified loop | 673 | 142.654 | 205.779 | 135.997 |
| GPT one-add, readable names | 749 | 138.673 | 141.941 | 129.399 |
| Set-spread, single file | 543 | 138.852 | 188.624 | 129.720 |
| **Final: multi-file has/add** | 700 | 135.951 | 192.472 | 133.546 |
| Multi-file one-add | 750 | 132.385 | 194.542 | 131.829 |
| Multi-file Set-spread | 557 | 161.368 | 212.759 | 142.749 |

A focused follow-up used 40 alternating-order pairs of the multi-file has/add
and one-add loops. Medians were **128.303 ms has/add** and **137.432 ms one-add**.
The median paired one-add/has-add ratio was 0.988; its deterministic paired-ratio
bootstrap 95% interval was 0.965..1.023 (10,000 resamples). One-add won 23/40 pairs.
That does not establish a reliable advantage, so the final text keeps the clear
has/add loop. Neither the first benchmark's 2.6% aggregate one-add advantage nor
the follow-up's reversed medians alone justify a speed claim.

Reviewer decisions:

- Adopt the accurate whole-line/header/CR comment. Splitting and joining make
  unqualified "single pass" misleading even though the data-dedupe loop is one pass.
- Adopt multi-file handling: the readable has/add version is 700 characters,
  29 fewer than the previous entry, with one clear outer loop.
- Adopt `rows.at(-1)` for the one trailing pop; no per-row work is added.
- Reject the one-add size invariant without a reproducible timing benefit. It is
  correct, but needs a comment explaining that output length includes the header.
- Keep separate header setup instead of Gemini's unified loop, which adds header
  branches per row without a consistent measured speed benefit. Gemini's fenced
  code actually measures 673 characters with final LF, rather than its stated 675.
- Reject Set-spread for the final version: it needs a data-array slice, and the
  multi-file version showed no reliable speed advantage in this run. Its shorter
  text remains a valid baseline. Keep readable names instead of single-letter golf.

Raw timings, variants, fixtures and local scripts are in `../work/review-sprint/`,
outside the submitted repository. The existing `../work/redirect.cjs` preload
redirects `/input` and `/output` to fixtures, so the exact Node text runs unchanged.
No network, kit CLI, wallets or GitHub operations are needed.

Run the Python entry (standard library only) in the grading environment:

```sh
python3 -P -s main.py
```

It creates `/output/entry.txt`; a nonempty `OUTPUT_DIR` overrides the directory.
Before creating output, the writer validates the embedded text's 1..1000-character
budget, nonblank content, exactly one final LF, and absence of CR/NUL characters.
It writes the UTF-8 bytes directly, preserving the text without newline conversion.
From the parent working directory, generate and inspect the Node text:

```sh
OUTPUT_DIR=work/out python3 entry/main.py
cat work/out/entry.txt
```

Save that text as `main.mjs` and run `node main.mjs` with `/input/<id>.in`
available. Node writes `/output/<id>.out`. `OUTPUT_DIR` configures the Python
writer only; the Node text uses the task's absolute paths.

License: MIT; copyright cafor01.
