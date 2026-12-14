# 🏥 SaludDigital_2026

## Proyecto Big Data – Análisis de Pacientes y Servicios Médicos

### 🎓 Datos académicos

- **Universidad:** Universidad Nacional de Cajamarca
- **Escuela Profesional:** Ingeniería de Sistemas
- **Curso:** Tópicos Especiales en Inteligencia de Negocios
- **Autor:** Robert Harol Saucedo Salazar
- **Docente:** Jaime Llanos Bardales
- **Semestre:** 2026-II

## 📋 Descripción del proyecto

El presente proyecto desarrolla un prototipo funcional de análisis de datos para el Centro Médico Bienestar 2026, aplicando herramientas de Big Data para la generación, limpieza, almacenamiento y visualización de información de pacientes y servicios médicos.

## 🎯 Objetivo general

Implementar un flujo de procesamiento y análisis de datos utilizando Python, MongoDB, GitHub y Jenkins para facilitar la toma de decisiones en el sector salud.

## 🛠️ Tecnologías utilizadas

- Python
- Visual Studio Code
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- MongoDB
- Git
- GitHub
- Jenkins

## 📂 Estructura del proyecto

- `data/`: Archivos CSV originales.
- `database/`: Datos procesados y limpios.
- `reports/`: Reportes y visualizaciones.
- `ci/`: Evidencias de integración continua.
- `git/`: Evidencias de control de versiones.
- `scripts/`: Notebooks de procesamiento.

## 🚀 Fases del proyecto

- [x] Fase 1 – Creación de carpetas.
- [x] Fase 2 – Definición del esquema.
- [x] Fase 3 – Generación de datos aleatorios.
- [x] Fase 4 – Proceso ETL.
- [x] Fase 5 – Carga de datos en MongoDB.
 [x] Fase 6 – Visualización de datos.
- [ ] Integración continua con Jenkins.

## 📊 Resultados

Proyecto en desarrollo. Los resultados serán incorporados conforme se completen las fases correspondientes.

### Fase 2 - Definición del esquema

Se generó el archivo base.csv con ocho atributos
y dos registros de referencia para establecer
la estructura del conjunto de datos de pacientes.

**Archivo generado:** [base.csv](data/base.csv)

**Notebook:** [2_Crear_Estructura.ipynb](scripts/2_Crear_Estructura.ipynb)

### Evidencia del primer commit

![Primer commit](git/1er_commit.png)

### Fase 3 - Generación de datos aleatorios

Se generaron 100 000 registros sintéticos de
pacientes utilizando Python, Pandas y NumPy.

El conjunto de datos incluye valores nulos,
duplicados, fechas inválidas, edades inconsistentes
y montos negativos para simular problemas reales
de calidad de información.

| Característica | Cantidad |
|---|---:|
| Registros generados | 100000 |
| Columnas | 8 |
| Distritos | 10 |
| Servicios médicos | 10 |

**Dataset:** [pacientes.csv](data/pacientes.csv)

**Notebook:** [3_Generar_Data_Turismo.ipynb](scripts/3_Generar_Data_Turismo.ipynb)

### Evidencia del segundo commit

![Segundo commit](git/2do_commit.png)

### Fase 4 - Proceso ETL

Se implementó un proceso de extracción,
transformación y carga utilizando Python,
Pandas y NumPy.

#### Actividades realizadas

- Extracción de los 100 000 registros originales.
- Eliminación de registros duplicados.
- Tratamiento de valores nulos.
- Normalización de campos de texto.
- Validación de edades y montos.
- Estandarización de fechas.
- Validación de tipos de datos.
- Generación del archivo limpio.

#### Resultados

| Indicador | Resultado |
|---|---:|
| Registros originales | 100000 |
| Registros limpios | COMPLETAR |
| Registros eliminados | COMPLETAR |
| Valores nulos finales | 0 |
| Duplicados finales | 0 |
| Columnas | 8 |

**Archivo generado:** [pacientes_clean.csv](database/pacientes_clean.csv)

**Notebook:** [4_Proceso_ETL.ipynb](scripts/4_Proceso_ETL.ipynb)

### Evidencia del tercer commit

![Tercer commit](git/3er_commit.png)

### Fase 5 - Carga de datos en MongoDB

Se implementó la conexión con MongoDB mediante
PyMongo y se almacenaron los registros procesados
en una base de datos NoSQL.

| Característica | Resultado |
|---|---|
| Servidor | localhost |
| Puerto | 27017 |
| Base de datos | SaludDigital_2026 |
| Colección | pacientes |
| Documentos almacenados | COMPLETAR |
| Índice único | id_paciente |

#### Actividades realizadas

- Conexión con MongoDB.
- Creación de la base de datos.
- Creación de la colección pacientes.
- Inserción de documentos por lotes.
- Validación de registros almacenados.
- Consultas de agregación.
- Verificación mediante MongoDB Compass.

**Notebook:** [5_Loading_MongoDB.ipynb](scripts/5_Loading_MongoDB.ipynb)

#### Evidencia de MongoDB

![MongoDB Compass](database/fase5_mongodb.png)

### Evidencia del cuarto commit

![Cuarto commit](git/4to_commit.png)

### Fase 6 - Reportes y visualización de datos

Se generaron cuatro reportes analíticos a partir
de los documentos almacenados en MongoDB,
utilizando Pandas y Matplotlib.

#### Reporte 1 - Pacientes atendidos por servicio

![Pacientes por servicio](reports/pacientes_atendidos_por_servicio.png)

#### Reporte 2 - Distribución por sexo

![Distribución por sexo](reports/distribución_por_sexo.png)

#### Reporte 3 - Distribución de edades

![Distribución de edades](reports/distribución_de_edades.png)

#### Reporte 4 - Promedio de montos por distrito

![Promedio de montos](reports/promedio_de_montos_por_distrito.png)

#### Visualización interactiva

Se incorporó un filtro por distrito mediante
ipywidgets para actualizar el análisis de
pacientes atendidos por servicio médico.

**Notebook:** [6_Reportes.ipynb](scripts/6_Reportes.ipynb)

### Evidencia del quinto commit

![Quinto commit](git/5to_commit.png)

## Fase 7 - Integración continua con Jenkins

Se configuró un pipeline de integración continua
mediante Jenkins y GitHub.

### Resultados obtenidos

- Creación del Job SaludDigital_2026.
- Configuración del repositorio GitHub.
- Conexión y autenticación exitosa.
- Descarga correcta del código fuente.
- Implementación del Jenkinsfile.
- Implementación del orquestador main.py.

### Evidencias

![Creación del Job](ci/job_jenkins1.png)

![Configuración GitHub](ci/job_jenkins2.png)

![Configuración Jenkins](ci/job_jenkins3.png)

## Limitaciones

La ejecución completa del pipeline quedó pendiente
debido a la configuración del ejecutable Python
en el entorno de Jenkins.

## Conclusiones generales

Se implementó un flujo de procesamiento de datos
para el Centro Médico Bienestar 2026, integrando
Python, Pandas, NumPy, MongoDB y Matplotlib.

Se generaron 100 000 registros sintéticos, se aplicó
un proceso ETL, se almacenaron los datos limpios
en MongoDB y se generaron cuatro reportes analíticos.

Se utilizó Git y GitHub para el control de versiones
y se implementó la configuración de integración
continua mediante Jenkins.