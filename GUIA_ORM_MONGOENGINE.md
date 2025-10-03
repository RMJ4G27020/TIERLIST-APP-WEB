# IMPLEMENTACIÓN DE ORM CON MONGOENGINE - GUÍA COMPLETA
# =============================================================================

## 📋 RESUMEN DE LOS 3 PUNTOS ESENCIALES

### 1. 🔌 CONEXIÓN A LA BASE DE DATOS

**¿Qué necesitas instalar?**
```bash
pip install mongoengine
pip install pymongo
pip install flask (si usas Flask)
```

**Código de conexión:**
```python
from mongoengine import connect

# Conexión básica
connect('nombre_de_tu_bd')

# Conexión con parámetros específicos
connect('tierlist_db', host='127.0.0.1', port=27017)

# Conexión con autenticación
connect('tierlist_db', 
        username='usuario', 
        password='contraseña', 
        authentication_source='admin')
```

### 2. 📝 DECLARACIÓN DE CLASES (REPRESENTAN TABLAS)

**Clases Document = Tablas en la base de datos**
```python
from mongoengine import Document, StringField, IntField

class Personaje(Document):
    # Atributos = Columnas de la tabla
    nombre = StringField(required=True, max_length=100)
    juego = StringField(required=True, max_length=100)
    tier = StringField(choices=['S', 'A', 'B', 'C', 'D'])
    puntuacion = IntField(min_value=0, max_value=100)
    
    # Configuración de la colección
    meta = {
        'collection': 'personajes'  # Nombre de la tabla
    }
```

**Tipos de campos disponibles:**
- `StringField`: Texto
- `IntField`: Números enteros
- `FloatField`: Números decimales
- `BooleanField`: Verdadero/Falso
- `DateTimeField`: Fechas y horas
- `ListField`: Listas/Arrays
- `ReferenceField`: Referencias a otros documentos

### 3. 🔍 CONSULTAS A LA BASE DE DATOS USANDO EL ORM

**CREATE - Crear registros:**
```python
# Crear nuevo personaje
personaje = Personaje(
    nombre="Mario",
    juego="Super Mario Bros",
    tier="S",
    puntuacion=95
)
personaje.save()  # Guardar en la BD
```

**READ - Leer/Consultar:**
```python
# Obtener todos
todos = Personaje.objects.all()

# Filtrar por campo
tier_s = Personaje.objects(tier="S")

# Buscar uno específico
mario = Personaje.objects(nombre="Mario").first()

# Filtros avanzados
alta_puntuacion = Personaje.objects(puntuacion__gte=90)  # >= 90

# Ordenar
ranking = Personaje.objects.order_by('-puntuacion')  # Descendente

# Contar
total = Personaje.objects.count()
```

**UPDATE - Actualizar:**
```python
# Actualizar un registro
personaje = Personaje.objects(nombre="Mario").first()
personaje.puntuacion = 100
personaje.save()

# Actualización masiva
Personaje.objects(tier="B").update(set__puntuacion=70)
```

**DELETE - Eliminar:**
```python
# Eliminar un registro
personaje = Personaje.objects(nombre="Mario").first()
personaje.delete()

# Eliminar múltiples
Personaje.objects(tier="D").delete()
```

## 🎮 EJEMPLO ESPECÍFICO PARA TIERLIST

### Modelo de Personaje
```python
class Personaje(Document):
    nombre = StringField(required=True, unique=True)
    juego = StringField(required=True)
    tier = StringField(choices=['S', 'A', 'B', 'C', 'D'])
    puntuacion = IntField(min_value=0, max_value=100)
    habilidades = ListField(StringField())
    fecha_creacion = DateTimeField(default=datetime.utcnow)
```

### Modelo de Arma
```python
class Arma(Document):
    nombre = StringField(required=True, unique=True)
    tipo = StringField(choices=['Espada', 'Arco', 'Magia', 'Pistola'])
    tier = StringField(choices=['S', 'A', 'B', 'C', 'D'])
    daño = IntField(min_value=1, max_value=1000)
    rareza = StringField(choices=['Común', 'Raro', 'Épico', 'Legendario'])
```

