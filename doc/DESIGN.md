# DESIGN — documentación de FotR

Sistema visual de la documentación. La marca (logotipo, paleta, tipografía, tono) está en
[`marca/libro_de_marca.html`](marca/libro_de_marca.html); este documento dice cómo se aplica
en el sitio. Los valores de color no se copian aquí a mano: salen de
[`marca/tokens.css`](marca/tokens.css), que genera `marca/build_marca.py`.

## Lector y modo

- **Quién lee:** usuarios de FotR con formación avanzada en CFD, métodos numéricos y ciencia
  de datos. Abren la documentación con una pregunta concreta: qué firma tiene un método, qué
  hay en `data_dict`, por qué un caso no aparece.
- **Modo:** lectura (*Read*). La página es un documento técnico; la marca vive en el marco
  (cabecera, índice lateral, pictogramas) y la columna de lectura se queda tranquila.
- **Idiomas:** español e inglés en el mismo fichero; un botón cambia de uno a otro y la
  elección se recuerda.

## Entrega

- Un único HTML autónomo, `doc/index.html`, generado por `doc/build_docs.py` a partir de
  Markdown (`doc/contenido/{es,en}/`), un índice TOML (`doc/contenido/indice.toml`) y los
  datos ya generados (`notebooks.json`, `docs.json`, imágenes). Funciona con doble clic, sin
  servidor ni red: CSS, JavaScript, fuentes y SVG van dentro. Las figuras de los notebooks se
  enlazan por ruta relativa (`frodo_sam/img/...`), porque incrustadas el HTML pasaba de 5 MB y
  git lo reescribiría entero con cada figura nueva.
- El HTML no se edita a mano. `build_docs.py --comprobar` no escribe nada y sale con 1 si el
  HTML se ha quedado atrás. Un enlace interno roto para la generación.

## Retícula

| Zona | Medida |
|---|---|
| Índice lateral | 17 rem, fijo al hacer scroll, con su propio scroll |
| Columna de lectura | máx. 42 rem (≈ 70 caracteres de STIX a 18 px) |
| Bloques anchos (código, tablas, notebooks, API) | máx. 60 rem |
| «En esta página» | 13 rem a la derecha, solo a partir de 1360 px |
| Márgenes del contenido | 3 rem lateral, 2,5 rem arriba; 1,25 rem en móvil |
| Móvil (< 880 px) | el índice pasa arriba y se pliega |

Espaciado en múltiplos de 0,25 rem. Más aire encima de un título que debajo: `h2` 3,5 rem
encima, 0,8 rem debajo.

## Tipografía

| Uso | Familia | Tamaño | Interlineado |
|---|---|---|---|
| Título de página `h1` | B612 Bold | 2,1 rem | 1,2 |
| Sección `h2` (raya de tinta debajo) | B612 Bold | 1,4 rem | 1,2 |
| Apartado `h3` | B612 Bold | 1,02 rem | 1,2 |
| Método en notebook | IBM Plex Mono | 1 rem, color acento | 1,3 |
| Texto | STIX Two Text | 18 px | 1,55 |
| Código y salidas | IBM Plex Mono | 0,8 em | 1,5 |
| Índice, rótulos, pies | B612 | 0,82 rem | 1,45 |

Cifras tabulares en tablas. Nada de mayúsculas de adorno; los personajes van en mayúsculas
porque así se llaman en el código.

## Color

Variables de `tokens.css`: `--papel`, `--superficie`, `--codigo`, `--tinta`, `--grafito`,
`--cota`, `--trazo`, `--acento`, `--acento-suave`, `--ambar`, `--ambar-suave` y
`--serie-1` … `--serie-6`. El modo oscuro sigue a `prefers-color-scheme`.

- **Acento** (`--acento`): enlaces, entrada activa del índice, nombre del método, foco.
  Nunca relleno decorativo.
- **Disponibilidad** (sí / no): se escribe con palabras; el color solo acompaña.
- **Figuras**: `marca/fotr.mplstyle`. Las capturas PNG llevan fondo blanco también en
  modo oscuro, con borde `--trazo`.

## Componentes

- **Índice lateral.** Friso de la Compañía arriba, búsqueda, y el árbol: Inicio, Empezar,
  los personajes (cada uno con su pictograma de `marca/logo/`), Conceptos, Problemas. La
  entrada activa va en acento y negrita; las ramas abiertas muestran sus hijos con sangría.
- **Ruta.** Encima del `h1`: `FRODO › CODA › reader`, cada tramo enlazado.
- **Nota y aviso.** Caja con borde completo y fondo tintado (`--acento-suave` / `--ambar-suave`)
  y un título en B612 («Nota», «Atención»). Sin barra lateral.
- **Notebook.** Por método: nombre en mono y acento, resumen, esquema de flujo (SVG, cajas
  de entrada → operación → salidas), celdas `In [n]` / `Out [n]` con su etiqueta a la izquierda
  y el conjunto de datos como etiqueta pequeña. La salida, con borde discontinuo.
- **Ficha de API.** Clase, fichero, bases y resumen; cada método en un `<details>` con la
  firma en mono (el nombre en negrita), el tipo devuelto y el resumen; dentro, parámetros,
  devuelve, excepciones y notas.
- **Tablas.** Solo líneas horizontales; cabecera en B612 pequeña con raya de tinta.
- **Código.** Fondo `--codigo`, borde `--trazo`, radio 6 px, scroll horizontal; nunca se
  parte una línea de código.

## Interacción

- Rutas con `#`: `#frodo/coda/reader`. Cada cambio de página es una entrada del historial,
  así que «Atrás» funciona.
- Si el JavaScript falla, todas las páginas quedan visibles una debajo de otra.
- Foco visible en acento (2 px) en enlaces, botones y resúmenes de `<details>`.
- Sin animaciones, salvo el desplazamiento suave al saltar a un ancla (desactivado con
  `prefers-reduced-motion`).

## Contenido

- La primera frase de cada página o sección responde en términos técnicos. El guiño de la
  saga, si lo hay, va después, en una línea y en cursiva.
- Rutas de datos relativas a `DATASETS` (un `pathlib.Path`), nunca a un usuario.
- Coma decimal en español, punto en inglés; unidades del SI con espacio fino.
