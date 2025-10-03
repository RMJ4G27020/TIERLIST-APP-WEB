# =============================================================================
# DEMO EN VIVO - ORM CON MONGOENGINE PARA TIERLIST (SIN SERVIDOR MONGODB)
# =============================================================================
# 
# Este ejemplo usa mongomock para simular MongoDB sin necesidad de instalación

import mongomock
from mongoengine import connect, Document, StringField, IntField, disconnect
from datetime import datetime

# =============================================================================
# 1. CONEXIÓN A LA BASE DE DATOS (USANDO MONGOMOCK)
# =============================================================================

def conectar_bd():
    """Punto esencial 1: Conexión a MongoDB (simulado)"""
    try:
        # Conectar usando mongomock (no necesita servidor MongoDB real)
        connect('tierlist_demo', 
                host='mongodb://localhost', 
                mongo_client_class=mongomock.MongoClient)
        print("✅ Conectado a MongoDB (simulado con mongomock)")
        return True
    except Exception as error:
        print(f"❌ Error de conexión: {error}")
        return False

# =============================================================================
# 2. DECLARACIÓN DE CLASES CON ATRIBUTOS (REPRESENTAN TABLAS EN BD)
# =============================================================================

class Personaje(Document):
    """
    Punto esencial 2: Clase que representa una 'tabla' en la base de datos
    Cada atributo es una 'columna' en términos de BD relacionales
    """
    # Atributos = Campos/Columnas de la base de datos
    nombre = StringField(required=True, max_length=100)  
    juego = StringField(required=True, max_length=100)   
    tier = StringField(required=True, choices=['S', 'A', 'B', 'C', 'D'])  
    puntuacion = IntField(min_value=0, max_value=100, default=50)  
    
    # Configuración de la colección en MongoDB
    meta = {
        'collection': 'personajes'  # Nombre de la colección
    }
    
    def __str__(self):
        return f"{self.nombre} ({self.juego}) - Tier {self.tier} [{self.puntuacion} pts]"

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
        return f"{self.nombre} ({self.tipo}) - Tier {self.tier} [{self.daño} daño]"

# =============================================================================
# 3. CONSULTAS A LA BASE DE DATOS USANDO EL ORM
# =============================================================================

