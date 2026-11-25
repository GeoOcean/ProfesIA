# Prácticas · cuarto día

Dos enunciados de ingeniería, resueltos dos veces con IA: una con **GitHub
Copilot** (lo que hará el profesorado en clase) y otra con **Claude**. La idea
no es elegir ganador, sino ver qué hay que revisar en cada caso.

```text
practicas/
├── Practica Profesia.docx                 los enunciados (copiados abajo)
├── datos de 2013-04-01 a 2013-04-30.xls   sensores de un edificio (prof. Nacho Lombillo)
├── ODE2_Copilot.ipynb                     práctica 1, versión sencilla
├── ODE2_CLAUDE.ipynb                      práctica 1, versión «se ha venido arriba»
├── AnalisisDatos_Copilot.ipynb            práctica 2, versión sencilla
└── AnalisisDatos_CLAUDE.ipynb             práctica 2, versión «se ha venido arriba»
```

Abre los notebooks con la carpeta `ProfesIA` entera abierta en VS Code y el
entorno `profesia` seleccionado. Los de análisis de datos leen el `.xls` de esta
misma carpeta y necesitan `xlrd`, `plotly` e `ipywidgets`
(`conda install -n profesia -c conda-forge xlrd plotly ipywidgets`).

## Práctica 1 · Ecuación diferencial

Objetivo: resolver una ecuación diferencial de segundo orden y ver su
sensibilidad a los parámetros.

> Haz un notebook-python que resuelva esta ecuación diferencial,
> y''(t)+4·y(t)−3=f(t), donde f(t)=4·cos(2πt/10), y(0)=2, y'(0)=0, resuélvela
> en t=(0,40). Representa la solución. Después parametriza el problema de forma
> y''(t)+a·y(t)−b=f(t), donde f(t)=c·cos(2πt/d), y(0)=e, y'(0)=0, resuélvela en
> t=(0,4d), para que se pueda resolver para cualquier combinación de
> (a,b,c,d,e). Después haz un dashboard que represente la solución en donde haya
> sliders para (a,b,c,d,e).

## Práctica 2 · Análisis de datos de sensores

Objetivo: analizar un fichero XLS con sensores de temperatura, humedad y viento
en el exterior de un edificio, y de temperatura, humedad y movimiento de la
estructura en el interior. Muestreo cada 30 segundos.

> Haz un notebook de jupyter para leer las series temporales y transformarlo a
> dataframe de pandas. Represéntalo gráficamente las series temporales. Después
> haz el promediado horario y represéntalas. Después coge la serie de los
> sensores del exterior, representa la temperatura horaria, humedad horaria y
> velocidad del viento horaria. Después haz el scatter 3D con plotly de estos
> datos. Después haz el scatter en coordenadas polares de velocidad del viento y
> dirección del viento.

## Qué mirar al comparar

| | Copilot | Claude |
| --- | --- | --- |
| Tamaño | 4–8 celdas, sin texto | 14–27 celdas, la mitad explicación |
| ¿Funciona con *Restart → Run All*? | Revisar: celdas ejecutadas fuera de orden, faltan `import` | Sí |
| Lo que no pediste | Nada | Verificación analítica, cobertura mínima, exportar a CSV… |
| Lo que encuentra en los datos | — | El `.xls` está cortado en 65 535 filas (falta desde el 23/04) |
| Dirección del viento | Media aritmética (350° y 10° dan 180°) | Media vectorial |
| Riesgo | Errores silenciosos | Ahogarte en información; hay que pedirle que pare |
