# Problemas frecuentes

## GANDALF

### AttributeError: type object 'GANDALF' has no attribute 'Backpack'

`Backpack` es el único nombre de `GANDALF._NON_DELEGATED`: la fachada no lo reenvía al ring. Y
como se pide sobre la clase y no sobre una instancia, `__getattr__` ni se ejecuta; de ahí el
`type object` del mensaje.

```python
# Falla
T, P, rho = GANDALF.Backpack.isa_atmosphere(h=11000)

# Funciona: importar el ring
from FotR.characters.rings import BaseRing
T, P, rho = BaseRing.Backpack.isa_atmosphere(h=11000)
mu = BaseRing.Backpack.Sutherland_law(mu0=1.716e-5, T=T, Treference=255.55)
```

`from FotR import BaseRing` no funciona: `FotR` solo exporta `FRODO`, `SAM`, `GANDALF`,
`LEGOLAS`, `ARAGORN`, `GIMLI`, `RunResult` y `EarendilsLight`. `GANDALF.some_light('isa_atmosphere')`
encuentra la ruta, con fichero y línea, sin importar nada.

### ValueError: Number of stages must be provided.

`num_stages` no tiene un valor por defecto útil: la firma dice `None` y el constructor lo
rechaza. Es deliberado: un número de stages equivocado no se nota hasta horas después, en el
clúster.

### RuntimeError: Cases must be defined before ...

