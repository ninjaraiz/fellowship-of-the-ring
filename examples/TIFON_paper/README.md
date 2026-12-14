# Figures of the TIFON database paper

These scripts generate the data of Figures 1–4 of the paper that presents the TIFON airfoil database:

> M. Jaraiz, D. Ramos, F. Gutierrez, M. Sánchez-Domínguez, L. Lacasa, E. Valero and G. Rubio,
> *The SHARP-Raptor Database: A Supersonic Machine Learning Benchmark for Airfoil Surface Pressure
> Prediction and Related Regression Challenge* (in preparation).

The database contains 280 steady RANS solutions of the flow around a section of the wing of the SSAM-Gen5
model, computed with CODA. Each script writes plain-text tables that the pgfplots panels of the paper read
(`fig/<name>/panel_*.tex` in the paper sources), so the figures can be regenerated or restyled without
touching the data again.

| Figure | Script | Piece of the Fellowship | Output folder |
|---|---|---|---|
| 1. Geometry and mesh | `fig1_geometry.py` | LEGOLAS: gmsh v2.2 reader (`legolas.io.gmsh.read_msh22`) | `fig/geometry` |
| 2. Sampling of the flow conditions | `fig2_sampling.py` | GANDALF: Halton definition of the cases | `fig/sampling` |
| 3. Convergence of the database | `fig3_convergence.py` | FRODO (CODA format): residuals and wall monitors | `fig/convergence` |
| 4. Pressure distributions | `fig4_cp.py` | FRODO (PYLOM format): reader of the published surface file | `fig/cp` |

## Usage

Run the scripts from the root of the paper sources, so that their default output folders are the ones the
paper expects:

```bash
python <FotR>/examples/TIFON_paper/fig1_geometry.py --mesh mesh_f22_v8_f0.75.msh
python <FotR>/examples/TIFON_paper/fig2_sampling.py --data <data_TIFON>
python <FotR>/examples/TIFON_paper/fig3_convergence.py --data <data_TIFON>
python <FotR>/examples/TIFON_paper/fig4_cp.py --surface CADGroup_3_stage_1_reordered.h5
```

Every script accepts `--out` to write elsewhere and prints the numbers quoted in the text of the paper
(thickness and domain size, number of cases per set, residual statistics, pressure levels), so that the
text can be checked against the data.

## Inputs

- **Figure 4** only needs the published surface file of the database, `CADGroup_3_stage_1_reordered.h5`
  (pyLOM format).
- **Figures 1–3** need the working files of the database, which are not distributed with it: the gmsh mesh,
  the case list and metadata of the computation (`rans5/metadata`), the set of selected candidates
  (`propuestas_INTA`) and the monitor files of every case (`rans5/outputs/<case>`). The default paths point to
  where they are kept by the authors.

## Requirements

The FotR environment of this repository. Figure 4 also needs
[pyLOM](https://github.com/ArnauMiro/pyLowOrder), which the PYLOM reader imports; if it is not installed,
add its sources to the path (`PYTHONPATH=<pyLowOrder>`).
