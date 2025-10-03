# =============================================================================
# EJEMPLO SIMPLE - ORM CON MONGOENGINE PARA TIERLIST
# =============================================================================
# 
# Este es un ejemplo simplificado que muestra EXACTAMENTE los 3 puntos esenciales:
# 1. Conexión a la base de datos
# 2. Declaración de clases con atributos 
# 3. Consultas usando el ORM

from mongoengine import connect, Document, StringField, IntField
from datetime import datetime

# =============================================================================
# 1. CONEXIÓN A LA BASE DE DATOS
# =============================================================================

def conectar_bd():
    """Punto esencial 1: Conexión a MongoDB"""
    try:
        # Conectar a MongoDB local en el puerto por defecto
        connect('tierlist_simple')
        print("✅ Conectado a MongoDB")
        return True
    except Exception as error:
        print(f"❌ Error de conexión: {error}")
        return False

# =============================================================================
# 2. DECLARACIÓN DE CLASE CON ATRIBUTOS (REPRESENTA TABLA EN BD)
# =============================================================================

class Personaje(Document):
    """
    Punto esencial 2: Clase que representa una 'tabla' en la base de datos
    Cada atributo es una 'columna' en términos de BD relacionales
    """
    # Atributos = Campos/Columnas de la base de datos
    nombre = StringField(required=True, max_length=100)  # Campo de texto obligatorio
    juego = StringField(required=True, max_length=100)   # Campo de texto obligatorio  
    tier = StringField(required=True, choices=['S', 'A', 'B', 'C', 'D'])  # Campo con opciones limitadas
    puntuacion = IntField(min_value=0, max_value=100, default=50)  # Campo numérico con validación
    
    # Configuración de la colección en MongoDB
    meta = {
        'collection': 'personajes'  # Nombre de la colección (equivale a nombre de tabla)
    }
    
    def __str__(self):
        return f"{self.nombre} - Tier {self.tier}"

class Arma(Document):
    """Clase adicional para armas en la tierlist"""
    nombre = StringField(required=True, max_length=100)
    tipo = StringField(required=True, choices=['Espada', 'Arco', 'Magia', 'Pistola'])
    tier = StringField(required=True, choices=['S', 'A', 'B', 'C', 'D'])
    daño = IntField(min_value=1, max_value=1000)
    
    meta = {
        'collection': 'armas'
    }
    
    def __str__(self):
        return f"{self.nombre} ({self.tipo}) - Tier {self.tier}"

# =============================================================================
# 3. CONSULTAS A LA BASE DE DATOS USANDO EL ORM
# =============================================================================

