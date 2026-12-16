# Soluciones

`lg.solution` lleva una solución de HORSES3D a la malla, nodo a nodo, y el visor la dibuja.

```python
lg = LEGOLAS.from_control('outputs/marino_A_tsr_6.0/file_control_p3.control')  # malla + solución
lg.solution                                   # p, nodos (Gauss/GL), t, iteración, variables
lg.solution.node_field('u')                   # (celdas, nodos de la malla por celda)
lg.solution.cell_field('u')                   # media por elemento
lg.solution.load('RESULTS/adA_g2p3_0000500000.hsol', physical=True)   # otra, en SI
lg.viewer.show()                              # empieza coloreado por Mach
```

## De la solución a la malla

Un `.hsol` guarda, por elemento, la solución en (p+1)³ nodos de Gauss o de Gauss–Lobatto, en el
orden de elementos del `.h5` de la malla. LEGOLAS evalúa el polinomio de cada elemento en los nodos
geométricos (equiespaciados, orden Ngeo), y cada vértice que dibuja el visor toma el valor de
**su** elemento: los saltos de una solución DG entre elementos se ven tal cual, sin promediar. Las
variables primitivas (ρ, u, v, w, p, T, Mach, Cp y ‖V‖) se calculan en los nodos de solución y
después se interpolan.

> [!NOTE]
> Validado contra el solver: la geometría de LEGOLAS evaluada en los nodos de solución reproduce
> las coordenadas del `.hmesh` de HORSES3D con un error de 10⁻¹⁴ (turbina, nodos de Gauss, p = 2,
> 3 y 4; esfera, Gauss–Lobatto, p = 2).

**Soluciones con estadística de gasto.** Con `mass flow statistics = .true.` en alguna frontera
(rama `xs/mass-flow-BC` de HORSES3D), el solver añade detrás del marcador 99 de la solución unos
registros incrustados: la estadística ADF de cada frontera y el estado del controlador `mass flow
balance`, con un pie que apunta a dónde empiezan. FotR detecta ese pie y lee la solución hasta su
propio 99, así que LEGOLAS, FRODO y `fsp_report` la abren igual que cualquier otra.
`FotR.solver_tools.horses3d.read_extension(path)` lista los registros (frontera, tipo, posición y
tamaño), sin descifrarlos. En la FSP del fan ADP: `core_sink` y `core_source` (524 900 bytes cada
uno) y `MASSFLOW-CONTROL` (221 bytes).

| Entrada | Qué hace |
|---|---|
| `LEGOLAS.from_control(control)` | abre el caso como HORSES3D: `mesh file name` y `solution file name` del `.control`, relativos a su carpeta; `solution=` para otro `.hsol` (un autoguardado) o `''` para ninguno. Con el caso en marcha, la solución final aún no existe: carga el último autoguardado completo (`<nombre>_<iteración>.hsol`) y lo avisa, así que el visor sirve para seguir la simulación |
| `lg.solution.load(path, physical=False)` | una solución de volumen de esta malla (final o autoguardado); `physical=True` en SI. Comprueba que el número de elementos cuadra |
| `node_field` / `cell_field` / `point_field` | por (celda, nodo); media del elemento; un valor por nodo de la malla, promediando entre celdas (para `to_vtu(point_fields=...)`) |
| `lg.viewer.show()` | con una solución cargada, la página empieza coloreada por Mach, con un grupo «Solución» en el selector; `show(solution=...)` para otra |

## Series temporales

`lg.solution.series()` lista los autoguardados de la solución cargada (mismo nombre y mismo p:
`<nombre>.hsol` y `<nombre>_<iteración>.hsol`), ordenados por iteración y con su tiempo. El visor
los ofrece en el panel **Tiempo**. Cada instante se lee al pedirlo y los últimos quedan en memoria;
la escala de color es la del instante en que se eligió la variable, para poder comparar colores.
`show(series=False)` lo desactiva.

## Estadísticas y muestreo

`lg.solution.load()` también lee los ficheros de estadísticas (`<solución>.stats.hsol`, del bloque
`#define statistics`): `u`, `v`, `w` y `Vmag` son la velocidad media; `uu`, `vv`, `ww`, `uv`, `uw` y
`vw`, las tensiones de Reynolds (fluctuaciones: ⟨u′u′⟩ = ⟨uu⟩ − ⟨u⟩²); `tke`, la energía cinética
turbulenta; y `rho`, la densidad media.

`lg.solution.sample(xyz)` evalúa la solución en puntos cualesquiera: localiza cada punto en su
elemento (`lg.locate.points`, con la forma curva) y evalúa allí el polinomio. El valor es el de la
discretización del solver, no una interpolación entre nodos; los puntos fuera de la malla dan NaN.

```python
st = lg.solution.load('RESULTS/adA_g2p3.stats.hsol')       # medias de t = 35 a 40
y = np.linspace(1.355 - 0.894, 1.355 + 0.894, 201)          # y/R de -2 a 2
line = np.column_stack([np.full_like(y, 4.554), y, np.full_like(y, 0.817)])
r = st.sample(line, ['u', 'tke'])
a = 1 - r['u']                                                # déficit de estela en x/D = 1
```

> [!NOTE]
> Con la turbina de Mariño (modelo A, p = 2, estela estacionaria), la velocidad media muestreada en
> la posición de las seis sondas del `.control` coincide con la de las sondas hasta la cuarta cifra.

> [!WARNING]
> Todavía no: soluciones con p-adaptación, gradientes (vorticidad, criterio Q), superficies
> (`.surf.hsol`) y caras al orden de la solución cuando p > Ngeo.
