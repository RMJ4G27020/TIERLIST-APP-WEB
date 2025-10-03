# 📝 Documentación Técnica Completa: Tierlist Flask + MongoEngine

---

## Índice
1. Descripción General
2. Estructura de Archivos
3. Funcionamiento del Backend (API)
4. Funcionamiento del Frontend (Web)
5. Instalación y Ejecución
6. Detalles de Persistencia de Datos
7. Dependencias
8. Archivos Incluidos

---

## 1. Descripción General

Sistema completo de Tierlist para personajes y armas, desarrollado en Python usando Flask (frontend y backend) y MongoEngine (ORM para MongoDB). Permite CRUD, ranking, búsqueda avanzada y visualización web.

---

## 2. Estructura de Archivos

```
├── api_flask_demo.py                # Backend API Flask + MongoEngine
├── demo_final_completa.py           # Demo final completa (alternativa)
├── ejemplo_demo_orm.py              # Ejemplo de uso ORM
├── ejemplo_simple_orm.py            # Ejemplo simple ORM
├── frontend/                        # Carpeta frontend Flask
│   ├── app.py                       # App principal frontend Flask
│   ├── static/                      # Archivos estáticos (CSS/JS)
│   │   ├── css/
│   │   │   └── tierlist.css         # Estilos personalizados
│   │   └── js/
│   │       └── tierlist.js          # Funcionalidad JS
│   └── templates/                   # Templates Jinja2
│       ├── base.html                # Template base
│       ├── index.html               # Dashboard principal
│       ├── buscar.html              # Búsqueda avanzada
│       ├── ranking.html             # Ranking por tiers
│       ├── personajes/
│       │   ├── crear.html           # Crear personaje
│       │   ├── editar.html          # Editar personaje
│       │   └── listar.html          # Listar personajes
│       └── armas/
│           ├── crear.html           # Crear arma
│           └── listar.html          # Listar armas
├── GUIA_ORM_MONGOENGINE.md          # Guía técnica ORM
├── INSTALAR_MONGODB.md              # Guía instalación MongoDB
├── instalar_dependencias.ps1        # Script instalación dependencias
├── probar_api.ps1                   # Script para probar API
├── requirements.txt                 # Requisitos Python
├── tierlist_orm_mongoengine.py      # ORM principal tierlist
└── .venv/                           # Entorno virtual Python
```

---

## 3. Funcionamiento del Backend (API)

- **Archivo principal:** `api_flask_demo.py`
- **Framework:** Flask + MongoEngine
- **Endpoints REST:**
  - `/personajes` (GET, POST)
  - `/personajes/<nombre>` (GET, PUT, DELETE)
  - `/armas` (GET, POST)
  - `/ranking` (GET)
  - `/buscar` (GET)
  - `/stats` (GET)
  - `/demo-data` (POST) - Crea datos de ejemplo
- **Base de datos:**
  - Por defecto usa `mongomock` (en memoria)
  - Si detecta MongoDB real, usa `tierlist_db` en disco
- **Modelo:**
  - Personaje: nombre, juego, tier, descripción, etc.
  - Arma: nombre, tipo, rareza, daño, etc.

---

## 4. Funcionamiento del Frontend (Web)

- **Archivo principal:** `frontend/app.py`
- **Framework:** Flask + Jinja2 + WTForms
- **Templates:**
  - `base.html`: Layout base, navbar, footer
  - `index.html`: Dashboard con estadísticas y ranking
  - `personajes/listar.html`: Listado y filtros de personajes
  - `personajes/crear.html`: Formulario crear personaje
  - `personajes/editar.html`: Formulario editar personaje
  - `armas/listar.html`: Listado y filtros de armas
  - `armas/crear.html`: Formulario crear arma
  - `ranking.html`: Visualización de ranking por tiers
  - `buscar.html`: Búsqueda avanzada
- **Estáticos:**
  - `static/css/tierlist.css`: Estilos personalizados
  - `static/js/tierlist.js`: Funcionalidad JS (API, formularios, ranking)
- **Comunicación:**
  - TierlistAPIService (requests) conecta con backend REST
  - CRUD completo, filtros, ranking, búsqueda

---

## 5. Instalación y Ejecución

