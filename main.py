from pathlib import Path
import os

TEXT = r"""// Single pass, whole-line Set; preserve CR bytes.
import {readdirSync, readFileSync, mkdirSync, writeFileSync} from 'node:fs';
const file = readdirSync('/input').find(name => name.endsWith('.in'));
const id = file.slice(0, -3);
const rows = readFileSync('/input/' + file, 'utf8').split('\n');
if (rows[rows.length - 1] === '') rows.pop();
const header = rows[0];
const seen = new Set(); // Header separate from data.
const out = header === undefined ? [] : [header];
for (let i = 1, n = rows.length; i < n; i++) {
  const row = rows[i];
  if (!seen.has(row)) {
    seen.add(row);
    out.push(row);
  }
}
mkdirSync('/output', {recursive: true});
writeFileSync('/output/' + id + '.out', out.length ? out.join('\n') + '\n' : '');
"""


def main():
    text = TEXT.rstrip("\n") + "\n"
    if not 1 <= len(text) <= 1000:
        raise ValueError("Entry must contain 1..1000 characters")
    output = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
