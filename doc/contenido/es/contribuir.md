# Contribuir

Cada línea de desarrollo vive en su propia rama, y su documentación va en esa misma rama: un cambio de
código no se da por terminado hasta que esta guía lo explica. El flujo completo, con los comandos, está
en [.claude/skills/fotr-desarrollo/SKILL.md](../.claude/skills/fotr-desarrollo/SKILL.md), que es también
la instrucción que siguen los agentes de Claude Code en este repositorio.

*Ni un paso fuera del camino.*

## Ramas

```text
main ──────────────●──────────────  lo publicado (GitHub Pages sale de aquí)
                  ↑ fusión decidida por el dueño
develop ──●───────●───────●───────  integración
           \     ↗         \
            feat/tema       fix/tema …
```

| prefijo | para qué |
|---|---|
| `feat/` | funcionalidad nueva |
| `fix/` | arreglo de un fallo, con el test que lo reproduce |
| `refactor/` | reorganizar sin cambiar el comportamiento |
| `doc/` | solo esta guía |
| `chore/` | herramientas, CI, configuración |

Una rama contiene una sola línea de trabajo. Lo que aparezca por el camino y no le pertenezca se abre
después en otra rama.

## Qué añade cada cambio a la guía

| Cambio | Contribución a la guía |
|---|---|
| Método o clase pública | Docstring en inglés (numpydoc; los rings, estilo Google) y `docs.json` regenerado con `doc/<visor>/generate_docs.py`; la clase nueva, en `TARGETS` y en el `api` de su página |
| Método de una pieza de FRODO o de un área de SAM | Celda en `doc/frodo_sam/notebooks_src/` con un ejemplo ejecutado sobre datos reales |
| Formato, ring, función de LEGOLAS o personaje nuevos | Su página en `doc/contenido/es/` y `en/`, su entrada en `indice.toml` y sus ejemplos |
| Arreglo visible para el usuario | El texto que describía el comportamiento antiguo, corregido; la trampa, en [Problemas frecuentes](#problemas) |
| Refactor sin cambio visible | Revisar que ningún texto ni ejemplo quede falso |

Los textos van en español e inglés a la vez y en registro técnico. Las rutas de datos se escriben como
`DATASETS/...`, y los enlaces internos como `#pagina` o `#pagina:ancla`.

## Comprobar

```sh
uv run -q --no-project --with shapely --with 'fonttools[woff]' --with markdown-it-py \
    python -I doc/build_docs.py --comprobar
```

| código de salida | significado |
|---|---|
| 0 | `doc/index.html` está al día con sus fuentes |
| 1 | hay que regenerar (`build_docs.py` sin `--comprobar`) y commitear el resultado |
| 2 | un enlace interno apunta a una página, un apartado o un fichero que no existe |

La acción de GitHub repite esta comprobación en cada push a `main` que toque `doc/` y publica lo
commiteado; no genera nada. Antes de proponer la fusión, la rama tiene los tests en verde, la guía
regenerada y el grafo de graphify actualizado.
