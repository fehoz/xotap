# xotap

xotap grew out of a script I kept copying between projects to handle trailer parse in Git repositories.

xotap: compact git utility for trailer parse (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)

## Install

```sh
pip install git+https://github.com/fehoz/xotap
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m xotap input.git
```

Or from code:

```python
from main import run

status = run(["--report", "data.git"])
print(status)
```

Exit status is 0 when every ref passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--max N` | stop after N refs |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--stdin` | read from standard input instead of a file |

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: merged branches are not always deleted on the remote, and shallow clones hide history that age checks depend on.

## Edge cases it handles

- Commit dates and author dates differ after a rebase.
- Tags can be lightweight or annotated, with different metadata.
- Branch names can contain slashes, which look like paths.
- Default branch names vary between main, master and others.

## FAQ

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.

**Does it change my Git repositories?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.

**What about very large inputs?**
It streams refs where the format allows, so memory stays roughly flat.


## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Merged branches are not always deleted on the remote. Shallow clones hide history that age checks depend on. Commit dates and author dates differ after a rebase. Tags can be lightweight or annotated, with different metadata. Branch names can contain slashes, which look like paths. Default branch names vary between main, master and others.

## Example report

```
xotap: ref 1: warn - merged branches are not always deleted on the remote
xotap: ref 2: fix - shallow clones hide history that age checks depend on
xotap: ref 3: ok - commit dates and author dates differ after a rebase
xotap: ref 4: warn - tags can be lightweight or annotated, with different metadat
xotap: ref 5: fix - branch names can contain slashes, which look like paths
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. There is no configuration file, only flags. Findings are sorted so output is stable.

## Changelog

- 0.1.0: first release.
