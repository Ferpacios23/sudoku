# 🧠 Solucionador de Sudoku con Visión Artificial

## 📋 Descripción del Proyecto

Este proyecto implementa un sistema completo de reconocimiento y resolución de Sudoku utilizando técnicas de visión artificial y aprendizaje automático. Desarrollado en **Visual Studio Code** con **Jupyter Notebook**, el sistema es capaz de:

- **Capturar y procesar** imágenes de tableros de Sudoku
- **Reconocer dígitos** mediante una red neuronal convolucional (CNN)
- **Resolver automáticamente** el puzzle utilizando algoritmos de backtracking
- **Superponer la solución** sobre la imagen original del Sudoku

## 🛠️ Configuración del Entorno de Desarrollo

### Prerrequisitos
- **Python 3.9.24** (versión utilizada en el proyecto)
- **Visual Studio Code** con extensión Jupyter
- **Git** (opcional)

### Estructura de Carpetas
```
sudoku/                          # Entorno virtual del proyecto
│
├── 📁 .vscode/                  # Configuración de VS Code
├── 📁 __pycache__/              # Archivos compilados de Python
├── 📁 img/                      # Imágenes del proyecto
│   └── 📄 Sudoku.png            # Imagen de ejemplo del Sudoku
├── 📄 README.md                 # Este archivo
├── 📄 requirements.txt          # Dependencias del proyecto
├── 📄 sudoku2.ipynb            # Jupyter Notebook principal
└── 📄 sudokuSolver.py          # Módulo resolvedor de Sudoku
```

### 🚀 Configuración Inicial

#### 1. Crear y Activar el Entorno Virtual
```bash
# Crear entorno virtual (si no existe)
python -m venv sudoku

# Activar entorno virtual
# Windows:
sudoku\Scripts\activate
# Linux/Mac:
source sudoku/bin/activate
```

#### 2. Instalar Dependencias
```bash
# Instalar desde requirements.txt
pip install -r requirements.txt

# O instalar manualmente:
pip install jupyter
pip install opencv-python
pip install tensorflow
pip install numpy
pip install matplotlib
pip install scikit-learn
pip install pillow
```

#### 3. Configurar VS Code
1. Abrir el proyecto en VS Code
2. Seleccionar el kernel de Jupyter:
   - `Ctrl + Shift + P` → "Jupyter: Select Kernel"
   - Elegir: `Python 3.9.24 ('sudoku': venv)`
3. Asegurarse de que la extensión Jupyter esté instalada

### 📓 Uso del Jupyter Notebook

#### Abrir y Ejecutar el Notebook
```bash
# Navegar al directorio del proyecto
cd ruta/del/proyecto

# Activar entorno virtual
sudoku\Scripts\activate  # Windows
source sudoku/bin/activate  # Linux/Mac

# Abrir Jupyter Notebook
jupyter notebook
# O abrir directamente en VS Code: sudoku2.ipynb
```

#### Configuración del Kernel en VS Code
1. Abrir el archivo `sudoku2.ipynb`
2. En la esquina superior derecha, hacer clic en el selector de kernel
3. Seleccionar: `Python 3.9.24 ('sudoku': venv)`
4. Verificar que aparezca `Python 3.9.24 ('sudoku': venv)` en la barra de estado

## 🎯 Funcionalidades del Sistema

### 🔍 Módulo de Visión Artificial
- Detección automática del tablero de Sudoku en imágenes
- Corrección de perspectiva para tableros inclinados
- Segmentación precisa de las 81 celdas individuales
- Preprocesamiento avanzado de imágenes

### 🤖 Modelo de Reconocimiento de Dígitos
- Red neuronal convolucional (CNN) entrenada con MNIST
- Precisión superior al 99% en dígitos escritos a mano
- Entrenamiento con aumento de datos para mejor generalización

### ⚡ Resolvedor de Sudoku
- Algoritmo eficiente de backtracking en `sudokuSolver.py`
- Verificación de reglas del Sudoku en tiempo real
- Compatible con tableros de diferentes dificultades

