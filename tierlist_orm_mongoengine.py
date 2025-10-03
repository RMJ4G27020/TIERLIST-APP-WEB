# =============================================================================
# IMPLEMENTACIÓN DE ORM CON MONGOENGINE PARA TIERLIST DE PERSONAJES/ARMAS
# =============================================================================
#
# Este ejemplo demuestra los 3 puntos esenciales para usar ORM:
# 1. Conexión a la base de datos
# 2. Declaración de clases con atributos que representan campos en la BD
# 3. Consultas a la base de datos usando el ORM

from flask import Flask, request, jsonify
from mongoengine import connect, Document, StringField, IntField, DateTimeField, ListField, disconnect
from datetime import datetime
import logging

# =============================================================================
# 1. CONEXIÓN A LA BASE DE DATOS
# =============================================================================

# Configurar logging para ver las conexiones
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def conectar_base_datos(usar_mongodb_real=True):
    """
    Establece conexión con MongoDB usando MongoEngine
    
    Args:
        usar_mongodb_real (bool): True para MongoDB real, False para mongomock
    
    Opciones de conexión:
    - Local: connect('tierlist_db')
    - Con host y puerto específicos: connect('tierlist_db', host='127.0.0.1', port=27017)
    - Con autenticación: connect('tierlist_db', username='user', password='pass', authentication_source='admin')
    - Con URI completa: connect(host="mongodb://user:pass@127.0.0.1:27017/tierlist_db")
    """
    try:
        if usar_mongodb_real:
            # Intentar conexión a MongoDB real
            try:
                connect('tierlist_db', host='127.0.0.1', port=27017, serverSelectionTimeoutMS=3000)
                logger.info("✅ Conexión exitosa a MongoDB real")
                return True, "real"
            except Exception as e:
                logger.warning(f"⚠️ No se pudo conectar a MongoDB real: {e}")
                logger.info("🔄 Intentando con mongomock como alternativa...")
                # Fallback a mongomock
                import mongomock
                disconnect()  # Limpiar conexión fallida
                connect('tierlist_db', 
                       host='mongodb://localhost', 
                       mongo_client_class=mongomock.MongoClient)
                logger.info("✅ Conexión exitosa usando mongomock (simulado)")
                return True, "simulado"
        else:
            # Usar mongomock directamente
            import mongomock
            connect('tierlist_db', 
                   host='mongodb://localhost', 
                   mongo_client_class=mongomock.MongoClient)
            logger.info("✅ Conexión exitosa usando mongomock (simulado)")
            return True, "simulado"
            
    except Exception as e:
        logger.error(f"❌ Error en todas las opciones de conexión: {e}")
        return False, "error"

# =============================================================================
# 2. DECLARACIÓN DE CLASES (DOCUMENTOS) QUE REPRESENTAN TABLAS EN LA BD
# =============================================================================

class Personaje(Document):
    """
    Clase que representa un personaje en la tierlist
    Equivale a una tabla 'personajes' en una BD relacional
    """
    # Campos/atributos que representan columnas en la BD
    nombre = StringField(required=True, max_length=100, unique=True)
    juego = StringField(required=True, max_length=100)
    tier = StringField(required=True, choices=['S', 'A', 'B', 'C', 'D'])
    puntuacion = IntField(min_value=0, max_value=100, default=50)
    descripcion = StringField(max_length=500)
    habilidades = ListField(StringField(max_length=100))
    fecha_creacion = DateTimeField(default=datetime.utcnow)
    
    # Meta información para MongoDB
    meta = {
        'collection': 'personajes',  # Nombre de la colección en MongoDB
        'indexes': ['nombre', 'tier', 'juego'],  # Índices para optimizar consultas
        'ordering': ['-puntuacion']  # Ordenamiento por defecto
    }
    
    def __str__(self):
        return f"{self.nombre} ({self.juego}) - Tier {self.tier}"