### 1. Instalar dependencias
```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Iniciar backend API
```powershell
python api_flask_demo.py
```

### 3. Iniciar frontend
```powershell
python frontend\app.py
```

### 4. Crear datos de ejemplo
Acceder a: `http://127.0.0.1:5000/demo-data`

---

## 6. Detalles de Persistencia de Datos

- **Por defecto:** mongomock (en memoria, datos se pierden al cerrar)
- **MongoDB real:** Instalar siguiendo `INSTALAR_MONGODB.md`
  - Datos persistentes en `C:\Program Files\MongoDB\Server\8.0\data\db\tierlist_db`
- **Atlas:** Usar cadena de conexión cloud (ver guía)

---

## 7. Dependencias

- Flask
- Flask-WTF
- WTForms
- MongoEngine
- PyMongo
- Requests
- Bootstrap (via CDN en templates)

---

## 7.1. Explicación Detallada de Librerías MongoDB

### 🗄️ **PyMongo**
- **Descripción:** Driver oficial de Python para MongoDB
- **Función:** Proporciona la conexión de bajo nivel con la base de datos MongoDB
- **Uso en el proyecto:** 
  - Maneja la comunicación directa con el servidor MongoDB
  - Ejecuta operaciones CRUD a nivel de colecciones
  - Gestiona conexiones, transacciones y operaciones bulk
- **Instalación:** `pip install pymongo`
- **Versión utilizada:** 4.5.0+
- **Ejemplo de uso directo:**
  ```python
  from pymongo import MongoClient
  client = MongoClient('localhost', 27017)
  db = client['tierlist_db']
  collection = db['personajes']
  ```

### 🔧 **MongoEngine**
- **Descripción:** ODM (Object-Document Mapper) para MongoDB en Python
- **Función:** Permite trabajar con MongoDB usando clases de Python (similar a SQLAlchemy para SQL)
- **Uso en el proyecto:**
  - Define modelos de datos como clases Python (`Personaje`, `Arma`)
  - Proporciona validación automática de datos
  - Ofrece API de alto nivel para consultas (similar a Django ORM)
  - Maneja relaciones entre documentos
- **Instalación:** `pip install mongoengine`
- **Versión utilizada:** 0.27.0+
- **Ejemplo en el proyecto:**
  ```python
  from mongoengine import Document, StringField, IntField
  
  class Personaje(Document):
      nombre = StringField(required=True, unique=True)
      tier = StringField(choices=['S', 'A', 'B', 'C', 'D'])
      puntuacion = IntField(min_value=0, max_value=100)
  ```

### 🧪 **mongomock**
- **Descripción:** Implementación simulada de MongoDB para pruebas
- **Función:** Simula una base de datos MongoDB completamente en memoria RAM
- **Uso en el proyecto:**
  - Permite desarrollo sin instalar MongoDB Server
  - Base de datos temporal para testing
  - Los datos NO persisten al cerrar la aplicación
  - Útil para demos y desarrollo rápido
- **Instalación:** `pip install mongomock`
- **Versión utilizada:** 4.3.0+
- **Configuración en el proyecto:**
  ```python
  from mongoengine import connect
  import mongomock
  
  # Modo de desarrollo (en memoria)
  connect('tierlist_db', 
          host='mongodb://localhost',
          mongo_client_class=mongomock.MongoClient)
  ```

### 🔗 **Flask-MongoEngine** (Opcional)
- **Descripción:** Extensión que integra MongoEngine con Flask
- **Función:** Facilita la configuración y uso de MongoEngine en aplicaciones Flask
- **Uso potencial:**
  - Configuración simplificada desde `app.config`
  - Paginación automática
  - Integración con WTForms
- **Nota:** En este proyecto usamos MongoEngine directamente sin esta extensión

### 📊 **Comparación de Capas:**

```
┌─────────────────────────────────────────┐
│   Aplicación Flask (api_flask_demo.py)  │
├─────────────────────────────────────────┤
│   MongoEngine (ORM - Modelos Python)    │ ← Define: Personaje, Arma
├─────────────────────────────────────────┤
│   PyMongo (Driver de bajo nivel)        │ ← Conexión y operaciones
├─────────────────────────────────────────┤
│   MongoDB Server / mongomock            │ ← Base de datos
└─────────────────────────────────────────┘
```

