# FELLOWSHIP OF THE RING (User Example)

*ANATOMÍA DE FRODO*

FRODO tiene varias subclases que le ayudan a cargar con el peso de su destino:
- READERS: Esta subclase contiene una clase necesaria para leer cada formato de anillo que FRODO puede tolerar. Dicha clase se instancia en db.reader cuando se especifica inicialmente el formato. A fecha de 22/09/2026, FRODO tolera los siguientes formatos de anillos:
    - CODA
    - CODA_SINGLE (una malla distinta por caso; es el formato de los estudios GCI)
    - NUMPY (archivos .npy, requiere `file=`)
    - NUMPYFILE (obsoleto, requiere `file=`)
    - PYLOM (requiere `file=`)
    - HORSES3D (acepta `strict=`)

- RESIDUALS: Es la parte instrospectiva de nuestro protagonista. Como muchos sabréis, es una habilidad cada vez menos común en la sociedad hoy en día y difícil de adquirir por la abundancia de mediocridad. Esta escasez se traslada a los formatos de anillos que tenemos. Actualmente (22/09/2026) sólo CODA, CODA_SINGLE (que reutiliza la misma clase que CODA) y HORSES3D permiten leer y analizar el proceso de cálculo de las simulaciones.
- SETS: Venga, que llegamos a la parte heróica. Llega un momento que, por muy jugoso que sea el anillo (los datos), hay que soltarlo. Esa fuerza interior reside en esta subclase. En ella se nos permite arrojar nuestro granito de arena añadiendo cálculos indirectos al dataset y exportarlos a los formatos disponibles. De nuevo, también está la opción de tirar a Smeagol con el anillo encima (exportar a formato pyLOM), y como en la obra original, esto también se ha dominado para que salga bien. Lo tienen todos los formatos; en HORSES3D, por ahora, solo la exportación a Tecplot (`to_tecplot`, con `horses2plt`).
- STATS: La cuarta pieza, y la última en llegar. Cuando ya tienes el anillo en la mano, toca preguntarse si los números se sostienen: estadísticos entre casos, diferencias entre stages y, en CODA_SINGLE, el estudio de convergencia de malla (Richardson y GCI). No lo tienen ni PYLOM, ni NUMPYFILE, ni HORSES3D.

Ojo con una regla que no se ve en el código: **lo que llames como `db.algo(...)` casi nunca vive en FRODO**. Se busca en `sets`, `reader`, `residuals` y `stats`, en ese orden, y gana el primero que lo tenga. Por eso la misma llamada puede tener firma distinta según el formato con el que abriste la base.

*ANATOMÍA DE SAM*

Como ya hemos dicho, SAM es ese compañero indispensable de viaje. El mítico compañero de trabajo que habla poco, pero te presenta una solución al apartado que no sabíais hacer ninguno. El callado de clase que misteriosamente saca un 5 en el examen pero que os ha explicado lo más importante de la asignatura para que aprovéis. El héroe sin capa, tan capaz de sostener las emociones del grupo como de enfrentarse a lo orcos más feos. Sus capacidades (clases) se dividen en:
- Gardener: SAM es capaz de organizar todos los datos de FRODO para crear diccionarios de tensores que transformaremos en Datasets. Cocina los datos por nosotros para ponerlos, vengan de donde vengan. También puede aligerarlos (reducir por frecuencia).

- HDF5reader: Un lector básico de archivos .h5 que facilita su estudio.

- Backpack: La mochila mítica del personaje donde encuentras cosas que es mejor llevar y no necesitar, que necesitar y no llevar (como los condones). Aquí encontraremos métodos estáticos que FRODO usará de vez en cuando sin pisparse. Algunos son muy generales y otros específicos, pero pocas veces los tendremos que usar nosotros como usuarios.

- Weapons: La parte más matemática (guerrera) del personaje. Métodos para ordenar geometrías 2D y 3D, métodos de derivación numérica y gradientes y un algoritmo para estudios con GMM. Lo que te daba pereza estudiar, pero que lo necesitas para todo. Aquí viven también los núcleos de interpolación malla-a-malla que usan los SETS por debajo.