class Arma(Document):
    """
    Clase que representa un arma en la tierlist
    Equivale a una tabla 'armas' en una BD relacional
    """
    nombre = StringField(required=True, max_length=100, unique=True)
    tipo = StringField(required=True, choices=['Espada', 'Arco', 'Magia', 'Hacha', 'Lanza', 'Pistola', 'Rifle'])
    juego = StringField(required=True, max_length=100)
    tier = StringField(required=True, choices=['S', 'A', 'B', 'C', 'D'])
    daño = IntField(min_value=1, max_value=1000)
    rareza = StringField(choices=['Común', 'Raro', 'Épico', 'Legendario'], default='Común')
    descripcion = StringField(max_length=500)
    fecha_creacion = DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'armas',
        'indexes': ['nombre', 'tier', 'tipo', 'juego'],
        'ordering': ['-daño']
    }
    
    def __str__(self):
        return f"{self.nombre} ({self.tipo}) - Tier {self.tier}"

# =============================================================================
# 3. CONSULTAS A LA BASE DE DATOS USANDO EL ORM
# =============================================================================

class TierlistService:
    """
    Servicio que maneja todas las operaciones CRUD usando MongoEngine ORM
    """
    
    @staticmethod
    def crear_personaje(datos):
        """CREATE - Crear un nuevo personaje"""
        try:
            personaje = Personaje(
                nombre=datos['nombre'],
                juego=datos['juego'],
                tier=datos['tier'],
                puntuacion=datos.get('puntuacion', 50),
                descripcion=datos.get('descripcion', ''),
                habilidades=datos.get('habilidades', [])
            )
            personaje.save()  # ORM guarda en MongoDB
            logger.info(f"✅ Personaje creado: {personaje}")
            return personaje
        except Exception as e:
            logger.error(f"❌ Error creando personaje: {e}")
            raise e
    
    @staticmethod
    def obtener_personajes(filtros=None):
        """READ - Obtener personajes con filtros opcionales"""
        try:
            query = Personaje.objects  # ORM query builder
            
            if filtros:
                if 'tier' in filtros:
                    query = query.filter(tier=filtros['tier'])
                if 'juego' in filtros:
                    query = query.filter(juego__icontains=filtros['juego'])  # Búsqueda parcial
                if 'puntuacion_min' in filtros:
                    query = query.filter(puntuacion__gte=filtros['puntuacion_min'])
            
            personajes = query.all()  # Ejecutar consulta
            logger.info(f"✅ Encontrados {len(personajes)} personajes")
            return personajes
        except Exception as e:
            logger.error(f"❌ Error obteniendo personajes: {e}")
            return []
    
    @staticmethod
    def actualizar_personaje(nombre, nuevos_datos):
        """UPDATE - Actualizar un personaje existente"""
        try:
            personaje = Personaje.objects(nombre=nombre).first()  # Buscar por nombre único
            if not personaje:
                raise ValueError(f"Personaje '{nombre}' no encontrado")
            
            # Actualizar campos usando ORM
            for campo, valor in nuevos_datos.items():
                if hasattr(personaje, campo):
                    setattr(personaje, campo, valor)
            
            personaje.save()  # Guardar cambios
            logger.info(f"✅ Personaje actualizado: {personaje}")
            return personaje
        except Exception as e:
            logger.error(f"❌ Error actualizando personaje: {e}")
            raise e
    
    @staticmethod
    def eliminar_personaje(nombre):
        """DELETE - Eliminar un personaje"""
        try:
            resultado = Personaje.objects(nombre=nombre).delete()  # ORM delete
            if resultado == 0:
                raise ValueError(f"Personaje '{nombre}' no encontrado")
            
            logger.info(f"✅ Personaje '{nombre}' eliminado")
            return True
        except Exception as e:
            logger.error(f"❌ Error eliminando personaje: {e}")
            raise e
    
    @staticmethod
    def obtener_ranking_por_tier():
        """Consulta avanzada - Agrupar personajes por tier"""
        try:
            # Usando agregación de MongoDB a través del ORM
            pipeline = [
                {"$group": {
                    "_id": "$tier",
                    "count": {"$sum": 1},
                    "promedio_puntuacion": {"$avg": "$puntuacion"}
                }},
                {"$sort": {"_id": 1}}
            ]
            
            resultado = Personaje.objects.aggregate(pipeline)
            ranking = list(resultado)
            logger.info(f"✅ Ranking por tier obtenido: {ranking}")
            return ranking
        except Exception as e:
            logger.error(f"❌ Error obteniendo ranking: {e}")
            return []
    
    @staticmethod
    def buscar_personajes_avanzado(termino_busqueda):
        """Búsqueda avanzada usando operadores de MongoDB"""
        try:
            # Búsqueda en múltiples campos usando operadores del ORM
            personajes = Personaje.objects(
                Q(nombre__icontains=termino_busqueda) |  # OR lógico
                Q(descripcion__icontains=termino_busqueda) |
                Q(habilidades__in=[termino_busqueda])  # Buscar en array
            )
            
            logger.info(f"✅ Búsqueda '{termino_busqueda}': {len(personajes)} resultados")
            return personajes
        except Exception as e:
            logger.error(f"❌ Error en búsqueda avanzada: {e}")
            return []