## 📝 Guía de Ejecución Paso a Paso

### 1. Preparación del Entorno
```python
# Celda 1: Verificar entorno
import sys
print(f"Python version: {sys.version}")
print(f"Python executable: {sys.executable}")

# Verificar instalación de paquetes
try:
    import cv2, tensorflow, numpy, matplotlib
    print("✅ Todas las dependencias están instaladas correctamente")
except ImportError as e:
    print(f"❌ Error: {e}")
```

### 2. Ejecución del Flujo Completo
El notebook `sudoku2.ipynb` está organizado en secciones:

- **Sección 1**: Carga y visualización de la imagen
- **Sección 2**: Preprocesamiento y detección de contornos
- **Sección 3**: Corrección de perspectiva y segmentación
- **Sección 4**: Entrenamiento del modelo de reconocimiento
- **Sección 5**: Predicción de dígitos y resolución del Sudoku
- **Sección 6**: Visualización de resultados

### 3. Ejecución por Secciones
```python
# Ejecutar celda por celda en orden
# Cada sección genera visualizaciones intermedias
# La última sección muestra el resultado final
```

## 🐛 Solución de Problemas Comunes

### Error: Kernel No Encontrado
```bash
# Verificar instalación de ipykernel
pip install ipykernel

# Registrar el entorno virtual como kernel
python -m ipykernel install --user --name=sudoku --display-name="Python (sudoku)"
```

### Error: Módulos No Encontrados
```bash
# Verificar que el entorno virtual esté activado
which python  # Linux/Mac
where python  # Windows

# Reinstalar dependencias
pip install --upgrade -r requirements.txt
```

### Error: No Se Detecta el Tablero
- Verificar que la imagen esté en la carpeta `img/`
- Asegurarse de que el Sudoku esté bien iluminado
- Probar con diferentes valores de umbral en el preprocesamiento

## 📊 Estructura del Código

### Archivos Principales
- **`sudoku2.ipynb`**: Notebook principal con el flujo completo
- **`sudokuSolver.py`**: Módulo con el algoritmo de resolución
- **`requirements.txt`**: Lista de dependencias del proyecto

### Dependencias Principales
```txt
opencv-python==4.8.0.74
tensorflow==2.13.0
numpy==1.24.3
matplotlib==3.7.2
scikit-learn==1.3.0
jupyter==1.0.0
```

## 🔧 Personalización

### Modificar Parámetros de Procesamiento
```python
# En el notebook, buscar y modificar:
ancho, alto = 450, 450           # Tamaño de procesamiento
umbral_confianza = 0.5           # Confianza mínima para dígitos
```

### Entrenar Modelo Personalizado
```python
# Modificar estas celdas para reentrenar:
epochs = 15                      # Épocas de entrenamiento
batch_size = 128                 # Tamaño del lote
```

## 📈 Resultados Esperados

Al ejecutar el notebook completo, deberías ver:

1. ✅ Imagen original con contornos detectados
2. ✅ Proceso de preprocesamiento paso a paso
3. ✅ Cuadrícula segmentada de 9x9 celdas
4. ✅ Gráficas de entrenamiento del modelo
5. ✅ Dígitos reconocidos y solución del Sudoku
6. ✅ Solución superpuesta en la imagen original

## 🤝 Contribuciones

Para contribuir al proyecto:

1. Asegurarse de usar Python 3.9.24
2. Trabajar dentro del entorno virtual `sudoku`
3. Ejecutar y probar todos los cuadros del notebook
4. Actualizar el `requirements.txt` si se añaden nuevas dependencias

## 📞 Soporte

Si encuentras problemas:
1. Verifica que el kernel correcto esté seleccionado en VS Code
2. Confirma que todas las dependencias estén instaladas
3. Revisa que la imagen `Sudoku.png` esté en la carpeta `img/`

---

**¡Listo para comenzar!** 🎉 Abre `sudoku2.ipynb` en VS Code, selecciona el kernel correcto y ejecuta las celdas en orden.