def demo_crud_completo():
    """
    Punto esencial 3: Consultas a la BD usando el ORM
    Demuestra CREATE, READ, UPDATE, DELETE
    """
    
    print("\n🔥 DEMOSTRACIÓN COMPLETA - ORM MONGOENGINE")
    print("=" * 60)
    
    # ---------------------------------------------------------------------------
    # CREATE - Crear nuevos registros
    # ---------------------------------------------------------------------------
    print("\n1️⃣ CREATE - Creando personajes en la tierlist...")
    
    personajes_data = [
        {"nombre": "Mario", "juego": "Super Mario Bros", "tier": "S", "puntuacion": 95},
        {"nombre": "Link", "juego": "The Legend of Zelda", "tier": "S", "puntuacion": 92},
        {"nombre": "Sonic", "juego": "Sonic the Hedgehog", "tier": "A", "puntuacion": 85},
        {"nombre": "Pac-Man", "juego": "Pac-Man", "tier": "B", "puntuacion": 75},
        {"nombre": "Goomba", "juego": "Super Mario Bros", "tier": "D", "puntuacion": 15}
    ]
    
    for data in personajes_data:
        personaje = Personaje(**data)
        personaje.save()  # ORM guarda en la base de datos
        print(f"✅ Creado: {personaje}")
    
    # Crear algunas armas también
    armas_data = [
        {"nombre": "Espada Maestra", "tipo": "Espada", "tier": "S", "daño": 300},
        {"nombre": "Arco Élfico", "tipo": "Arco", "tier": "A", "daño": 250},
        {"nombre": "Pistola Básica", "tipo": "Pistola", "tier": "C", "daño": 100}
    ]
    
    print(f"\nCreando {len(armas_data)} armas...")
    for data in armas_data:
        arma = Arma(**data)
        arma.save()
        print(f"✅ Creado: {arma}")
    
    # ---------------------------------------------------------------------------
    # READ - Leer/Consultar registros
    # ---------------------------------------------------------------------------
    print("\n2️⃣ READ - Consultando la base de datos con ORM...")
    
    # Obtener todos los personajes
    todos_personajes = Personaje.objects.all()  # ORM query para obtener todos
    print(f"\n📊 Total personajes en la BD: {len(todos_personajes)}")
    for i, p in enumerate(todos_personajes, 1):
        print(f"   {i}. {p}")
    
    # Filtrar por tier específico
    print(f"\n🏆 PERSONAJES TIER S:")
    tier_s = Personaje.objects(tier="S")  # ORM query con filtro
    for p in tier_s:
        print(f"   ⭐ {p}")
    
    # Buscar por juego específico
    print(f"\n🎮 PERSONAJES DE SUPER MARIO BROS:")
    mario_chars = Personaje.objects(juego="Super Mario Bros")
    for p in mario_chars:
        print(f"   🍄 {p}")
    
    # Filtros avanzados con operadores
    print(f"\n🎯 PERSONAJES CON PUNTUACIÓN >= 85:")
    alta_puntuacion = Personaje.objects(puntuacion__gte=85)  # ORM query con operador >=
    for p in alta_puntuacion:
        print(f"   🔥 {p}")
    
    # Mostrar armas también
    print(f"\n⚔️ TODAS LAS ARMAS:")
    todas_armas = Arma.objects.all()
    for a in todas_armas:
        print(f"   🗡️ {a}")
    
    # ---------------------------------------------------------------------------
    # UPDATE - Actualizar registros existentes
    # ---------------------------------------------------------------------------
    print("\n3️⃣ UPDATE - Actualizando registros con ORM...")
    
    # Actualizar un personaje específico
    sonic = Personaje.objects(nombre="Sonic").first()
    if sonic:
        puntuacion_anterior = sonic.puntuacion
        sonic.puntuacion = 90  # Mejorar puntuación
        sonic.tier = "S"      # Subir de tier
        sonic.save()  # ORM guarda los cambios
        print(f"✅ Sonic actualizado: {puntuacion_anterior} → {sonic.puntuacion} pts, tier: {sonic.tier}")
    
    # Actualización masiva usando ORM
    resultado = Personaje.objects(tier="B").update(set__puntuacion=80)
    print(f"✅ Actualizados {resultado} personajes Tier B a 80 puntos")
    
    # ---------------------------------------------------------------------------
    # CONSULTAS AVANZADAS
    # ---------------------------------------------------------------------------
    print("\n4️⃣ CONSULTAS AVANZADAS CON ORM...")
    
    # Contar registros por categoría
    total_personajes = Personaje.objects.count()
    total_armas = Arma.objects.count()
    print(f"📊 Estadísticas totales:")
    print(f"   - Personajes: {total_personajes}")
    print(f"   - Armas: {total_armas}")
    
    # Ranking completo ordenado por puntuación
    print(f"\n🏅 RANKING COMPLETO (ordenado por puntuación):")
    ranking = Personaje.objects.order_by('-puntuacion')  # Orden descendente
    for i, p in enumerate(ranking, 1):
        emoji = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else "🏅"
        print(f"   {emoji} {i}. {p}")
    
    # Agrupar por tier
    print(f"\n📈 DISTRIBUCIÓN POR TIER:")
    for tier in ['S', 'A', 'B', 'C', 'D']:
        count = Personaje.objects(tier=tier).count()
        personajes_tier = Personaje.objects(tier=tier)
        if count > 0:
            print(f"   Tier {tier}: {count} personajes")
            for p in personajes_tier:
                print(f"      - {p.nombre} ({p.puntuacion} pts)")
    
    # ---------------------------------------------------------------------------
    # DELETE - Eliminar registros
    # ---------------------------------------------------------------------------
    print("\n5️⃣ DELETE - Eliminando registros con ORM...")
    
    # Eliminar personajes de tier D (los más débiles)
    eliminados = Personaje.objects(tier="D").count()
    if eliminados > 0:
        personajes_d = list(Personaje.objects(tier="D"))
        print(f"🗑️ Eliminando {eliminados} personaje(s) de Tier D:")
        for p in personajes_d:
            print(f"   ❌ Eliminando: {p}")
        Personaje.objects(tier="D").delete()  # ORM elimina múltiples registros
        print(f"✅ {eliminados} personaje(s) eliminado(s)")
    
    # Verificar estado final
    print(f"\n📊 ESTADO FINAL:")
    final_count = Personaje.objects.count()
    print(f"   - Personajes restantes: {final_count}")
    
    final_ranking = Personaje.objects.order_by('-puntuacion')
    print(f"   - Top 3 final:")
    for i, p in enumerate(final_ranking[:3], 1):
        print(f"     {i}. {p}")

