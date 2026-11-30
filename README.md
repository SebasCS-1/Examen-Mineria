# Análisis y pronóstico de incidentes delictivos en Costa Rica

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)

---

## 1. Información académica

| Información | Detalle |
|---|---|
| Institución | Colegio Universitario de Cartago |
| Carrera | Tecnologías de Información - Big Data |
| Curso | BD-152 - Minería de Datos I |
| Profesor | Ronald Córdoba Vega |
| Periodo | III Cuatrimestre 2026 |
| Proyecto | Examen Final |
| Grupo | Grupo 4 - Series de tiempo |
| Fecha de entrega | 09 de diciembre de 2026 |
| Metodología | CRISP-DM |

---

## 2. Descripción del proyecto

Este proyecto tiene como finalidad analizar el comportamiento
de los incidentes delictivos registrados en Costa Rica durante
el periodo comprendido entre enero de 2023 y noviembre de 2024.

Mediante técnicas de minería de datos, análisis exploratorio,
estadística y modelado de series temporales, se identifican
patrones, tendencias, comportamientos estacionales y diferencias
en la distribución de los incidentes delictivos.

Se desarrollan y comparan los modelos Holt-Winters y SARIMA
para seleccionar el modelo con mejor desempeño y generar
un pronóstico de incidentes diarios para los 90 días
posteriores al periodo histórico.

Los resultados buscan contribuir a la planificación de
recursos policiales, la prevención del delito y la toma
de decisiones basada en datos.

---

## 3. Objetivos

### Objetivo general

Analizar el comportamiento temporal de los incidentes
delictivos registrados en Costa Rica entre 2023 y 2024
y construir series de tiempo que permitan modelar y
pronosticar su evolución.

### Objetivos específicos

- Comprender la estructura y calidad del dataset.
- Identificar y corregir inconsistencias en los datos.
- Analizar la distribución de los incidentes delictivos.
- Construir series temporales en distintas granularidades.
- Identificar tendencias y patrones estacionales.
- Entrenar modelos de pronóstico Holt-Winters y SARIMA.
- Evaluar y comparar el rendimiento de los modelos.
- Generar pronósticos y escenarios futuros.
- Formular recomendaciones basadas en los hallazgos.

---

## 4. Dataset

El conjunto de datos utilizado corresponde a estadísticas
policiales de Costa Rica, bajo el formato de datos abiertos
del Organismo de Investigación Judicial (OIJ).

**Archivo original:**

`MD1_ST_estadsticaspoliciales2023_2024.xlsx`

### Características

| Característica | Resultado |
|---|---:|
| Registros originales | 90.554 |
| Variables originales | 12 |
| Registros después de la limpieza | 87.174 |
| Registros considerados duplicados | 3.380 |
| Fechas convertidas desde texto | 40.945 |
| Variantes de escritura normalizadas | 188 |
| Observaciones diarias | 700 |
| Observaciones semanales | 100 |
| Observaciones mensuales | 23 |
| Días sin registros | 0 |
| Días atípicos identificados | 5 |
| Series temporales construidas | 12 |

### Variables originales

| Variable | Descripción |
|---|---|
| `Delito` | Tipo de incidente delictivo |
| `SubDelito` | Modalidad del delito |
| `Fecha` | Fecha del incidente |
| `Hora` | Franja horaria |
| `Victima` | Tipo de víctima |
| `SubVictima` | Clasificación específica de la víctima |
| `Edad` | Categoría de edad |
| `Genero` | Género registrado |
| `Nacionalidad` | Nacionalidad registrada |
| `Provincia` | Provincia del incidente |
| `Canton` | Cantón del incidente |
| `Distrito` | Distrito del incidente |

La variable objetivo del modelo corresponde a la cantidad
total de incidentes registrados por día, obtenida mediante
la agregación temporal de los registros individuales.

---

## 5. Metodología CRISP-DM

El desarrollo del proyecto se organiza en las seis fases
de la metodología CRISP-DM.

```mermaid
flowchart TD
    A[Comprensión del negocio] --> B[Comprensión de los datos]
    B --> C[Preparación de los datos]
    C --> D[Modelado]
    D --> E[Evaluación]
    E --> F[Pronóstico y hallazgos de negocio]
```

### Fase 1. Comprensión del negocio

- Definición del problema.
- Identificación de las necesidades del negocio.
- Establecimiento de objetivos.
- Formulación de preguntas de investigación.
- Definición de criterios de éxito.

### Fase 2. Comprensión de los datos

- Carga del dataset original.
- Identificación de dimensiones y tipos de variables.
- Análisis de frecuencias y distribuciones.
- Análisis cruzado de variables.
- Identificación de problemas de calidad.
- Análisis exploratorio inicial.

### Fase 3. Preparación de los datos

