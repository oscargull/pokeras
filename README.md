# PoKeras - Pokemon + IA

Un proyecto de machine learning de Pokemon que realiza predicciones básicas de batallas usando redes neuronales.

## Características

### Sistema de Predicción de Batallas
- **Modelo de red neuronal**: Predice resultados de batallas Pokemon usando TensorFlow/Keras
- **Mecánicas del juego**: Implementa la fórmula real de cálculo de daño
- **Efectividad de tipos**: Matriz de efectividad de 18 tipos
- **Debug**: Detalles de cálculos de ataque

###  Generación de Imágenes Pokemon
- **Generación IA**: integración de modelo pre-entrenado por Lambdalabs
- **GUI**: Simple interfaz Qt con vista de imagen y autoguardado

###  Gestión de Datos
- **Integración API**: Obtiene datos de Pokemon desde PokeApi
- **Soporte de generaciones**: Maneja los datos por cada generacion
- **Exportación CSV**: Guarda datos para su uso

## Inicialización

### Prerrequisitos
- Python (probado en Python 3.13.7)

### Instalación

1. **Clonar el repositorio**
   ```bash
   git clone /oscargull/pokeras.git
   cd pokeras
   ```

2. **Crear entorno virtual**
   ```bash
   python -m venv pokeras_venv
   source pokeras_venv/bin/activate  # En Windows: pokeras_venv\Scripts\activate
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

4. **Descargar datos de Pokemon** (opcional, se descargan automáticamente si faltan)
   ```bash
   python hazte_con_todos.py
   ```

## 📁 Estructura del Proyecto

```
pokeras/
├── 📄 main.py                    # programa principal de predicción de batallas
├── 🧠 gimnasio_pokemon.py        # entrenamiento de red neuronal
├── 📥 hazte_con_todos.py         # obtención de datos desde la API
├── 🎨 image_diffusion.py         # generación de imágenes pokemon
├── 📋 requirements.txt           # dependencias de python
├── 📖 README.md                  
├── 🚫 .gitignore                 
├── 📁 data/                      # conjuntos de datos
│   ├── all_pokemon.csv
│   └── 1_gen_pokemon.csv
├── 📁 models/                    # modelos entrenados
│   ├── pokemon_battle_model_1_gen.keras
│   └── pokemon_battle_model_all_gen.keras
└── 📁 assets/                    # otros recursos
    └── whos_that_pokemon.png
```

##  Uso

### Predicción de Batallas

**Entrenar un nuevo modelo:**
```bash
python gimnasio_pokemon.py
```

**Ejecutar predicciones de batallas:**
```bash
python main.py
```

**Ejemplo de batalla:**
```
Pokemon A ("r" para aleatorio): charmander
Pokemon B ("r" para aleatorio): pikachu
pikachu gana (67.68% de probabilidad)
```

### Generación de Imágenes Pokemon

**Lanzar el generador de imágenes:**
```bash
python image_diffusion.py
```

**Características:**
- Ingresa una descripción de tu Pokemon deseado
- Haz clic en "GENERAR" para crear la imagen
- Las imágenes se guardan automáticamente como `pokemon_generated_[descripcion].png`

### Gestión de Datos

**Descargar datos de Pokemon:**
```bash
python hazte_con_todos.py
```

**Generaciones disponibles:**
- 1-9: Generaciones individuales
- 0: Todas las generaciones

## Detalles Técnicos

### Arquitectura de red neuronal
- **Entrada**: Stats de Pokemon + codificación de tipo (one-hot)
- **Arquitectura**: Capas densas (128 → 64 → 32 → 1)
- **Activación**: ReLU (oculta), Sigmoid (salida)
- **Pérdida**: Entropía cruzada binaria
- **Optimizador**: Adam (lr=1e-3)

### Entrenamiento de Modelo
- **Épocas**: 10 (configurable en `gimnasio_pokemon.py`)
- **División Entrenamiento/Validación**: 80/20
- **Tamaño de Lote**: Por defecto (32)

### Fórmula de Cálculo de Daño
```python
damage = (((2 * level / 5 + 2) * power * attack / defense) / 50 + 2) * modifier * random_factor
```
Donde:
- `modifier = type_effectiveness * STAB`
- `random_factor = uniform(0.85, 1.0)`
- valores de ejemplo para `power` y `level`

### Generación de Imágenes
- **Modelo**: `lambdalabs/sd-pokemon-diffusers`
- **Framework**: Hugging Face Diffusers

## FAQ

**Para entrenamiento más rápido:**
- Usar aceleración GPU
- Reducir el tamaño del dataset para pruebas
- Disminuir el número de épocas

**Para mejor generación de imágenes:**
- Usar prompts descriptivos
- Experimentar con diferentes tipos de pokemon


---
 **¡UNA AVENTURA TE ESPERA!**