### 🎯 **¿Por qué usamos estas librerías?**

1. **PyMongo:** Necesario para cualquier conexión a MongoDB desde Python
2. **MongoEngine:** Simplifica el código usando POO en lugar de diccionarios JSON
3. **mongomock:** Permite desarrollo sin instalación de MongoDB Server
4. **Combinación:** MongoEngine usa PyMongo internamente para la comunicación real

### 💡 **Flujo de Datos en el Proyecto:**

```python
# 1. Definir modelo con MongoEngine
class Personaje(Document):
    nombre = StringField(required=True)
    tier = StringField()

# 2. MongoEngine convierte a operaciones PyMongo
personaje = Personaje(nombre="Link", tier="S")
personaje.save()  # → PyMongo ejecuta insert_one()

# 3. PyMongo envía comando a MongoDB
# → MongoDB/mongomock almacena el documento

# 4. Recuperar datos
personajes = Personaje.objects(tier="S")  
# → MongoEngine → PyMongo → MongoDB → Resultado
```

### 📚 **Documentación Oficial:**

- **PyMongo:** https://pymongo.readthedocs.io/
- **MongoEngine:** http://mongoengine.org/
- **mongomock:** https://github.com/mongomock/mongomock
- **MongoDB:** https://docs.mongodb.com/

---

## 7.2. Consultas a la Base de Datos usando ORM MongoEngine

### 🔍 **Sintaxis Básica de Consultas**

MongoEngine proporciona una API poderosa y expresiva para realizar consultas a MongoDB usando Python:

#### **1. Obtener Todos los Documentos**
```python
# Obtener todos los personajes
todos = Personaje.objects()
# Equivalente PyMongo: db.personaje.find()

# Obtener todas las armas
armas = Arma.objects()
```

#### **2. Filtrar por Campo Exacto**
```python
# Personajes de tier S
tier_s = Personaje.objects(tier='S')
# Equivalente PyMongo: db.personaje.find({'tier': 'S'})

# Armas de tipo "Espada"
espadas = Arma.objects(tipo='Espada')

# Múltiples filtros (AND)
personajes_zelda_s = Personaje.objects(juego='Zelda', tier='S')
```

#### **3. Obtener Un Solo Documento**
```python
# Obtener el primer resultado
link = Personaje.objects(nombre='Link').first()
# Retorna None si no existe

# Obtener o lanzar excepción
link = Personaje.objects(nombre='Link').get()
# Lanza DoesNotExist si no encuentra

# Obtener por ID
personaje = Personaje.objects(id=objeto_id).first()
```

#### **4. Operadores de Comparación**
```python
# Mayor que (gt), Mayor o igual (gte)
personajes_fuertes = Personaje.objects(puntuacion__gt=80)
personajes_top = Personaje.objects(puntuacion__gte=90)

# Menor que (lt), Menor o igual (lte)
personajes_debiles = Personaje.objects(puntuacion__lt=50)
armas_basicas = Arma.objects(danio__lte=30)

# No igual (ne)
no_tier_s = Personaje.objects(tier__ne='S')
```

#### **5. Búsquedas de Texto**
```python
# Contiene (case-sensitive)
personajes_link = Personaje.objects(nombre__contains='Link')

# Contiene (case-insensitive)
personajes = Personaje.objects(nombre__icontains='link')

# Comienza con
personajes_l = Personaje.objects(nombre__startswith='L')

# Termina con
personajes_terminan_o = Personaje.objects(nombre__endswith='o')

# Expresiones regulares
import re
personajes = Personaje.objects(nombre__iregex=r'^link.*', 
                                nombre__iregex=re.IGNORECASE)
```

#### **6. Operador IN**
```python
# En lista de valores
tiers_altos = Personaje.objects(tier__in=['S', 'A'])
# Equivalente PyMongo: db.personaje.find({'tier': {'$in': ['S', 'A']}})

tipos_permitidos = Arma.objects(tipo__in=['Espada', 'Arco'])
```