- Normalización de categorías.
- Corrección de formatos de fecha.
- Ordenamiento cronológico.
- Tratamiento de valores desconocidos.
- Eliminación de registros considerados duplicados.
- Creación de variables temporales derivadas.
- Análisis exploratorio de los datos limpios.
- Detección de valores atípicos mediante IQR.
- Construcción de series temporales.
- Exportación de los datos procesados.

### Fase 4. Análisis estructural y modelado

- Descomposición aditiva de la serie temporal.
- Análisis de tendencia y estacionalidad.
- Prueba de estacionariedad ADF.
- Diferenciación regular y estacional.
- Análisis de autocorrelación ACF y PACF.
- Selección de parámetros.
- División cronológica de entrenamiento y prueba.
- Entrenamiento del modelo Holt-Winters.
- Entrenamiento del modelo SARIMA.

### Fase 5. Evaluación

- Comparación de valores reales y pronosticados.
- Evaluación mediante MAE, RMSE y MAPE.
- Comparación gráfica de los modelos.
- Selección del modelo con menor error.

### Fase 6. Pronóstico y hallazgos de negocio

- Reentrenamiento del modelo seleccionado.
- Pronóstico de 90 días.
- Cálculo de intervalos de predicción.
- Construcción de escenarios.
- Identificación de hallazgos de negocio.
- Formulación de recomendaciones operativas.
- Identificación de limitaciones.
- Conclusiones generales.

---

## 6. Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| Python | Lenguaje principal del proyecto |
| Jupyter Notebook | Desarrollo y documentación del análisis |
| Pandas | Manipulación y transformación de datos |
| NumPy | Operaciones numéricas |
| Matplotlib | Visualización de datos |
| Seaborn | Visualización estadística |
| Statsmodels | Análisis y modelado de series temporales |
| OpenPyXL | Lectura y escritura de archivos Excel |
| BeautifulSoup | Transformación del informe HTML |
| Nbconvert | Exportación del notebook a HTML |
| HTML5 | Estructura del informe final |
| CSS3 | Diseño y presentación visual |
| JavaScript | Navegación e interactividad del informe |
| Git y GitHub | Control de versiones y colaboración |

---

## 7. Estructura del repositorio

```text
Examen-Mineria/
│
├── data/
│   ├── raw/
│   │   └── MD1_ST_estadsticaspoliciales2023_2024.xlsx
│   │
│   └── processed/
│       ├── incidentes_limpios.csv.gz
│       └── series_tiempo.xlsx
│
├── notebook/
│   ├── ExamenFinal_MD_BD-152_IIIC2026.ipynb
│   └── ExamenFinal_MD_BD-152_IIIC2026.html
│
├── estilos/
│   ├── styles.css
│   └── scripts.js
│
├── scripts/
│   └── personalizar_html.py
│
├── Entregables/
│   ├── Grupo4_PPT_MD.pptx
│   └── Informe_Final.html
│
├── ExamenFinal_MD_BD_152_IIIC2026.pdf
│
└── README.md
```

### Descripción de las carpetas

| Carpeta | Descripción |
|---|---|
| `data/raw/` | Dataset original sin modificaciones |
| `data/processed/` | Datos limpios y series temporales generadas |
| `notebook/` | Notebook principal y exportación HTML original |
| `estilos/` | Recursos visuales e interactivos del informe |
| `scripts/` | Código para generar el informe HTML personalizado |
| `Entregables/` | Archivos finales para presentación y evaluación |

---

## 8. Resultados del análisis

### Preparación de los datos

- Se analizaron 90.554 registros originales.
- Se obtuvo una base limpia de 87.174 registros.
- Se construyeron 12 tablas de series temporales.
- Se identificaron cinco días atípicos, los cuales
  fueron conservados.
- Se seleccionó la serie diaria para el modelado,
  debido a su cantidad de observaciones y ciclos
  estacionales disponibles.

### Principales hallazgos

- Disminución aproximada del 11,7 % en la incidencia
  diaria al comparar enero-noviembre de 2023 y 2024.
- Presencia de una estacionalidad semanal de siete días.
- Los sábados presentan el mayor efecto estacional positivo.
- Los martes presentan el menor efecto estacional.
- Hurto, asalto y robo representan aproximadamente
  el 80 % de los incidentes registrados.
- San José concentra el mayor volumen de denuncias.
- La tacha de vehículos presenta un comportamiento creciente.
- Las franjas de madrugada e inicio de la noche
  concentran una mayor proporción de registros.

---

## 9. Modelos desarrollados

Se utilizaron dos modelos de pronóstico para evaluar
su capacidad de representar el comportamiento temporal
de los incidentes delictivos.

### Holt-Winters

Seleccionado debido a la presencia de tendencia
y estacionalidad en la serie temporal.

### SARIMA