def operaciones_crud():
    """
    Punto esencial 3: Consultas a la BD usando el ORM
    Demuestra CREATE, READ, UPDATE, DELETE
    """
    
    print("\n🔥 OPERACIONES CRUD CON ORM MONGOENGINE")
    print("=" * 50)
    
    # ---------------------------------------------------------------------------
    # CREATE - Crear nuevos registros
    # ---------------------------------------------------------------------------
    print("\n1️⃣ CREATE - Creando personajes...")
    
    # Crear personajes usando el ORM
    mario = Personaje(
        nombre="Mario",
        juego="Super Mario Bros", 
        tier="S",
        puntuacion=95
    )
    mario.save()  # ORM guarda en la base de datos
    print(f"✅ Creado: {mario}")
    
    sonic = Personaje(
        nombre="Sonic",
        juego="Sonic the Hedgehog",
        tier="A", 
        puntuacion=85
    )
    sonic.save()
    print(f"✅ Creado: {sonic}")
    
    # Crear arma
    espada_maestra = Arma(
        nombre="Espada Maestra",
        tipo="Espada",
        tier="S",
        daño=300
    )
    espada_maestra.save()
    print(f"✅ Creado: {espada_maestra}")
    
    # ---------------------------------------------------------------------------
    # READ - Leer/Consultar registros
    # ---------------------------------------------------------------------------
    print("\n2️⃣ READ - Consultando la base de datos...")
    
    # Obtener todos los personajes
    todos_personajes = Personaje.objects.all()  # ORM query para obtener todos
    print(f"📊 Total personajes: {len(todos_personajes)}")
    for p in todos_personajes:
        print(f"   - {p}")
    
    # Filtrar por tier específico
    tier_s = Personaje.objects(tier="S")  # ORM query con filtro
    print(f"🏆 Personajes Tier S: {len(tier_s)}")
    for p in tier_s:
        print(f"   - {p}")
    
    # Buscar por nombre específico
    mario_encontrado = Personaje.objects(nombre="Mario").first()  # ORM query para uno específico
    if mario_encontrado:
        print(f"🔍 Encontrado por nombre: {mario_encontrado}")
    
    # Filtros avanzados
    alta_puntuacion = Personaje.objects(puntuacion__gte=90)  # ORM query con operador >=
    print(f"🎯 Personajes con puntuación >= 90: {len(alta_puntuacion)}")
    
    # ---------------------------------------------------------------------------
    # UPDATE - Actualizar registros existentes
    # ---------------------------------------------------------------------------
    print("\n3️⃣ UPDATE - Actualizando registros...")
    
    # Actualizar un personaje específico
    sonic_actualizar = Personaje.objects(nombre="Sonic").first()
    if sonic_actualizar:
        sonic_actualizar.puntuacion = 90  # Cambiar atributo
        sonic_actualizar.save()  # ORM guarda los cambios
        print(f"✅ Actualizado: {sonic_actualizar}")
    
    # Actualización masiva usando ORM
    Personaje.objects(tier="A").update(set__puntuacion=88)  # Actualizar múltiples registros
    print("✅ Actualizados todos los personajes Tier A")
    
    # ---------------------------------------------------------------------------
    # DELETE - Eliminar registros
    # ---------------------------------------------------------------------------
    print("\n4️⃣ DELETE - Eliminando registros...")
    
    # Crear un personaje temporal para eliminar
    temporal = Personaje(nombre="Temporal", juego="Test", tier="D", puntuacion=10)
    temporal.save()
    print(f"✅ Creado temporal: {temporal}")
    
    # Eliminar por ID usando ORM
    temporal.delete()  # ORM elimina el registro
    print("🗑️ Personaje temporal eliminado")
    
    # Eliminar múltiples registros con filtro
    # Personaje.objects(tier="D").delete()  # Eliminaría todos los Tier D
    
    # ---------------------------------------------------------------------------
    # CONSULTAS AVANZADAS
    # ---------------------------------------------------------------------------
    print("\n5️⃣ CONSULTAS AVANZADAS...")
    
    # Contar registros
    total = Personaje.objects.count()
    print(f"📊 Total personajes en BD: {total}")
    
    # Ordenar resultados
    por_puntuacion = Personaje.objects.order_by('-puntuacion')  # Orden descendente
    print("🏅 Ranking por puntuación:")
    for i, p in enumerate(por_puntuacion, 1):
        print(f"   {i}. {p.nombre}: {p.puntuacion} pts")
    
    # Obtener solo ciertos campos
    nombres_tiers = Personaje.objects.only('nombre', 'tier')
    print("📝 Solo nombres y tiers:")
    for p in nombres_tiers:
        print(f"   - {p.nombre}: Tier {p.tier}")

# =============================================================================
# EJEMPLO DE USO COMPLETO
# =============================================================================

def main():
    """Función principal que ejecuta todo el ejemplo"""
    
    print("🎮 TIERLIST ORM - EJEMPLO SIMPLE CON MONGOENGINE")
    print("=" * 60)
    
    # Paso 1: Conectar a la base de datos
    if not conectar_bd():
        print("❌ No se pudo conectar a MongoDB. Verifica que esté ejecutándose.")
        return
    
    # Limpiar datos previos para el ejemplo
    print("\n🧹 Limpiando datos previos...")
    Personaje.objects.delete()
    Arma.objects.delete()
    
    # Paso 2 y 3: Usar las clases y hacer consultas
    operaciones_crud()
    
    print("\n" + "=" * 60)
    print("✅ EJEMPLO COMPLETADO")
    print("\n📋 RESUMEN DE LOS 3 PUNTOS ESENCIALES:")
    print("1. ✅ Conexión a MongoDB usando connect('nombre_bd')")
    print("2. ✅ Clases Document con atributos (StringField, IntField, etc.)")
    print("3. ✅ Consultas ORM: .save(), .objects.all(), .filter(), .delete()")

if __name__ == "__main__":
    main()