### Operaciones Típicas para Tierlist
```python
# Crear personaje
mario = Personaje(
    nombre="Mario",
    juego="Super Mario Bros",
    tier="S",
    puntuacion=95,
    habilidades=["Salto", "Fuego", "Invencibilidad"]
)
mario.save()

# Obtener ranking por tier
tier_s = Personaje.objects(tier="S").order_by('-puntuacion')

# Buscar por juego
personajes_mario = Personaje.objects(juego__icontains="Mario")

# Actualizar tier de un personaje
sonic = Personaje.objects(nombre="Sonic").first()
sonic.tier = "S"
sonic.save()

# Obtener estadísticas
from mongoengine import Q

# Personajes con alta puntuación
elite = Personaje.objects(puntuacion__gte=90)

# Búsqueda en múltiples campos
busqueda = Personaje.objects(
    Q(nombre__icontains="Mario") | 
    Q(habilidades__in=["Fuego"])
)
```

## 🌐 INTEGRACIÓN CON FLASK

```python
from flask import Flask, request, jsonify
from mongoengine import connect

app = Flask(__name__)

# Conectar al iniciar la app
connect('tierlist_db')

@app.route('/personajes', methods=['POST'])
def crear_personaje():
    datos = request.json
    personaje = Personaje(**datos)
    personaje.save()
    return jsonify({'id': str(personaje.id)})

@app.route('/personajes', methods=['GET'])
def listar_personajes():
    tier = request.args.get('tier')
    if tier:
        personajes = Personaje.objects(tier=tier)
    else:
        personajes = Personaje.objects.all()
    
    return jsonify([{
        'nombre': p.nombre,
        'tier': p.tier,
        'puntuacion': p.puntuacion
    } for p in personajes])
```

## 🔧 CONFIGURACIÓN AVANZADA

### Múltiples Bases de Datos
```python
# Conectar a múltiples BDs
connect('usuarios_db', alias='usuarios')
connect('tierlist_db', alias='tierlist')

class Usuario(Document):
    nombre = StringField()
    meta = {'db_alias': 'usuarios'}

class Personaje(Document):
    nombre = StringField()
    meta = {'db_alias': 'tierlist'}
```

### Índices para Optimización
```python
class Personaje(Document):
    nombre = StringField()
    tier = StringField()
    
    meta = {
        'indexes': [
            'nombre',           # Índice simple
            ('tier', 'puntuacion'),  # Índice compuesto
            {'fields': ['nombre'], 'unique': True}  # Índice único
        ]
    }
```

## ✅ LISTA DE VERIFICACIÓN

**Antes de ejecutar:**
- [ ] MongoDB instalado y ejecutándose
- [ ] Python 3.7+ instalado
- [ ] Dependencias instaladas (`pip install mongoengine pymongo flask`)

**Archivos principales:**
- [ ] `requirements.txt` - Lista de dependencias
- [ ] `ejemplo_simple_orm.py` - Ejemplo básico de los 3 puntos
- [ ] `tierlist_orm_mongoengine.py` - Aplicación Flask completa

**Para probar:**
1. Ejecutar `python ejemplo_simple_orm.py` para ver los conceptos básicos
2. Ejecutar `python tierlist_orm_mongoengine.py` para la API completa
3. Usar herramientas como Postman para probar los endpoints REST

## 🚀 COMANDOS PARA EJECUTAR

```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar ejemplo simple
python ejemplo_simple_orm.py

# Ejecutar aplicación Flask
python tierlist_orm_mongoengine.py

# Probar API (en otra terminal)
curl -X POST http://127.0.0.1:5000/personajes \
  -H "Content-Type: application/json" \
  -d '{"nombre":"Link","juego":"Zelda","tier":"S","puntuacion":92}'
```