#### **7. Operadores Lógicos (OR, NOT)**
```python
from mongoengine import Q

# OR - Al menos una condición debe cumplirse
personajes = Personaje.objects(Q(tier='S') | Q(tier='A'))
# Tiers S o A

# AND explícito (aunque se puede usar comas)
personajes = Personaje.objects(Q(tier='S') & Q(juego='Zelda'))

# NOT - Negación
no_tier_d = Personaje.objects(Q(tier__ne='D'))

# Combinaciones complejas
query = Personaje.objects(
    (Q(tier='S') | Q(tier='A')) & 
    Q(juego='Zelda')
)
```

#### **8. Ordenamiento**
```python
# Orden ascendente
personajes_asc = Personaje.objects().order_by('nombre')
# Equivalente PyMongo: db.personaje.find().sort('nombre', 1)

# Orden descendente
personajes_desc = Personaje.objects().order_by('-puntuacion')
# El signo '-' indica descendente

# Múltiples criterios
personajes = Personaje.objects().order_by('tier', '-puntuacion')
# Primero por tier (asc), luego por puntuación (desc)
```

#### **9. Limitación y Paginación**
```python
# Limitar resultados
top_10 = Personaje.objects().order_by('-puntuacion').limit(10)
# Equivalente PyMongo: db.personaje.find().sort('puntuacion', -1).limit(10)

# Saltar registros (skip)
segunda_pagina = Personaje.objects().skip(10).limit(10)

# Slicing de Python
primeros_5 = Personaje.objects()[:5]
del_5_al_10 = Personaje.objects()[5:10]
```

#### **10. Contar Documentos**
```python
# Contar todos
total = Personaje.objects().count()
# Equivalente PyMongo: db.personaje.count_documents({})

# Contar con filtro
tier_s_count = Personaje.objects(tier='S').count()
```

#### **11. Verificar Existencia**
```python
# Verificar si existe al menos uno
existe = Personaje.objects(nombre='Link').count() > 0

# Alternativa más eficiente
existe = Personaje.objects(nombre='Link').first() is not None
```

#### **12. Seleccionar Solo Algunos Campos**
```python
# Solo nombre y tier (proyección)
personajes = Personaje.objects().only('nombre', 'tier')
# Reduce uso de memoria y red

# Excluir campos específicos
personajes = Personaje.objects().exclude('descripcion')
```

#### **13. Consultas en Listas Embebidas**
```python
# Si Personaje tiene lista de habilidades
class Personaje(Document):
    nombre = StringField()
    habilidades = ListField(StringField())

# Buscar en lista
con_habilidad = Personaje.objects(habilidades__in=['Volar'])

# Tamaño de lista
con_3_habilidades = Personaje.objects(habilidades__size=3)
```

#### **14. Agregaciones**
```python
from mongoengine import aggregation

# Pipeline de agregación
pipeline = [
    {'$group': {
        '_id': '$tier',
        'count': {'$sum': 1},
        'avg_puntuacion': {'$avg': '$puntuacion'}
    }},
    {'$sort': {'_id': 1}}
]

resultados = Personaje.objects().aggregate(pipeline)
# Retorna cursor de MongoDB con resultados agregados
```

#### **15. Actualización de Documentos**
```python
# Actualizar un documento
link = Personaje.objects(nombre='Link').first()
link.puntuacion = 95
link.save()

# Actualización atómica (sin recuperar el documento)
Personaje.objects(nombre='Link').update(set__puntuacion=95)
# Equivalente PyMongo: db.personaje.update_one({'nombre': 'Link'}, 
#                                                {'$set': {'puntuacion': 95}})

# Incrementar valor
Personaje.objects(nombre='Link').update(inc__puntuacion=5)

# Actualizar múltiples documentos
Personaje.objects(tier='D').update(set__tier='C')
```

#### **16. Eliminación de Documentos**
```python
# Eliminar un documento
link = Personaje.objects(nombre='Link').first()
link.delete()

# Eliminar múltiples documentos
Personaje.objects(tier='D').delete()

# Eliminar todos (¡CUIDADO!)
Personaje.objects().delete()
```

### 💡 **Ejemplos Prácticos del Proyecto**