Seleccionado debido a la estructura temporal,
la autocorrelación y la estacionalidad semanal
identificadas durante el análisis.

Configuración utilizada:

```text
SARIMA(1,1,1)(0,1,1,7)
```

### División de los datos

| Conjunto | Observaciones | Porcentaje |
|---|---:|---:|
| Entrenamiento | 640 | 91,43 % |
| Prueba | 60 | 8,57 % |
| Total | 700 | 100 % |

La división se realizó respetando el orden cronológico
de las observaciones.

---

## 10. Evaluación de los modelos

| Modelo | MAE | RMSE | MAPE |
|---|---:|---:|---:|
| Holt-Winters | 14,52 | 17,66 | 14,23 % |
| SARIMA | **14,43** | **17,63** | **14,15 %** |

### Modelo seleccionado

**SARIMA(1,1,1)(0,1,1,7)**

SARIMA presentó errores ligeramente inferiores en
las tres métricas evaluadas.

Aunque ambos modelos obtuvieron resultados similares,
se seleccionó SARIMA para generar el pronóstico definitivo.

---

## 11. Pronóstico final

El modelo seleccionado fue reentrenado utilizando
los 700 días de información histórica disponible.

| Característica | Resultado |
|---|---|
| Modelo | SARIMA |
| Horizonte | 90 días |
| Fecha inicial | 01/12/2024 |
| Fecha final | 28/02/2025 |
| Intervalo de predicción | 95 % |
| Estacionalidad | Semanal |
| Tendencia pronosticada | Ligeramente descendente |

### Escenarios de pronóstico

| Escenario | Incidentes diarios aproximados |
|---|---:|
| Optimista | 66 - 94 |
| Esperado | 99 - 125 |
| Pesimista | 131 - 154 |

Los escenarios optimista y pesimista corresponden
a los límites inferior y superior del intervalo
de predicción.

Estas estimaciones representan el horizonte posterior
al cierre del dataset histórico y no constituyen
predicciones actualizadas a la fecha actual.

---

## 12. Instalación y configuración

### Requisitos previos

- Python.
- Git.
- Jupyter Notebook o JupyterLab.
- Navegador web.
- Editor de código, opcionalmente PyCharm o VS Code.

### 12.1 Clonar el repositorio

```bash
git clone https://github.com/SebasCS-1/Examen-Mineria.git
```

Ingresar a la carpeta del proyecto:

```bash
cd Examen-Mineria
```

### 12.2 Crear un entorno virtual

```bash
python -m venv .venv
```

### 12.3 Activar el entorno virtual

**Windows CMD:**

```cmd
.venv\Scripts\activate.bat
```

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux o macOS:**

```bash
source .venv/bin/activate
```

### 12.4 Actualizar pip

```bash
python -m pip install --upgrade pip
```

### 12.5 Instalar las dependencias

```bash
python -m pip install numpy pandas matplotlib seaborn statsmodels scipy scikit-learn openpyxl jupyterlab notebook ipykernel nbconvert beautifulsoup4
```

---

## 13. Ejecución del proyecto

### 13.1 Verificar el dataset

Antes de ejecutar el notebook, verificar que el archivo
original se encuentre en la siguiente ubicación:

```text
data/raw/MD1_ST_estadsticaspoliciales2023_2024.xlsx
```

### 13.2 Iniciar JupyterLab

Desde la raíz del repositorio, ejecutar:

```bash
python -m jupyterlab
```

Abrir el siguiente archivo:

```text
notebook/ExamenFinal_MD_BD-152_IIIC2026.ipynb
```

### 13.3 Configurar el directorio de trabajo

El notebook utiliza rutas relativas a la raíz
del repositorio, como `data/raw/` y `data/processed/`.

Antes de ejecutar las celdas, comprobar el directorio
de trabajo mediante:

```python
from pathlib import Path

print(Path.cwd())
```

Si el directorio de trabajo corresponde a la carpeta
`notebook/`, ejecutar:

```python
import os
from pathlib import Path

if Path.cwd().name == "notebook":
    os.chdir("..")
```

De esta manera, las rutas relativas apuntarán
correctamente a los archivos del proyecto.

### 13.4 Ejecutar el notebook completo

Seleccionar la opción:

```text
Kernel > Restart Kernel and Run All Cells
```

Ejecutar las fases en orden para garantizar que
todas las variables y resultados estén disponibles.

El dataset original se carga una sola vez en `df_raw`,
mientras que la preparación de los datos se realiza
sobre una copia denominada `df`.

### 13.5 Archivos generados

Durante la ejecución del notebook se actualizan
los siguientes archivos:

```text
data/processed/incidentes_limpios.csv.gz
data/processed/series_tiempo.xlsx
```

El archivo Excel contiene las 12 tablas de series
temporales construidas durante la preparación
de los datos.

---

