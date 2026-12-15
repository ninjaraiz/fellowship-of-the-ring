# Visor

Un servidor pequeño en un proceso aparte y una página con three.js en el navegador, sin ParaView,
VTK ni conexión a internet.

```python
lg = LEGOLAS('MESH/Wind_turbine_disk_fluid_cgns_g2_mesh.h5')
h = lg.viewer.show()        # http://127.0.0.1:8766/
h.stop()                    # o se apaga solo 30 min después de cerrar la pestaña
```

```sh
python -m FotR.characters.legolas.viewer MESH/malla.h5 --port 8766
```

## Abrir la página desde otra máquina

El servidor escucha solo en `127.0.0.1`. Si corre en una máquina remota, el navegador local
necesita un túnel. Con VS Code conectado por Remote-SSH:

| Paso | Qué hacer |
|---|---|
| 1. Comprobar la conexión | La barra de estado debe indicar `SSH: <máquina>`; si no, no hay pestaña de puertos. |
| 2. Abrir **PUERTOS** | `Ctrl+J` abre el panel inferior; la pestaña **PUERTOS** (**PORTS**) está junto a **TERMINAL**. También: `Ctrl+Shift+P` → *Focus on Ports View*. |
| 3. Reenviar el puerto | El puerto es el de `h.url` (`8766` si estaba libre). Si no está en la lista: **Agregar puerto** (*Add Port* / *Forward a Port*), el número, Enter. Lanzado desde una terminal de VS Code suele reenviarse solo; **desde un notebook puede no hacerlo** y hay que añadirlo a mano. |
| 4. Abrir la página | En la columna **Dirección reenviada**, `Ctrl+clic` o el icono del globo. Normalmente `http://localhost:8766/`. |

Sin VS Code: `ssh -L 8766:127.0.0.1:8766 <máquina>` y abrir `http://localhost:8766/`.

> [!NOTE]
> Si no carga: el servidor se apaga a los 30 minutos sin la página abierta (`h` indica si sigue
> vivo); volver a llamar a `show()` para el servidor anterior del mismo `lg.viewer` y reutiliza su
> puerto, así que el reenvío sigue valiendo; si el `8766` estaba ocupado en la máquina remota, el servidor toma el siguiente libre y el
> válido es `h.url`; si estaba ocupado en el PC local, VS Code elige otro y vale el de la columna,
> no el que imprime Python.

## Controles

| Control | Qué hace |
|---|---|
| Zonas | una casilla por BC, con su color y número de caras, y un botón para encuadrarla. `interior` marca las zonas con celda a los dos lados; `sin BC` (en rojo), las caras exteriores sin BC |
| Dibujo | superficie, aristas o ambas. Las aristas son las de los **elementos**, siguiendo los nodos de alto orden; las diagonales de la triangulación no se dibujan. Opacidad ajustable |
| Color | por zona, por la solución cargada (valores por nodo, cada vértice con el de su elemento), por una métrica de calidad o por cualquier campo por celda pasado con `show(fields=...)`; con leyenda y, para los campos por celda, las diez peores celdas, seleccionables |
| Tiempo | con una solución con autoguardados: deslizador, paso a paso y reproducción, con escala de color fija |
| Capa | la capa de celdas que cruza un plano X, Y o Z (*crinkle slice*): una celda de espesor, con todas sus caras |
| Recorte | las celdas con el centroide a un lado del plano, enteras; las fronteras se recortan por el mismo plano en la GPU, así que el dominio se abre |
| Celda | al pulsar una cara: tipo, orden, zona, centroide, elemento en el fichero y su número en HORSES3D (el mismo más uno), y por cara la vecina (seleccionable) o la frontera |
| Vistas | ±X, ±Y, ±Z, encuadrar y captura en PNG; un triedro indica la orientación |

three.js 0.160.0 va dentro del paquete (`static/three/`, licencia MIT), copiado sin cambios del
paquete oficial de npm y con su sha256 comprobado en los tests. La página no pide nada fuera del
propio servidor.

## Coste

El servidor envía superficies, nunca el volumen: fronteras por nombre y las celdas alrededor del
plano. Cada petición tiene un tope de **1 millón de triángulos** (unos 55 MB con las aristas); una
zona mayor se dibuja diezmada (una de cada k caras) y empieza oculta. Se cambia con
`show(max_triangles=...)`.

`show()` lanza un proceso que vuelve a leer el fichero, porque leerlo es más rápido que
enviárselo. Si la malla se construyó en memoria, se guarda antes en `~/.cache/FotR/legolas/` y el
servidor la borra al leerla. Es de solo lectura y la página le hace ping cada minuto. Para tener el
servidor en el propio proceso: `lg.viewer.server().start()`.