# =============================================================================
# APLICACIÓN FLASK CON ENDPOINTS QUE USAN EL ORM
# =============================================================================

def crear_app():
    """Factory para crear la aplicación Flask"""
    app = Flask(__name__)
    
    # Intentar conectar a la base de datos
    conexion_exitosa, tipo_conexion = conectar_base_datos(usar_mongodb_real=True)
    if not conexion_exitosa:
        raise Exception("No se pudo establecer conexión a ninguna base de datos")
    
    # Mostrar información de la conexión
    print(f"🔗 Conectado usando: {tipo_conexion}")
    if tipo_conexion == "simulado":
        print("💡 Para usar MongoDB real, instala MongoDB Server y ejecuta 'mongod'")
    
    # Endpoints REST que usan el ORM
    
    @app.route('/personajes', methods=['POST'])
    def crear_personaje():
        """Endpoint para crear un personaje"""
        try:
            datos = request.json
            personaje = TierlistService.crear_personaje(datos)
            return jsonify({
                'id': str(personaje.id),
                'nombre': personaje.nombre,
                'tier': personaje.tier,
                'mensaje': 'Personaje creado exitosamente'
            }), 201
        except Exception as e:
            return jsonify({'error': str(e)}), 400
    
    @app.route('/personajes', methods=['GET'])
    def listar_personajes():
        """Endpoint para listar personajes con filtros opcionales"""
        try:
            filtros = {
                'tier': request.args.get('tier'),
                'juego': request.args.get('juego'),
                'puntuacion_min': request.args.get('puntuacion_min', type=int)
            }
            # Remover filtros None
            filtros = {k: v for k, v in filtros.items() if v is not None}
            
            personajes = TierlistService.obtener_personajes(filtros)
            return jsonify([{
                'id': str(p.id),
                'nombre': p.nombre,
                'juego': p.juego,
                'tier': p.tier,
                'puntuacion': p.puntuacion,
                'descripcion': p.descripcion,
                'habilidades': p.habilidades
            } for p in personajes])
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/personajes/<nombre>', methods=['PUT'])
    def actualizar_personaje(nombre):
        """Endpoint para actualizar un personaje"""
        try:
            datos = request.json
            personaje = TierlistService.actualizar_personaje(nombre, datos)
            return jsonify({
                'nombre': personaje.nombre,
                'tier': personaje.tier,
                'mensaje': 'Personaje actualizado exitosamente'
            })
        except Exception as e:
            return jsonify({'error': str(e)}), 400
    
    @app.route('/personajes/<nombre>', methods=['DELETE'])
    def eliminar_personaje(nombre):
        """Endpoint para eliminar un personaje"""
        try:
            TierlistService.eliminar_personaje(nombre)
            return jsonify({'mensaje': f'Personaje {nombre} eliminado exitosamente'})
        except Exception as e:
            return jsonify({'error': str(e)}), 400
    
    @app.route('/ranking', methods=['GET'])
    def obtener_ranking():
        """Endpoint para obtener ranking por tier"""
        try:
            ranking = TierlistService.obtener_ranking_por_tier()
            return jsonify(ranking)
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/buscar', methods=['GET'])
    def buscar_personajes():
        """Endpoint para búsqueda avanzada"""
        try:
            termino = request.args.get('q', '')
            if not termino:
                return jsonify({'error': 'Parámetro de búsqueda "q" requerido'}), 400
                
            personajes = TierlistService.buscar_personajes_avanzado(termino)
            return jsonify([{
                'id': str(p.id),
                'nombre': p.nombre,
                'juego': p.juego,
                'tier': p.tier,
                'puntuacion': p.puntuacion
            } for p in personajes])
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    return app