## 14. Generación del informe HTML

El proyecto incluye un informe HTML personalizado
que conserva el código, las interpretaciones,
las tablas y los resultados del notebook.

### 14.1 Exportar el notebook a HTML

Después de ejecutar todas las celdas y guardar
el notebook, abrir una terminal desde la raíz
del repositorio.

Ejecutar:

```bash
python -m nbconvert --to html --template lab "notebook/ExamenFinal_MD_BD-152_IIIC2026.ipynb"
```

Este comando genera el archivo:

```text
notebook/ExamenFinal_MD_BD-152_IIIC2026.html
```

### 14.2 Personalizar el informe

Ejecutar el siguiente comando:

```bash
python scripts/personalizar_html.py
```

El script realiza las siguientes operaciones:

- Lectura del HTML original.
- Organización de las seis fases CRISP-DM.
- Generación del índice lateral.
- Creación de apartados desplegables.
- Incorporación de la portada académica.
- Incorporación de perfiles y repositorio de GitHub.
- Integración de CSS y JavaScript.
- Validación de la conservación de código y resultados.
- Generación del informe final.

El archivo generado se almacena en:

```text
Entregables/Informe_Final.html
```

### 14.3 Visualizar el informe

Abrir `Informe_Final.html` directamente desde
cualquier navegador web.

En Windows también puede utilizarse:

```cmd
start "" "Entregables\Informe_Final.html"
```

No es necesario iniciar un servidor web para
visualizar el informe.

### Funcionalidades del informe

- Índice lateral navegable.
- Fases y apartados desplegables.
- Expansión y contracción de contenidos.
- Visualización y ocultamiento del código.
- Navegación rápida.
- Tablas y gráficos originales.
- Diseño adaptable a diferentes pantallas.
- Enlaces al repositorio y perfiles de GitHub.
- CSS y JavaScript personalizados integrados en el HTML.

Algunas dependencias originales de Jupyter y los
enlaces externos pueden requerir conexión a Internet.

---

## 15. Entregables

| Archivo | Descripción |
|---|---|
| [Notebook principal](notebook/ExamenFinal_MD_BD-152_IIIC2026.ipynb) | Desarrollo completo del proyecto |
| [Informe final HTML](Entregables/Informe_Final.html) | Informe interactivo con código y resultados |
| [Presentación PowerPoint](Entregables/Grupo4_PPT_MD.pptx) | Presentación de resultados y hallazgos |
| [Datos procesados](data/processed/incidentes_limpios.csv.gz) | Dataset después de la limpieza |
| [Series temporales](data/processed/series_tiempo.xlsx) | Series construidas durante el análisis |

Para consultar el informe HTML, descargar el archivo
y abrirlo localmente en el navegador.

---

## 16. Limitaciones

- Periodo histórico inferior a dos años.
- Ausencia de identificadores únicos de denuncia.
- Imposibilidad de confirmar individualmente
  los registros considerados duplicados.
- Exclusión de delitos no denunciados.
- Ausencia de variables económicas, sociales
  y acontecimientos externos.
- Incertidumbre asociada al horizonte de pronóstico.
- Pronóstico agregado a nivel nacional.

Los resultados deben interpretarse como estimaciones
estadísticas que apoyan la toma de decisiones.

---

## 17. Integrantes del proyecto

| Integrante | Responsabilidad | GitHub |
|---|---|---|
| Andrei Calderón Vega | Evaluación, pronóstico y hallazgos de negocio | [@andreyac1397](https://github.com/andreyac1397) |
| Jeriel Eduardo Fonseca Ramírez | Preparación de los datos | [@jeriel169017-a11y](https://github.com/jeriel169017-a11y) |
| Camila Jiménez Gómez | Comprensión del negocio y de los datos | [@camjg-16](https://github.com/camjg-16) |
| Sebastián Calvo Solano | Entrenamiento de los modelos | [@SebasCS-1](https://github.com/SebasCS-1) |
| Luis Diego Montero Vargas | Análisis estructural de las series | [@DiegoMonteroCRC](https://github.com/DiegoMonteroCRC) |

---

## 18. Conclusión

La aplicación de la metodología CRISP-DM permitió
transformar los datos originales en información útil
para comprender el comportamiento de los incidentes
delictivos en Costa Rica.

El análisis permitió identificar tendencias,
patrones estacionales y diferencias en el comportamiento
de los delitos.

SARIMA presentó el mejor desempeño entre los modelos
evaluados, permitiendo generar estimaciones que pueden
contribuir a la planificación y prevención del delito.

---

<div align="center">

**Colegio Universitario de Cartago**

**BD-152 - Minería de Datos I**

**Grupo 4 | III Cuatrimestre 2026**

[Repositorio del proyecto](https://github.com/SebasCS-1/Examen-Mineria)

</div>
