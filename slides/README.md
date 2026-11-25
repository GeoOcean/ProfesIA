# ProfesIA · diapositivas del taller

Presentación en HTML del taller «La IA en tu ordenador: de ChatGPT a VS Code»
para el profesorado de la ETSI de Caminos, Canales y Puertos (Universidad de
Cantabria). El motor de diapositivas sigue al de las diapositivas de HyGloW, con los
colores de la Escuela (verde y granate oscuros).

## Ver y presentar

No hace falta compilar nada: abre `slides/index.html` en el navegador, o dentro
de VS Code con la extensión **Live Preview** (clic derecho → *Show Preview*).

- Flechas / espacio / botones de abajo para avanzar, `f` pantalla completa,
  botón de arriba a la derecha para modo claro / oscuro / automático.
- `index.html#8` abre directamente la diapositiva 8; los temas del resumen
  (diapositiva 2) enlazan al anexo.
- Diapositiva 14, «La viga, en directo»: arrastra la carga sobre la viga o usa
  los deslizadores. Lee `data/viga_datos.js`, que escribe
  `ejemplos/viga_interactiva.ipynb`.
- Clic en una foto para ampliarla; clic en el aviso del notebook (diapositiva 21)
  para ver el `.ipynb` por dentro.
- Los bloques de comandos tienen botón «Copiar»; la lista de comprobación se
  recuerda en el navegador de cada asistente.

## Diapositivas

| #     | Contenido                                                                                                         |
| ----- | ----------------------------------------------------------------------------------------------------------------- |
| 1     | Portada (cuarto día)                                                                                              |
| 2     | Resumen: días 1, 2 y 3 (enlaces al anexo)                                                                         |
| 3     | La práctica: carpeta `practicas/`, los dos enunciados y los pasos                                                 |
| 4     | Mismo enunciado, dos notebooks: Copilot frente a Claude                                                           |
| 5     | Copilot: los tres errores que hay que revisar                                                                     |
| 6     | Claude: lo que sobra y lo que vale oro                                                                            |
| 7     | Tu turno: prompts para arreglar, preguntar y frenar                                                               |
| 8     | Lista de comprobación y enlaces                                                                                   |
| 9–15  | Anexo, día 3: por qué VS Code, presentación como texto, librería → notebook → datos, viga en directo (14), retos  |
| 16–26 | Anexo, día 2: quién es quién, mapa, VS Code, extensiones, archivos, Miniforge, entorno, ejecutar, depurar, IA     |

## La viga en directo

```
ejemplos/vigas.py  ──►  ejemplos/viga_interactiva.ipynb  ──►  slides/data/viga_datos.js  ──►  slides/viga.js
  (fórmulas)              (exporta_para_diapositivas)          (curvas para P = 1 kN)          (multiplica por P y dibuja)
```

El notebook guarda la flecha y el momento para una carga de 1 kN en 31
posiciones; la diapositiva solo multiplica por P (el problema es lineal), así
que toda la física está en Python. El archivo de datos es `.js` y no `.json`
para que funcione también abriendo `index.html` con doble clic, sin servidor.
Si falta, la diapositiva pide ejecutar el notebook.

## Mantenimiento a mano

| Qué                                                                         | Dónde                                                              |
| --------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Versiones de los modelos (GPT-6, Claude 5.5, Gemini 3.5), a octubre de 2026 | diapositivas 17 y 18 de `index.html`                               |
| Copilot Student para docentes (200 créditos de IA al mes, octubre de 2026)  | diapositivas 8, 18 y 26                                            |
| Números del ejemplo (22.1 mm; 22 m con el error)                            | diapositivas 2, 8, 10, 13, 19, 24, 25; salen de `ejemplos/`        |
| Cifras de las prácticas (celdas, MB, b = 6, 65 535 filas, 54 %)             | diapositivas 4–6; salen de los notebooks de `practicas/`           |
| Perfil de la viga en directo (IPE 200)                                      | `PERFIL` en `ejemplos/viga_interactiva.ipynb`; vuelve a ejecutarlo |
| Números de diapositiva de los enlaces del resumen                           | diapositiva 2 (`href="#17"`…)                                      |

## Créditos de imágenes

- Fotos (Wikimedia Commons): Sam Altman, Oficina del Primer Ministro de Japón,
  CC BY 4.0; Dario Amodei, TechCrunch, CC BY 2.0; Demis Hassabis, John Sears,
  CC BY-SA 4.0; Satya Nadella, Brian Smale y Microsoft, CC BY-SA 4.0.
- Logos de marcas: [Simple Icons](https://simpleicons.org) (CC0), incrustados en
  `style.css`; logo de VS Code de Wikimedia Commons (dominio público); logo de
  Microsoft dibujado en CSS. Las marcas pertenecen a sus propietarios.
- Logo UC de unican.es; logo de la Escuela de Caminos de la propia Escuela; logo GeoOcean del grupo.
- El granate del tema (`--red`, #74223e) es el del logo de la Escuela.

## Archivos

```
slides/
├── index.html   contenido de las diapositivas
├── style.css    tema (verde/granate, claro y oscuro) + logos incrustados
├── deck.js      navegación, tema, ampliar fotos, ventana de código, copiar, checklist
├── viga.js      diapositiva interactiva de la viga
├── data/        viga_datos.js, generado por ejemplos/viga_interactiva.ipynb
└── assets/      fotos (people/) y logos (logos/)
```
