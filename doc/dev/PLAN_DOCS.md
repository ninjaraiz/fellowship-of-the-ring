# Plan de la documentación

Sustituir los tres visores (`doc/frodo_sam/`, `doc/gandalf/`, `doc/legolas/`) por un único sitio
`doc/index.html`, generado por `doc/build_docs.py`. El diseño está en [DESIGN.md](../DESIGN.md);
la marca, en [marca/libro_de_marca.html](../marca/libro_de_marca.html).

## Cómo se genera

```sh
uv run --no-project --with shapely --with 'fonttools[woff]' --with markdown-it-py \
    python doc/build_docs.py                 # escribe doc/index.html
... python doc/build_docs.py --comprobar     # sale con 1 si index.html está desactualizado
uv run --no-project --with shapely --with 'fonttools[woff]' python doc/marca/build_marca.py
```

`build_docs.py` para con código 2 si un enlace interno apunta a una página pendiente, a un apartado que no existe o a un fichero que no está.

## Estado

| Sección | Estado |
|---|---|
| Inicio, con la tabla de siglas | hecha (ES/EN) |
| FRODO y sus cinco formatos (CODA, CODA_SINGLE, HORSES3D, NUMPY, PYLOM), 17 piezas | hecha: notebook y ficha de la API por pieza |
| SAM y sus seis áreas | hecha |
| GANDALF: fachada, Rings (coda, coda_single, horses3d) y Backpack | hecha: textos reescritos en registro técnico, ejemplos y API |
| Conceptos (`data_dict` según el formato, regla de `FlCc`) | hecha |
| Problemas frecuentes | hecha (GANDALF y LEGOLAS) |
| LEGOLAS: fachada y nueve guías (formatos, malla, censo, visor, calidad, resolución, conversión, localización, soluciones) | hecha: reescrita en registro técnico, con ejemplos y API |
| GIMLI, ARAGORN, SMEAGOL, Empezar | hecha: escritas desde cero; GIMLI y ARAGORN entran en `generate_docs.py` |
| Figuras de los notebooks con `marca/fotr.mplstyle` | hecha: `build_nb.py` aplica el estilo; los colores fijados en las celdas o en la librería se quedan |

## Hecho el 14/12/2026

1. Visores retirados: borrados `frodo_sam/index.html`, `gandalf/index.html` y `legolas/index.html`;
   los documentos internos (`HANDOFF.md`, `PLAN_*.md`, `ANALISIS.md`, `BUGS_*`, `DISENO_*`) están en
   `doc/dev/`. README, HANDOFF §7 y las rutas citadas en los docstrings, actualizados. Los JSON y los
   generadores se quedan; `guides.json` e `i18n.json`, que ya no leía nadie, se borraron.
2. `CODAReader.plot_state` distingue el estado por forma y color de la marca (círculo hueco gris,
   triángulo ámbar por stage, círculo azul lleno) y la leyenda cuenta los casos; tests en
   `FotR/tests/test_coda_plot_state.py`. Los demás métodos de dibujo de la librería conservan sus colores.
3. ARAGORN acepta `default_program`, y `default_n_cpus` se aplica cuando `run` no recibe `n_cpus`;
   sin programa, `run` lanza `ValueError`. Tests en `FotR/tests/test_aragorn_defaults.py`; quitado el
   aviso de su página.

4. Página «Recorrido: rans5» (`#recorrido`, notebook `notebooks_src/casos_rans5.py`, clave `casos` de
   `notebooks.json`): la base TIFON rans5 de la malla al Cp con LEGOLAS, GANDALF y FRODO, sobre los
   mismos datos que `examples/TIFON_paper/`. `build_docs.py` admite celdas `h` (título de sección por
   idioma, con su ancla).
5. Notebook de residuals de CODA: sección «Dos normalizaciones del residuo». En rans5, `_norm` (r/r0
   del stage) coincide con la reducción respecto a corriente libre en los 93 casos relanzados y es de
   2600 a 10 000 veces mayor en los 187 lanzados de un tirón; afecta a `update_converged_state`.
6. Publicación (15/12/2026): `.github/workflows/docs.yml` comprueba `build_marca.py` y
   `build_docs.py --comprobar` con versiones fijas (shapely, fonttools, brotli, markdown-it-py) y
   publica en GitHub Pages `index.html`, `frodo_sam/img/`, el libro de marca y `marca/logo/`. Los
   enlaces a `../examples` y `../FotR` se escriben como enlaces a GitHub. `?lang=en` abre el sitio en
   inglés. README con cabecera (imagotipo claro/oscuro, enlaces, resumen ES/EN), licencia MIT y
   tarjeta de vista previa (`doc/marca/tarjeta_github.png`).
7. Flujo de desarrollo (15/12/2026, rama `chore/skill-desarrollo`): skill del proyecto
   `.claude/skills/fotr-desarrollo/SKILL.md`, citada en `CLAUDE.md`. Cada línea de desarrollo va en su
   rama desde `develop` y lleva su parte de la guía; página «Contribuir» (`#contribuir`) con las ramas,
   qué añade cada cambio a la guía y los códigos de salida de `--comprobar`.

## Siguientes pasos

0. En GitHub (lo hace el dueño del repositorio): Settings → Pages → Source: GitHub Actions; About:
   descripción, web y temas; Settings → Social preview: subir `doc/marca/tarjeta_github.png`.
1. Logotipo: la silueta sale de un modelo 3D de Cults3D
   (`cults3d.com/es/modelo-3d/arte/el-senor-de-los-anillos-1987print3d`). Comprobar en la ficha la
   licencia del modelo (Cults muestra una por modelo, p. ej. CC BY-NC o «uso privado») y si permite
   obras derivadas, uso como logotipo y la atribución que pide, antes de publicar el repositorio.

## Decisiones

- Un solo HTML con ES y EN; el idioma se guarda en `localStorage` (`?lang=` en la URL manda).
- Rutas `#pagina` y `#pagina:ancla`; cada cambio entra en el historial, así que «Atrás» funciona.
- El texto es técnico; el guiño a la saga va en una sola línea en cursiva por página.
- En el código de los ejemplos, el prefijo local de los datos se muestra como `DATASETS`.
- Los diagramas de flujo más anchos que la columna se apilan en vertical en lugar de encoger el texto.
- Las rutas personales (`/home/<usuario>/...`) se muestran como `~/...`, también en los docstrings.
- Las figuras de los notebooks se enlazan por ruta relativa en lugar de incrustarse (unos 2,2 MB frente a 5,5 MB).
- Un enlace interno roto, a página o a apartado (`#pagina:ancla`), para la generación.