# =============================================================================
# FUNCIÓN PARA POBLAR LA BD CON DATOS DE EJEMPLO
# =============================================================================

def poblar_datos_ejemplo():
    """Función para crear datos de ejemplo en la base de datos"""
    try:
        # Limpiar datos existentes
        Personaje.objects.delete()
        
        # Crear personajes de ejemplo
        personajes_ejemplo = [
            {
                'nombre': 'Mario',
                'juego': 'Super Mario Bros',
                'tier': 'S',
                'puntuacion': 95,
                'descripcion': 'El fontanero más famoso del mundo',
                'habilidades': ['Salto', 'Fuego', 'Invencibilidad']
            },
            {
                'nombre': 'Link',
                'juego': 'The Legend of Zelda',
                'tier': 'S',
                'puntuacion': 90,
                'descripcion': 'Héroe de Hyrule',
                'habilidades': ['Espada Maestra', 'Arco', 'Bombas']
            },
            {
                'nombre': 'Sonic',
                'juego': 'Sonic the Hedgehog',
                'tier': 'A',
                'puntuacion': 85,
                'descripcion': 'El erizo más rápido',
                'habilidades': ['Velocidad', 'Spin Dash', 'Ring Dash']
            },
            {
                'nombre': 'Goomba',
                'juego': 'Super Mario Bros',
                'tier': 'D',
                'puntuacion': 20,
                'descripcion': 'Enemigo básico de Mario',
                'habilidades': ['Caminar']
            }
        ]
        
        for datos in personajes_ejemplo:
            TierlistService.crear_personaje(datos)
        
        logger.info("✅ Datos de ejemplo creados exitosamente")
        
    except Exception as e:
        logger.error(f"❌ Error creando datos de ejemplo: {e}")

# =============================================================================
# PUNTO DE ENTRADA PRINCIPAL
# =============================================================================

if __name__ == '__main__':
    print("🎮 TIERLIST DE PERSONAJES/ARMAS - ORM CON MONGOENGINE")
    print("=" * 60)
    
    try:
        # Crear la aplicación Flask
        app = crear_app()
        
        # Poblar con datos de ejemplo (opcional)
        poblar_datos_ejemplo()
        
        print("\n📝 PUNTOS ESENCIALES IMPLEMENTADOS:")
        print("1. ✅ Conexión a MongoDB usando MongoEngine")
        print("2. ✅ Clases Document que representan colecciones en la BD")
        print("3. ✅ Consultas CRUD usando el ORM")
        
        print("\n🌐 ENDPOINTS DISPONIBLES:")
        print("POST   /personajes          - Crear personaje")
        print("GET    /personajes          - Listar personajes (con filtros)")
        print("PUT    /personajes/<nombre> - Actualizar personaje")
        print("DELETE /personajes/<nombre> - Eliminar personaje")
        print("GET    /ranking             - Obtener ranking por tier")
        print("GET    /buscar?q=<termino>  - Búsqueda avanzada")
        
        print("\n🚀 Iniciando servidor Flask...")
        print("💡 Visita http://127.0.0.1:5000 para usar la API")
        
        # Iniciar el servidor
        app.run(debug=True, host='127.0.0.1', port=5000)
        
    except Exception as e:
        logger.error(f"❌ Error iniciando la aplicación: {e}")
    finally:
        # Desconectar de MongoDB al cerrar
        try:
            disconnect()
            logger.info("🔌 Desconectado de MongoDB")
        except:
            pass