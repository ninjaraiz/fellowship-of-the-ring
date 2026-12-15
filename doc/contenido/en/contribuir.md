# Contributing

Every line of development lives in its own branch, and its documentation goes in that same branch: a
code change is not finished until this guide explains it. The full workflow, with the commands, is in
[.claude/skills/fotr-desarrollo/SKILL.md](../.claude/skills/fotr-desarrollo/SKILL.md), which is also
the instruction that Claude Code agents follow in this repository.

*Not one step off the road.*

## Branches

```text
main ──────────────●──────────────  what is published (GitHub Pages is built from here)
                  ↑ merge decided by the owner
develop ──●───────●───────●───────  integration
           \     ↗         \
            feat/topic      fix/topic …
```

| prefix | for |
|---|---|
| `feat/` | new functionality |
| `fix/` | a bug fix, with the test that reproduces it |
| `refactor/` | reorganising without changing behaviour |
| `doc/` | this guide only |
| `chore/` | tooling, CI, configuration |

A branch holds a single line of work. Anything that turns up on the way and does not belong to it is
opened later in another branch.

## What each change adds to the guide

| Change | Contribution to the guide |
|---|---|
| Public method or class | English docstring (numpydoc; the rings use Google style) and `docs.json` regenerated with `doc/<viewer>/generate_docs.py`; a new class goes into `TARGETS` and into the `api` of its page |
| Method of a FRODO piece or a SAM area | A cell in `doc/frodo_sam/notebooks_src/` with an example run on real data |
| New format, ring, LEGOLAS function or character | Its page in `doc/contenido/es/` and `en/`, its entry in `indice.toml` and its examples |
| Fix visible to users | The text that described the old behaviour, corrected; the pitfall, in [Troubleshooting](#problemas) |
| Refactor with no visible change | Check that no text or example has become false |

Texts are written in Spanish and English at once, in a technical register. Data paths are written as
`DATASETS/...`, and internal links as `#page` or `#page:anchor`.

## Checking

```sh
uv run -q --no-project --with shapely --with 'fonttools[woff]' --with markdown-it-py \
    python -I doc/build_docs.py --comprobar
```

| exit code | meaning |
|---|---|
| 0 | `doc/index.html` is up to date with its sources |
| 1 | regenerate (`build_docs.py` without `--comprobar`) and commit the result |
| 2 | an internal link points to a page, section or file that does not exist |

The GitHub action repeats this check on every push to `main` that touches `doc/` and publishes what
is committed; it generates nothing. Before the merge is proposed, the branch has its tests green, the
guide regenerated and the graphify graph updated.
