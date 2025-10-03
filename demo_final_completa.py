# =============================================================================
# DEMO FINAL COMPLETA - ORM MONGOENGINE TIERLIST
# =============================================================================

import mongomock
from mongoengine import connect, Document, StringField, IntField, disconnect
import json

# Conectar usando mongomock
connect('tierlist_final_demo', 
        host='mongodb://localhost', 
        mongo_client_class=mongomock.MongoClient)

print("🎮 DEMO FINAL - TIERLIST CON ORM MONGOENGINE")
print("=" * 60)

# =============================================================================
# MODELOS ORM
# =============================================================================

class Personaje(Document):
    nombre = StringField(required=True, max_length=100, unique=True)
    juego = StringField(required=True, max_length=100)
    tier = StringField(required=True, choices=['S', 'A', 'B', 'C', 'D'])
    puntuacion = IntField(min_value=0, max_value=100, default=50)
    
    meta = {'collection': 'personajes'}
    
    def __str__(self):
        return f"{self.nombre} ({self.juego}) - Tier {self.tier} [{self.puntuacion} pts]"

class Arma(Document):
    nombre = StringField(required=True, max_length=100, unique=True)
    tipo = StringField(required=True, choices=['Espada', 'Arco', 'Magia', 'Pistola'])
    tier = StringField(required=True, choices=['S', 'A', 'B', 'C', 'D'])
    daño = IntField(min_value=1, max_value=1000)
    
    meta = {'collection': 'armas'}
    
    def __str__(self):
        return f"{self.nombre} ({self.tipo}) - Tier {self.tier} [{self.daño} daño]"

# =============================================================================
# DEMO COMPLETA DE LOS 3 PUNTOS ESENCIALES
# =============================================================================

