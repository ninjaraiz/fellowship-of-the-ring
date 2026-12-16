## Development workflow

Every code change follows the project skill `.claude/skills/fotr-desarrollo/SKILL.md`: load it before touching `FotR/` or `examples/`, creating a branch, committing or merging.
- One branch per area of work from `develop`, not per bug (`fix/horses`, `fix/legolas_interpretation`, `feat/…`, `refactor/…`, `doc/…`, `chore/…`), together with its part of the guide. Each bug keeps its ID in the line's `PLAN_*.md` and in the message of the commit that fixes it.
- Each change adds its contribution or explanation to the guide (`doc/index.html`, built from `doc/contenido/`); a change without it is not finished.
- Each fix carries its part of the guide (sources in `doc/contenido/`, ES and EN, and `doc/index.html` regenerated) in the same branch as the code. The branch is merged into `develop` only after the user has validated the fix on the real case. Pushing and moving `develop` to `main` are the user's decisions.

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- When graphify-out/graph.json exists, run `graphify query "<question>"` before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. Read raw files only for lines the graph or an earlier read already located. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.
