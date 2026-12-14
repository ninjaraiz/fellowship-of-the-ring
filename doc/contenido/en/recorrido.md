# Walkthrough: the rans5 database

The TIFON rans5 database gathers 280 steady CODA RANS solutions around a section of the wing of
the SSAM-Gen5 model, in the (α, M) plane, with two stages per case. This page walks through it
with four characters, one per step, on the same files used by Figures 1–4 of the paper that
presents the database.

*Four members of the Fellowship, one database: the whole road, no shortcuts through Moria.*

| Step | Character | What you get |
|---|---|---|
| 1. Mesh | [LEGOLAS](#legolas/formatos) (`read_msh22`) | physical groups, airfoil contour, thickness, domain size, cells at the edges |
| 2. Sampling | [GANDALF](#gandalf/rings) (`define_cases`, Halton) | which batch every case comes from |
| 3. Convergence | [FRODO, CODA](#frodo/coda/residuals) (residuals, `CodaLog`) | residual reduction of the 280 cases and stop criteria of one case |
| 4. Cp | [FRODO, PYLOM](#frodo/pylom/reader) | wall Cp in the subsonic, transonic and supersonic regimes |

The paper scripts are in [examples/TIFON_paper](../examples/TIFON_paper/README.md): they write
text tables for the pgfplots panels and print the numbers quoted in the text. The cells below do
the same computations and draw them in the style of this documentation.

> [!NOTE]
> Step 3 measures the reduction from free stream, not the library's `_norm` column. In rans5 the
> two differ by a factor of 2600 to 10,000 in the cases run in one go: see
> [Two residual normalisations](#frodo/coda/residuals:two-residual-normalisations).
