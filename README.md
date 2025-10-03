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