- DifferentialOperators: El hermano callado de Weapons. Gradiente, jacobiano y divergencia sobre nubes de puntos dispersas por mínimos cuadrados móviles — es decir, **sin necesitar conectividad ni que los puntos estén ordenados**. Cuando la malla no está o no te fías de ella, es lo que quieres.

- DictVisualizer: La parte más ilustrativa (emocional) del personaje. Como FRODO trabaja mucho con diccionarios, aquí encontramos tres métodos gráficos para resumir la información de estos y que no nos comamos la cabeza con los dramas de FRODO.

Un detalle práctico: SAM **no se instancia nunca**. Todo se llama como `SAM.Area.funcion(...)`, y la única excepción es `SAM.HDF5reader`, que sí es un objeto porque guarda el fichero abierto.

En adelante, y como ahora no dispongo de más tiempo, resumiré la ayuda mínima necesaria en comentarios mientras navegas por este notebook. No dudes en escribirme si tienes dudas sobre la convivencia en esta comunidad (miguel.jaraizga@upm.es)

*LEGOLAS Y HORSES3D*

Cada uno tiene su carpeta, con dos notebooks y un script para usar tal cual:

- `legolas/legolas_mallas.ipynb`: leer mallas (`.h5`, `.cgns`, `.msh`), censo, comprobar BC contra el `.control` y el `parameter.ini`, calidad, resolución para LES, conversión y visor.
- `legolas/legolas_soluciones_marino.ipynb`: soluciones de HORSES3D sobre la malla (Mariño A): campos, autoguardados, estadísticas, sondas, perfiles de estela, visor y VTU.
- `legolas/revisar_caso.py`: `python examples/legolas/revisar_caso.py <control>` revisa la malla de un caso antes de lanzarlo.
- `horses3d/horses3d_campana.ipynb`: una campaña con GANDALF (esfera, Mach × Re): carpetas, prueba FSP, lanzamiento encadenado y seguimiento.
- `horses3d/horses3d_resultados.ipynb`: una campaña leída con FRODO (Mariño A): estados, residuos, disco actuador, campos en numpy y Tecplot.
- `horses3d/marino2024_casos.py`: las dos campañas de la validación de Mariño (sin opciones solo informa; `--generate`, `--submit A|B`).

*LAS FIGURAS DEL PAPER DE TIFON*

`TIFON_paper/` reúne los scripts que sacan los datos de las figuras 1–4 del paper de la base de datos TIFON (*The SHARP-Raptor Database*, en preparación). Cada figura la hace un miembro distinto de la Comunidad sobre la misma base (rans5), así que sirve de recorrido completo:

- `fig1_geometry.py`: LEGOLAS lee la malla gmsh y saca el perfil, el dominio y la malla en los bordes.
- `fig2_sampling.py`: GANDALF reconstruye las dos tandas Halton y las separa de los candidatos seleccionados.
- `fig3_convergence.py`: FRODO (CODA) lee los residuos y las integrales de pared de los 280 casos.
- `fig4_cp.py`: FRODO (PYLOM) lee el fichero de superficie publicado y saca el Cp de tres casos.

Se lanzan desde la raíz del paper y escriben en `fig/<nombre>`, donde los leen los paneles de pgfplots. Los detalles (entradas, cuáles son públicas, requisitos) están en `TIFON_paper/README.md`, en inglés, porque es la referencia cruzada pública con el paper.

*UNA ÚLTIMA COSA, SOBRE EL PESO DE LA MOCHILA*

Desde el 10/10/2026, importar la Comunidad ya no cuesta lo que costaba. `import FotR` son 3 ms y `from FotR import FRODO` unos 292 ms, porque cada personaje se carga al nombrarlo y las librerías gordas (torch, seaborn, scikit-learn, pyvista) solo entran cuando alguien las usa de verdad. Un flujo CODA entero no llega a tocar torch ni seaborn.

Si te pones a añadir código: usa `lazy_module('loquesea')` en la cabecera en vez de `import loquesea`, mete los `from loquesea import Algo` dentro de la función que los necesite, y si alguna anotación menciona una librería diferida, pon `from __future__ import annotations` arriba del todo. El porqué está en `FotR/_lazy.py`.