def demo_tres_puntos_esenciales():
    print("\n📋 DEMOSTRANDO LOS 3 PUNTOS ESENCIALES DEL ORM:")
    print("=" * 60)
    
    # ---------------------------------------------------------------------------
    # PUNTO 1: CONEXIÓN A LA BASE DE DATOS ✅
    # ---------------------------------------------------------------------------
    print("\n1️⃣ CONEXIÓN A LA BASE DE DATOS")
    print("   ✅ Conectado usando: connect('tierlist_final_demo', mongo_client_class=mongomock.MongoClient)")
    print("   📊 Estado: CONECTADO")
    
    # ---------------------------------------------------------------------------
    # PUNTO 2: CLASES CON ATRIBUTOS (REPRESENTAN TABLAS) ✅
    # ---------------------------------------------------------------------------
    print("\n2️⃣ CLASES DOCUMENT CON ATRIBUTOS (REPRESENTAN TABLAS EN BD)")
    print("   📝 Clase Personaje:")
    print("      - nombre: StringField (texto requerido)")
    print("      - juego: StringField (texto requerido)")
    print("      - tier: StringField (opciones: S,A,B,C,D)")
    print("      - puntuacion: IntField (números 0-100)")
    print("   📝 Clase Arma:")
    print("      - nombre: StringField (texto requerido)")
    print("      - tipo: StringField (opciones: Espada,Arco,Magia,Pistola)")
    print("      - tier: StringField (opciones: S,A,B,C,D)")
    print("      - daño: IntField (números 1-1000)")
    
    # ---------------------------------------------------------------------------
    # PUNTO 3: CONSULTAS USANDO EL ORM ✅
    # ---------------------------------------------------------------------------
    print("\n3️⃣ CONSULTAS A LA BASE DE DATOS USANDO EL ORM")
    
    # Limpiar datos previos
    Personaje.objects.delete()
    Arma.objects.delete()
    
    # *** CREATE - CREAR REGISTROS ***
    print("\n   🔥 CREATE - Creando registros con ORM:")
    
    # Crear personajes usando .save()
    mario = Personaje(nombre="Mario", juego="Super Mario Bros", tier="S", puntuacion=95)
    mario.save()  # ⭐ ORM SAVE
    print(f"      ✅ {mario}")
    
    link = Personaje(nombre="Link", juego="The Legend of Zelda", tier="S", puntuacion=92)
    link.save()  # ⭐ ORM SAVE
    print(f"      ✅ {link}")
    
    sonic = Personaje(nombre="Sonic", juego="Sonic the Hedgehog", tier="A", puntuacion=88)
    sonic.save()  # ⭐ ORM SAVE
    print(f"      ✅ {sonic}")
    
    pikachu = Personaje(nombre="Pikachu", juego="Pokémon", tier="A", puntuacion=85)
    pikachu.save()  # ⭐ ORM SAVE
    print(f"      ✅ {pikachu}")
    
    # Crear armas
    espada_maestra = Arma(nombre="Espada Maestra", tipo="Espada", tier="S", daño=300)
    espada_maestra.save()  # ⭐ ORM SAVE
    print(f"      ✅ {espada_maestra}")
    
    arco_elfico = Arma(nombre="Arco Élfico", tipo="Arco", tier="A", daño=250)
    arco_elfico.save()  # ⭐ ORM SAVE
    print(f"      ✅ {arco_elfico}")
    
    # *** READ - LEER/CONSULTAR REGISTROS ***
    print("\n   🔍 READ - Consultando la base de datos con ORM:")
    
    # Obtener todos los personajes usando .objects.all()
    todos_personajes = Personaje.objects.all()  # ⭐ ORM QUERY
    print(f"      📊 Total personajes: {len(todos_personajes)}")
    for p in todos_personajes:
        print(f"         - {p}")
    
    # Filtrar por tier usando .objects(campo=valor)
    tier_s = Personaje.objects(tier="S")  # ⭐ ORM FILTER
    print(f"      🏆 Personajes Tier S ({len(tier_s)}):")
    for p in tier_s:
        print(f"         ⭐ {p}")
    
    # Buscar por nombre usando .objects(campo=valor).first()
    mario_encontrado = Personaje.objects(nombre="Mario").first()  # ⭐ ORM QUERY ESPECÍFICA
    print(f"      🔍 Búsqueda por nombre: {mario_encontrado}")
    
    # Filtros avanzados usando operadores
    alta_puntuacion = Personaje.objects(puntuacion__gte=90)  # ⭐ ORM QUERY CON OPERADOR >=
    print(f"      🎯 Personajes con puntuación >= 90 ({len(alta_puntuacion)}):")
    for p in alta_puntuacion:
        print(f"         🔥 {p}")
    
    # Ordenar usando .order_by()
    ranking = Personaje.objects.order_by('-puntuacion')  # ⭐ ORM ORDERING
    print(f"      🏅 Ranking por puntuación:")
    for i, p in enumerate(ranking, 1):
        emoji = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else "🏅"
        print(f"         {emoji} {i}. {p}")
    
    # *** UPDATE - ACTUALIZAR REGISTROS ***
    print("\n   ✏️ UPDATE - Actualizando registros con ORM:")
    
    # Actualizar un personaje específico
    sonic_actualizar = Personaje.objects(nombre="Sonic").first()
    if sonic_actualizar:
        puntuacion_anterior = sonic_actualizar.puntuacion
        sonic_actualizar.puntuacion = 95  # Modificar atributo
        sonic_actualizar.tier = "S"       # Modificar atributo
        sonic_actualizar.save()           # ⭐ ORM SAVE (ACTUALIZACIÓN)
        print(f"      ✅ Sonic actualizado: {puntuacion_anterior} → {sonic_actualizar.puntuacion} pts, Tier: {sonic_actualizar.tier}")
    
    # Actualización masiva usando .update()
    resultado = Personaje.objects(tier="A").update(set__puntuacion=87)  # ⭐ ORM BULK UPDATE
    print(f"      ✅ Actualizados {resultado} personajes Tier A a 87 puntos")
    
    # *** DELETE - ELIMINAR REGISTROS ***
    print("\n   🗑️ DELETE - Eliminando registros con ORM:")
    
    # Crear un personaje temporal para eliminar
    temporal = Personaje(nombre="Temporal", juego="Test", tier="D", puntuacion=10)
    temporal.save()
    print(f"      ➕ Creado temporal: {temporal}")
    
    # Eliminar usando .delete()
    temporal.delete()  # ⭐ ORM DELETE
    print(f"      ❌ Personaje temporal eliminado usando .delete()")
    
    # Contar para verificar
    total_final = Personaje.objects.count()  # ⭐ ORM COUNT
    print(f"      📊 Total personajes final: {total_final}")

