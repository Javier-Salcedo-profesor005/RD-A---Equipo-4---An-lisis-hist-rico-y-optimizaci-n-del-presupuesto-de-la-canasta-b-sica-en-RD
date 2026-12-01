### Análisis histórico y optimización del presupuesto de la canasta básica en República Dominicana

**Grupo #4 · Sección A · Samsung Innovation Campus**

## Integrantes

- Aneurys Gabriel Peguero Peralta
- Agustina Jiménez Peña
- Daniel Contreras de los Santos
- Maxuel Sierra

---

## Planteamiento del problema

El aumento de los precios de los productos de primera necesidad es un reto para las familias dominicanas, sobre todo para las de ingresos limitados. Cuando los alimentos suben y los ingresos no crecen en la misma proporción, el hogar pierde poder adquisitivo y le cuesta más cubrir sus necesidades básicas.

Existen registros históricos del costo de la canasta familiar y de los precios de los productos, pero la información está dispersa en distintas fuentes y períodos. Eso dificulta saber cuánto ha cambiado el gasto necesario, qué productos han subido más y cómo afecta todo esto al presupuesto familiar.

## Objetivos

### Objetivo general

Desarrollar una herramienta en Python que analice y compare datos reales sobre el costo de la canasta familiar y los precios de productos básicos en República Dominicana a lo largo del tiempo, para identificar sus variaciones, evaluar su impacto en el presupuesto de los hogares y generar recomendaciones que contribuyan al ahorro.

### Objetivos específicos

- Limpiar y unificar los datasets de canasta familiar, inflación, ingresos laborales y precios por establecimiento.
- Analizar la evolución de la canasta familiar en los años 2020, 2022, 2024 y 2026.
- Comparar el costo de la canasta entre quintiles de ingreso y relacionarlo con la inflación y los ingresos.
- Comparar precios de productos básicos entre tipos de establecimiento para identificar dónde se puede ahorrar.

## Herramientas utilizadas

| Herramienta      | Uso                                           |
| ---------------- | --------------------------------------------- |
| Python           | Lenguaje principal del proyecto               |
| pandas           | Limpieza, transformación y análisis de datos  |
| matplotlib       | Gráficos                                      |
| numpy            | Apoyo en posiciones de barras de los gráficos |
| pathlib          | Manejo de rutas de archivos                   |
| Jupyter Notebook | Limpieza y visualización (`.ipynb`)           |
| Tkinter          | Interfaz gráfica                              |

## Datasets

Los datos originales están en `Datasets/Originales/` y los limpios en `Datasets/Procesados/`.

| Dataset                             | Contenido                                                                                                                                                                | Período                 | Fuente                                                                        |
| ----------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------- | ----------------------------------------------------------------------------- |
| `canasta_familiar.csv`              | Costo mensual de la canasta (RD$) por quintil de ingreso (1 al 5) y nacional                                                                                             | 2018-01 a 2026-10       | Banco Central de la República Dominicana https://economiacondatos.org/datos/  |
| `inflacion_ipc.csv`                 | IPC (base oct. 2019 – sep. 2020 = 100) y variaciones mensual, acumulada, interanual y promedio de 12 meses (%)                                                           | 1984-01 a 2026-10       | Banco Central de la República Dominicana https://economiacondatos.org/datos/  |
| `Ingresos_laborales.csv`            | Ocupados, ingreso por hora (RD$) y horas por semana, por tipo de ocupación (patrono, cuenta propia, Estado, privado, doméstico)                                          | 2014-T3 a 2026-T2       | Banco Central de la República Dominicana https://economiacondatos.org/datos/_ |
| `precios_establecimientos_2026.csv` | Precios de productos de primera necesidad por presentación y por tipo de establecimiento (supermercados grandes, supermercados pequeños, mercados, colmados y almacenes) | Julio – septiembre 2026 | Banco Central de la República Dominicana https://economiacondatos.org/datos/  |

## Resultados

La canasta familiar nacional subió de forma sostenida. El costo promedio mensual pasó de unos RD$ 35,600 en 2020 a unos RD$ 49,400 en 2026 (+38.6 %). Por tramos: 2020→2022 (+17.8 %), 2022→2024 (+8.2 %) y 2024→2026 (+8.7 %). El promedio de 2026 usa solo enero–octubre.

La inflación explica gran parte del salto inicial. La inflación interanual llegó a un pico de 10.5 % en mayo de 2021, bajó cerca de 3 % hacia 2024 y en octubre de 2026 estaba en 5.1 %.

El gasto pesa distinto según el ingreso. En octubre de 2026 la canasta del quintil 5 (≈ RD$ 81,700) cuesta más del doble que la del quintil 1 (≈ RD$ 30,000).

Ingresos por sector. Los empleados del Estado tienen el mayor ingreso por hora y el servicio doméstico el menor.

Ahorro por establecimiento. Al comparar un mismo producto y presentación entre tipos de tienda se ve dónde sale más barato comprar. Solo algunos productos (por ejemplo, la cebolla roja por libra) tienen precio en los cinco tipos de establecimiento, así que la comparación se limita a esos casos.

## Estructura del proyecto

```
Proyecto Python SIC/
├── Datasets/
│   ├── Originales/      # CSV tal como se descargaron
│   └── Procesados/      # CSV limpios (los genera limpieza_datasets.ipynb)
├── Imagenes/            # Gráficos en PNG (los genera AhorraRD_visualizacion.ipynb)
├── limpieza_datasets.ipynb
├── AhorraRD_visualizacion.ipynb
├── funciones.py
├── tkit.py
└── README.md
```

## Cómo ejecutar

1. Instalar Python y las librerías:
   ```bash
   pip install pandas matplotlib numpy jupyter
   ```
2. Colocar los 4 CSV originales en `Datasets/Originales/` y crear la carpeta `Datasets/Procesados/`.
3. Abrir una terminal en la carpeta del proyecto y ejecutar `jupyter notebook`.
4. Ejecutar `limpieza_datasets.ipynb`. Esto crea los CSV limpios en `Datasets/Procesados/`.
5. Ejecutar `AhorraRD_visualizacion.ipynb`. Esto crea la carpeta `Imagenes/` y guarda ahí cada gráfico en PNG.
6. La interfaz en Tkinter se ejecutará con `python tkit.py`.