def demo_casos_uso_tierlist():
    """Casos de uso específicos para una tierlist"""
    print("\n\n🎮 CASOS DE USO ESPECÍFICOS PARA TIERLIST")
    print("=" * 60)
    
    # Buscar el mejor personaje de un juego específico
    print("\n🔍 Mejor personaje de Zelda:")
    mejor_zelda = Personaje.objects(juego__icontains="Zelda").order_by('-puntuacion').first()
    if mejor_zelda:
        print(f"   👑 {mejor_zelda}")
    
    # Promedio de puntuación por tier
    print("\n📊 Análisis por tier:")
    for tier in ['S', 'A', 'B', 'C']:
        personajes_tier = Personaje.objects(tier=tier)
        if personajes_tier:
            puntuaciones = [p.puntuacion for p in personajes_tier]
            promedio = sum(puntuaciones) / len(puntuaciones)
            print(f"   Tier {tier}: {len(puntuaciones)} personajes, promedio {promedio:.1f} pts")
    
    # Comparar personajes de diferentes juegos
    print("\n⚡ Comparación entre universos:")
    mario_chars = Personaje.objects(juego__icontains="Mario")
    zelda_chars = Personaje.objects(juego__icontains="Zelda")
    
    if mario_chars and zelda_chars:
        mario_avg = sum(p.puntuacion for p in mario_chars) / len(mario_chars)
        zelda_avg = sum(p.puntuacion for p in zelda_chars) / len(zelda_chars)
        print(f"   🍄 Mario universe: {mario_avg:.1f} pts promedio")
        print(f"   🗡️ Zelda universe: {zelda_avg:.1f} pts promedio")
        
        ganador = "Mario" if mario_avg > zelda_avg else "Zelda"
        print(f"   🏆 Universo ganador: {ganador}")

# =============================================================================
# FUNCIÓN PRINCIPAL DE LA DEMO
# =============================================================================

def main():
    """Función principal que ejecuta toda la demostración"""
    
    print("🎮 DEMO COMPLETA - TIERLIST CON ORM MONGOENGINE")
    print("=" * 60)
    print("📝 Demostrando los 3 puntos esenciales del ORM:")
    print("   1. ✅ Conexión a la base de datos")
    print("   2. ✅ Clases con atributos (representan tablas)")
    print("   3. ✅ Consultas usando el ORM")
    print("=" * 60)
    
    # Paso 1: Conectar a la base de datos
    if not conectar_bd():
        print("❌ No se pudo establecer conexión a la base de datos")
        return
    
    try:
        # Limpiar datos previos para la demo
        print("\n🧹 Limpiando datos previos...")
        Personaje.objects.delete()
        Arma.objects.delete()
        print("✅ Base de datos limpia y lista para la demo")
        
        # Ejecutar demostración completa
        demo_crud_completo()
        demo_casos_uso_tierlist()
        
        print("\n" + "=" * 60)
        print("🎉 DEMO COMPLETADA EXITOSAMENTE")
        print("\n📋 RESUMEN DE LO DEMOSTRADO:")
        print("✅ 1. Conexión a MongoDB usando connect() con mongomock")
        print("✅ 2. Clases Document con StringField, IntField y validaciones")
        print("✅ 3. Operaciones CRUD completas:")
        print("     - CREATE: .save()")
        print("     - READ: .objects.all(), .filter(), .first()")
        print("     - UPDATE: modificar atributos + .save()")
        print("     - DELETE: .delete()")
        print("✅ 4. Consultas avanzadas: filtros, ordenamiento, conteos")
        print("✅ 5. Casos de uso específicos para tierlist")
        
        print("\n💡 PRÓXIMOS PASOS:")
        print("   - Instala MongoDB para usar con datos reales")
        print("   - Ejecuta tierlist_orm_mongoengine.py para la API Flask")
        print("   - Personaliza los modelos según tus necesidades")
        
    except Exception as e:
        print(f"\n❌ Error durante la ejecución: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Limpiar conexión
        try:
            disconnect()
            print("\n🔌 Desconectado de la base de datos")
        except:
            pass

if __name__ == "__main__":
    main()