#### **Obtener Ranking Completo**
```python
def obtener_ranking():
    """Obtiene ranking ordenado por tier y puntuación"""
    return Personaje.objects().order_by('tier', '-puntuacion')
```

#### **Búsqueda Avanzada**
```python
def buscar_personajes(termino, tier=None, juego=None):
    """Búsqueda con múltiples filtros"""
    query = Q(nombre__icontains=termino) | Q(descripcion__icontains=termino)
    
    if tier:
        query = query & Q(tier=tier)
    
    if juego:
        query = query & Q(juego=juego)
    
    return Personaje.objects(query)
```

#### **Estadísticas por Tier**
```python
def estadisticas_por_tier():
    """Obtiene conteo de personajes por tier"""
    pipeline = [
        {'$group': {
            '_id': '$tier',
            'count': {'$sum': 1}
        }},
        {'$sort': {'_id': 1}}
    ]
    return list(Personaje.objects().aggregate(pipeline))
```

#### **Top 5 Personajes**
```python
def top_5_personajes():
    """Obtiene los 5 mejores personajes"""
    return Personaje.objects().order_by('-puntuacion').limit(5)
```

### 🔗 **Comparación: MongoEngine vs PyMongo**

| **Operación** | **MongoEngine (ORM)** | **PyMongo (Driver)** |
|--------------|----------------------|---------------------|
| Todos los docs | `Personaje.objects()` | `db.personaje.find()` |
| Filtro | `Personaje.objects(tier='S')` | `db.personaje.find({'tier': 'S'})` |
| Ordenar | `.order_by('-puntuacion')` | `.sort('puntuacion', -1)` |
| Limitar | `.limit(10)` | `.limit(10)` |
| Contar | `.count()` | `.count_documents({})` |
| Actualizar | `.update(set__tier='A')` | `.update_one({}, {'$set': {'tier': 'A'}})` |
| Eliminar | `.delete()` | `.delete_many({})` |

### 📌 **Ventajas del ORM MongoEngine:**

✅ **Sintaxis Pythonic**: Más legible y natural para Python  
✅ **Validación automática**: Valida tipos y restricciones  
✅ **Type hints**: Mejor autocompletado en IDEs  
✅ **Menos código**: Operaciones complejas en menos líneas  
✅ **Mantenibilidad**: Cambios en esquema centralizados en modelos  

### 🎯 **Uso en el Proyecto:**

Todos estos métodos de consulta se usan en `api_flask_demo.py`:
- **GET /personajes**: `Personaje.objects()`
- **GET /personajes/<nombre>**: `Personaje.objects(nombre=nombre).first()`
- **GET /ranking**: `Personaje.objects().order_by('tier', '-puntuacion')`
- **GET /buscar**: `Q(nombre__icontains=termino) | Q(descripcion__icontains=termino)`
- **GET /stats**: Agregaciones con `aggregate()`

---

## 8. Archivos Incluidos

**Backend:**
- `api_flask_demo.py`
- `demo_final_completa.py`
- `ejemplo_demo_orm.py`
- `ejemplo_simple_orm.py`
- `tierlist_orm_mongoengine.py`

**Frontend:**
- `frontend/app.py`
- `frontend/static/css/tierlist.css`
- `frontend/static/js/tierlist.js`
- `frontend/templates/base.html`
- `frontend/templates/index.html`
- `frontend/templates/buscar.html`
- `frontend/templates/ranking.html`
- `frontend/templates/personajes/crear.html`
- `frontend/templates/personajes/editar.html`
- `frontend/templates/personajes/listar.html`
- `frontend/templates/armas/crear.html`
- `frontend/templates/armas/listar.html`

**Documentación y scripts:**
- `GUIA_ORM_MONGOENGINE.md`
- `INSTALAR_MONGODB.md`
- `instalar_dependencias.ps1`
- `probar_api.ps1`
- `requirements.txt`

**Entorno virtual:**
- `.venv/`

---

## 📢 Notas Finales
- El sistema está listo para desarrollo, pruebas y despliegue local.
- Para persistencia real, instala MongoDB siguiendo la guía incluida.
- Todos los archivos y rutas están documentados y presentes en el proyecto.
POR

---

**Autor:**
JOSE GPE RICO MORENO 
Octubre 2025
