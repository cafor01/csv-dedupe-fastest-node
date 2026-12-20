from pathlib import Path
import os

TEXT = r"""// Whole-line data dedupe; keep header separate and CR bytes.
import {readdirSync, readFileSync, mkdirSync, writeFileSync} from 'node:fs';
mkdirSync('/output', {recursive: true});
for (const file of readdirSync('/input')) {
  if (!file.endsWith('.in')) continue;
  const id = file.slice(0, -3);
  const rows = readFileSync('/input/' + file, 'utf8').split('\n');
  if (rows.at(-1) === '') rows.pop();
  const out = rows.length ? [rows[0]] : [], seen = new Set();
  for (let i = 1, n = rows.length; i < n; i++) {
    const row = rows[i];
    if (!seen.has(row)) {
      seen.add(row);
      out.push(row);
    }
  }
  writeFileSync('/output/' + id + '.out', out.length ? out.join('\n') + '\n' : '');
}
"""


def main():
    text = TEXT
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise ValueError("Entry must contain 1..1000 characters")
    if "\r" in text or "\0" in text:
        raise ValueError("Entry must not contain CR or NUL characters")
    if not text.endswith("\n") or text.endswith("\n\n"):
        raise ValueError("Entry must end with exactly one newline")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    if not output_dir:
        raise ValueError("OUTPUT_DIR must be a nonempty directory path")
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