def demo_casos_uso_tierlist():
    """Casos de uso específicos para tierlist"""
    print("\n\n🎮 CASOS DE USO ESPECÍFICOS PARA TIERLIST")
    print("=" * 60)
    
    # Mejores por categoría
    print("\n🏆 MEJORES POR CATEGORÍA:")
    mejor_general = Personaje.objects.order_by('-puntuacion').first()
    print(f"   👑 Mejor personaje general: {mejor_general}")
    
    mejor_zelda = Personaje.objects(juego__icontains="Zelda").order_by('-puntuacion').first()
    if mejor_zelda:
        print(f"   🗡️ Mejor de Zelda: {mejor_zelda}")
    
    mejor_mario = Personaje.objects(juego__icontains="Mario").order_by('-puntuacion').first()
    if mejor_mario:
        print(f"   🍄 Mejor de Mario: {mejor_mario}")
    
    # Estadísticas por tier
    print("\n📊 ANÁLISIS POR TIER:")
    for tier in ['S', 'A', 'B', 'C', 'D']:
        personajes_tier = Personaje.objects(tier=tier)
        if personajes_tier:
            puntuaciones = [p.puntuacion for p in personajes_tier]
            promedio = sum(puntuaciones) / len(puntuaciones)
            print(f"   Tier {tier}: {len(puntuaciones)} personajes, promedio {promedio:.1f} pts")
            for p in personajes_tier:
                print(f"      - {p.nombre}: {p.puntuacion} pts")
    
    # Comparación entre universos
    print("\n⚡ COMPARACIÓN ENTRE UNIVERSOS:")
    universos = {}
    for personaje in Personaje.objects():
        juego = personaje.juego
        if juego not in universos:
            universos[juego] = []
        universos[juego].append(personaje.puntuacion)
    
    for juego, puntuaciones in universos.items():
        promedio = sum(puntuaciones) / len(puntuaciones)
        print(f"   🎮 {juego}: {len(puntuaciones)} personajes, promedio {promedio:.1f} pts")
    
    # Distribución completa
    print("\n📈 RESUMEN FINAL:")
    total_personajes = Personaje.objects.count()
    total_armas = Arma.objects.count()
    print(f"   📊 Total en la base de datos:")
    print(f"      - Personajes: {total_personajes}")
    print(f"      - Armas: {total_armas}")
    
    print("\n   🏅 Top 3 Final:")
    top_3 = Personaje.objects.order_by('-puntuacion')[:3]
    for i, p in enumerate(top_3, 1):
        emoji = "🥇" if i == 1 else "🥈" if i == 2 else "🥉"
        print(f"      {emoji} {i}. {p}")

# =============================================================================
# PERSONALIZACIÓN DE MODELOS (EJEMPLO)
# =============================================================================