Se llamó a `compute_param`, `add_param` o `generate_folders` sin `define_cases` antes. El orden
de la campaña está en [Rings](#gandalf/rings:el-orden-de-la-campana).

### ValueError en compute_param con un nombre de la fórmula

La fórmula se evalúa con un intérprete propio, no con `eval`. Solo reconoce columnas de
`df_cases`, claves de `externals`, números, `+ - * / ** %`, `sin cos exp log sqrt`, `pi` y
`np.*`. Cualquier otro nombre es un error explícito, no un `NaN`.

> [!NOTE]
> Las mayúsculas cuentan: si `define_cases(method='external')` recibió columnas `aoa` y `mach`, la
> fórmula tiene que decir `aoa`, no `AoA`.

### KeyError al formatear el nombre de carpeta

Las llaves de `folder_fmt` tienen que ser nombres de variables de diseño tal como los creó
`define_cases`. Con `'aoa_{AoA:.4f}'` y una columna `aoa`, falla.

### assign_jobs(submit=True) no ha encolado nada

Es lo esperado: `assign_jobs` solo **escribe** el nodo y las CPUs en cada script, también con
`submit=True`. El `sbatch` lo hace `submit_cases()`.

### RuntimeError: Are you on a Slurm cluster?

`assign_jobs` consulta `sinfo` y `submit_cases` llama a `sbatch`: los dos necesitan un nodo con
Slurm. Fuera del clúster se pueden generar las carpetas y dejar el reparto y el envío para allí.

### HORSES3D: la FSP no conserva la corriente libre en una malla con ley de pared

Hasta el 16/12/2026, `fsp_p<p>.control` heredaba de la plantilla `wall function`, `wall function
boundaries` y el resto de esa familia. HORSES3D aplica la ley de pared a las zonas de la lista sea
cual sea su `type`, así que esas caras llevaban `Inflow` y además el modelo de pared: la corriente
uniforme dejaba de ser solución y la prueba fallaba por algo que no era la malla. El ring ya quita
esas claves de la FSP, pone `use trip = .false.` y quita las `acoustic ...`; basta con volver a
llamar a `generate_folders` (con `overwrite=True` si las carpetas existen). [Prueba
FSP](#gandalf/rings/horses3d:prueba-fsp).

### HORSES3D: ValueError «surface monitors are numbered [...]»

HORSES3D cuenta los bloques `#define surface monitor` y lee los de número 1…n. Con un hueco (1, 2, 4),
el 3 sale vacío («Marker not specified … disabled») y el 4 no se lee nunca, sin error. El ring lo
comprueba en cada control antes de escribir nada: hay que numerar los monitores de la plantilla
seguidos. En la FSP, el ring renumera los que conserva.

## LEGOLAS

### Mallas y condiciones de contorno

| Síntoma | Causa | Qué hacer |
|---|---|---|
| PyHOPE: «internal face with multiple BCs» | una zona interior (como `disk_side` en la malla rellena) con tipo distinto de 100 en el `parameter.ini` | `census.check_bcs` lo detecta antes de lanzar PyHOPE |
| HORSES3D se para pidiendo el `type` de una zona interior | el control no declara `rotor_cylinder` u otra zona interior | `check_bcs` lo marca como error; vale cualquier tipo, no se aplica |
| meshio: «Couldn't read file ... as gmsh» | `.msh` 2.2 binario en big-endian (ANSA) | LEGOLAS lo lee con su intérprete y lo indica en `meta['byteorder']` |
| aviso «fail the tensor-order check» y áreas casi dobles | la g4 en `.msh` de ANSA usa un orden de nodos propio (61 de 125 no coinciden con gmsh) | `lg.convert.fix_order()` y después `write_msh`: PyHOPE lo acepta y da el mismo `.h5` que desde el `.cgns` |
| «is not an HDF5 file: probably a CGNS/ADF file» | CGNS en formato ADF | convertir con `adf2hdf` |
| cientos de miles de `orphan_nodes` | HEXA_20 (serendípito): solo se guardan las esquinas | normal; lo indica el aviso del lector |
| el `.cgns` o el `.msh` tienen más nodos que el `.h5` | nodos coincidentes que PyHOPE fusiona y el `.cgns` no (322 297 frente a 319 317 en la turbina g2) | `census.duplicates()` los cuenta y separa de las grietas |
| `entity_1` con 1,5 M caras interiores y una BC `fluid` vacía | el `.msh` de la esfera trae las caras interiores con etiqueta física 0 y el grupo `fluid` declarado sin elementos | inofensivo |
| un `.msh` v4 tarda unos 9 s | va por meshio | solo la v2.2 tiene intérprete propio |
| en un CGNS con varias zonas, las interfaces salen como caras exteriores | los nodos de zonas distintas no se fusionan | lo indica un aviso |

### Calidad y resolución

| Síntoma | Causa | Qué hacer |
|---|---|---|
| todas las celdas de la esfera con `jacobian_ratio` ≈ 0,07 | tetraedros partidos en hexaedros: esos hexaedros no son afines | es su valor normal (0,0741 en el tetraedro regular); no avisa por encima de 0,05 |
| aviso «cells are left-handed in this file's convention» | el formato numera ese tipo de celda al revés que VTK (prismas de gmsh) | informativo: los signos se corrigen por bloque |
| `growth` sale NaN | la pila de celdas solo se sigue por caras opuestas: hexaedros, o prismas apoyados en la pared por un triángulo. Las mallas 2D extruidas (TIFON) apoyan el prisma por un cuadrilátero, y los tetraedros no tienen cara opuesta | `y1` y los tamaños tangenciales sí salen |
| el y⁺ estimado no cuadra con el de la simulación | correlación de placa plana: ignora gradientes de presión, remansos y desprendimiento | usarlo para dimensionar la primera celda; el real sale del `.hsol` |

### Visor, conversión y soluciones

| Síntoma | Causa | Qué hacer |
|---|---|---|
| la página no puede crear un contexto WebGL | WebGL desactivado o sin aceleración en el navegador | activar la aceleración por hardware; con WebGL por software también funciona, más lento |
| el navegador local no llega a `h.url` y el puerto no está en **PUERTOS** de VS Code | el puerto no se reenvió solo (pasa al lanzar el visor desde un notebook) | **Agregar puerto** en **PUERTOS** con el número de `h.url` y abrir la dirección reenviada ([cómo](#legolas/visor)) |
| conexión rechazada al abrir la dirección | el servidor se paró (30 min sin la página abierta) o murió; su salida está en `h.log_path` | volver a lanzar `lg.viewer.show()` |
| una zona aparece como «1 de cada k» y desmarcada | supera `max_triangles` (1 M) | marcarla igualmente o subir el tope en `show()` |
| en el recorte no se ve la escalera | las caras del corte miran hacia el lado quitado | girar la cámara o cambiar de lado |
| ParaView deforma las celdas curvas de un `.vtu` | el fichero declara una versión de VTK anterior a la 2.2 | LEGOLAS escribe `version="2.2"`; si el `.vtu` viene de otra herramienta, revisar su cabecera |
| HORSES3D: «Actuator disk point not found in mesh» | una estación cae entre la cuerda y el arco de una cara curva | `lg.locate.horses3d_ad(dat, nranks)` dice cuáles se perderían; mover las estaciones o el plano |
| `ValueError: no record layout matches the file size` con un `.hsol` de un caso con `mass flow statistics`, y `fsp_report` dejándolo en `running` | antes del 16/12/2026, el lector no conocía los registros incrustados detrás de la solución | ya se leen; `read_extension` los lista ([cómo](#legolas/soluciones)) |
| `RuntimeError: no solution loaded and no path given` en `lg.solution.series()` tras `LEGOLAS.from_control` con el caso en marcha | antes del 16/12/2026, si la `solution file name` del control aún no existía, no se cargaba nada | ahora se carga el último autoguardado completo; el siguiente llega según `autosave interval` del control |
| «not a solution of this mesh» | el `.hsol` tiene otro número de elementos: es de otra malla | abrir el caso con `LEGOLAS.from_control`, que toma la malla del propio control |