def demo_personalizacion_modelos():
    """Demostrar cómo personalizar los modelos según necesidades"""
    print("\n\n🔧 PERSONALIZACIÓN DE MODELOS SEGÚN TUS NECESIDADES")
    print("=" * 60)
    
    print("\n💡 EJEMPLOS DE PERSONALIZACIÓN:")
    
    print("\n1️⃣ Agregar más campos a Personaje:")
    print("""
class Personaje(Document):
    nombre = StringField(required=True, max_length=100, unique=True)
    juego = StringField(required=True, max_length=100)
    tier = StringField(required=True, choices=['S', 'A', 'B', 'C', 'D'])
    puntuacion = IntField(min_value=0, max_value=100, default=50)
    
    # ⭐ CAMPOS PERSONALIZADOS ADICIONALES:
    categoria = StringField(choices=['Protagonista', 'Antagonista', 'Soporte'])
    dificultad = StringField(choices=['Fácil', 'Medio', 'Difícil', 'Experto'])
    popularidad = IntField(min_value=0, max_value=10)
    año_debut = IntField(min_value=1970, max_value=2025)
    desarrollador = StringField(max_length=100)
    plataforma_original = StringField(max_length=50)
    habilidades_especiales = ListField(StringField(max_length=100))
    fecha_ultima_actualizacion = DateTimeField(default=datetime.utcnow)
    """)
    
    print("\n2️⃣ Crear modelo para diferentes tipos de contenido:")
    print("""
class PersonajeJuego(Document):
    # Para personajes de videojuegos
    pass

class PersonajeAnime(Document):
    # Para personajes de anime
    poder_nivel = IntField(min_value=1, max_value=9000)
    saga = StringField(max_length=100)
    transformaciones = ListField(StringField())
    
class PersonajePelicula(Document):
    # Para personajes de películas
    actor = StringField(max_length=100)
    franquicia = StringField(max_length=100)
    """)
    
    print("\n3️⃣ Validaciones personalizadas:")
    print("""
from mongoengine import ValidationError

class Personaje(Document):
    nombre = StringField(required=True, max_length=100, unique=True)
    puntuacion = IntField(min_value=0, max_value=100)
    tier = StringField(required=True, choices=['S', 'A', 'B', 'C', 'D'])
    
    def clean(self):
        # ⭐ VALIDACIÓN PERSONALIZADA
        if self.tier == 'S' and self.puntuacion < 90:
            raise ValidationError('Personajes Tier S deben tener puntuación >= 90')
        if self.tier == 'D' and self.puntuacion > 30:
            raise ValidationError('Personajes Tier D deben tener puntuación <= 30')
    """)
    
    print("\n4️⃣ Índices para optimización:")
    print("""
class Personaje(Document):
    nombre = StringField(required=True)
    juego = StringField(required=True)
    tier = StringField(required=True)
    puntuacion = IntField()
    
    meta = {
        'collection': 'personajes',
        # ⭐ ÍNDICES PERSONALIZADOS PARA BÚSQUEDAS RÁPIDAS
        'indexes': [
            'nombre',                          # Índice simple
            ('tier', 'puntuacion'),           # Índice compuesto
            ('juego', '-puntuacion'),         # Ordenado por puntuación desc
            {
                'fields': ['nombre'],
                'unique': True                 # Índice único
            },
            {
                'fields': ['$nombre', '$juego'], # Índice de texto completo
                'default_language': 'spanish'
            }
        ],
        'ordering': ['-puntuacion']           # Orden por defecto
    }
    """)

# =============================================================================
# EJECUTAR DEMO COMPLETA
# =============================================================================

def main():
    try:
        # Demo de los 3 puntos esenciales
        demo_tres_puntos_esenciales()
        
        # Casos de uso específicos
        demo_casos_uso_tierlist()
        
        # Personalización
        demo_personalizacion_modelos()
        
        print("\n" + "=" * 60)
        print("🎉 DEMO COMPLETA FINALIZADA EXITOSAMENTE")
        print("=" * 60)
        
        print("\n📋 RESUMEN DE LO DEMOSTRADO:")
        print("✅ 1. CONEXIÓN: connect() con mongomock")
        print("✅ 2. CLASES: Document con StringField, IntField y validaciones")
        print("✅ 3. CONSULTAS: .save(), .objects.all(), .filter(), .update(), .delete()")
        print("✅ 4. OPERACIONES AVANZADAS: filtros, ordenamiento, agregaciones")
        print("✅ 5. CASOS DE USO: tierlist específica con ranking y comparaciones")
        print("✅ 6. PERSONALIZACIÓN: ejemplos de cómo adaptar según necesidades")
        
        print("\n🚀 PRÓXIMOS PASOS SUGERIDOS:")
        print("1. 📦 Instalar MongoDB Server para datos reales:")
        print("   - Descargar desde: https://www.mongodb.com/try/download/community")
        print("   - O usar MongoDB Atlas (cloud): https://www.mongodb.com/atlas")
        
        print("2. 🌐 Crear API REST completa:")
        print("   - Usar Flask para endpoints HTTP")
        print("   - Agregar autenticación JWT")
        print("   - Implementar paginación")
        
        print("3. 🎨 Crear frontend:")
        print("   - React/Vue/Angular para interfaz web")
        print("   - Conectar con la API REST")
        print("   - Drag & drop para organizar tierlist")
        
        print("4. 📊 Funcionalidades avanzadas:")
        print("   - Sistema de votos comunitarios")
        print("   - Múltiples criterios de evaluación")
        print("   - Exportar/importar tierlists")
        print("   - Compartir en redes sociales")
        
    except Exception as e:
        print(f"\n❌ Error durante la demo: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        try:
            disconnect()
            print("\n🔌 Desconectado de la base de datos")
        except:
            pass

if __name__ == "__main__":
    main()