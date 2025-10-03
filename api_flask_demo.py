# =============================================================================
# API FLASK COMPLETA CON ORM MONGOENGINE - DEMO CON MONGOMOCK
# =============================================================================

from flask import Flask, request, jsonify
import mongomock
from mongoengine import connect, Document, StringField, IntField, DateTimeField, ListField, disconnect, Q
from datetime import datetime
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# =============================================================================
# CONEXIÓN A LA BASE DE DATOS (USANDO MONGOMOCK PARA DEMO)
# =============================================================================

def conectar_bd():
    """Conectar usando mongomock para la demo"""
    try:
        connect('tierlist_api_demo', 
                host='mongodb://localhost', 
                mongo_client_class=mongomock.MongoClient)
        logger.info("✅ Conectado a MongoDB (simulado)")
        return True
    except Exception as e:
        logger.error(f"❌ Error de conexión: {e}")
        return False

# =============================================================================
# MODELOS ORM (CLASES DOCUMENT)
# =============================================================================

class Personaje(Document):
    """Modelo ORM para personajes de la tierlist"""
    nombre = StringField(required=True, max_length=100, unique=True)
    juego = StringField(required=True, max_length=100)
    tier = StringField(required=True, choices=['S', 'A', 'B', 'C', 'D'])
    puntuacion = IntField(min_value=0, max_value=100, default=50)
    descripcion = StringField(max_length=500)
    habilidades = ListField(StringField(max_length=100))
    fecha_creacion = DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'personajes',
        'indexes': ['nombre', 'tier', 'juego'],
        'ordering': ['-puntuacion']
    }
    
    def to_dict(self):
        """Convertir a diccionario para JSON"""
        return {
            'id': str(self.id),
            'nombre': self.nombre,
            'juego': self.juego,
            'tier': self.tier,
            'puntuacion': self.puntuacion,
            'descripcion': self.descripcion,
            'habilidades': self.habilidades,
            'fecha_creacion': self.fecha_creacion.isoformat() if self.fecha_creacion else None
        }
    
    def __str__(self):
        return f"{self.nombre} ({self.juego}) - Tier {self.tier} [{self.puntuacion} pts]"

class Arma(Document):
    """Modelo ORM para armas de la tierlist"""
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
    
    def to_dict(self):
        """Convertir a diccionario para JSON"""
        return {
            'id': str(self.id),
            'nombre': self.nombre,
            'tipo': self.tipo,
            'juego': self.juego,
            'tier': self.tier,
            'daño': self.daño,
            'rareza': self.rareza,
            'descripcion': self.descripcion,
            'fecha_creacion': self.fecha_creacion.isoformat() if self.fecha_creacion else None
        }

# =============================================================================
# CREAR APLICACIÓN FLASK CON ENDPOINTS
# =============================================================================

def crear_app():
    """Factory de la aplicación Flask"""
    app = Flask(__name__)
    
    # Conectar a la base de datos
    if not conectar_bd():
        raise Exception("No se pudo conectar a la base de datos")
    
    # =============================================================================
    # ENDPOINTS PARA PERSONAJES
    # =============================================================================
    
    @app.route('/', methods=['GET'])
    def inicio():
        """Endpoint de inicio con información de la API"""
        return jsonify({
            'mensaje': '🎮 Tierlist API con ORM MongoEngine',
            'version': '1.0',
            'endpoints': {
                'personajes': {
                    'POST /personajes': 'Crear personaje',
                    'GET /personajes': 'Listar personajes (con filtros opcionales)',
                    'GET /personajes/<nombre>': 'Obtener personaje específico',
                    'PUT /personajes/<nombre>': 'Actualizar personaje',
                    'DELETE /personajes/<nombre>': 'Eliminar personaje'
                },
                'armas': {
                    'POST /armas': 'Crear arma',
                    'GET /armas': 'Listar armas (con filtros opcionales)',
                    'PUT /armas/<nombre>': 'Actualizar arma',
                    'DELETE /armas/<nombre>': 'Eliminar arma'
                },
                'utilidades': {
                    'GET /ranking': 'Obtener ranking por tier',
                    'GET /buscar?q=<termino>': 'Búsqueda avanzada',
                    'GET /stats': 'Estadísticas generales',
                    'POST /demo-data': 'Crear datos de ejemplo'
                }
            }
        })
    
    @app.route('/personajes', methods=['POST'])
    def crear_personaje():
        """Crear un nuevo personaje"""
        try:
            datos = request.json
            if not datos:
                return jsonify({'error': 'No se proporcionaron datos'}), 400
            
            # Validar campos requeridos
            campos_requeridos = ['nombre', 'juego', 'tier']
            for campo in campos_requeridos:
                if campo not in datos:
                    return jsonify({'error': f'Campo requerido faltante: {campo}'}), 400
            
            # Crear personaje usando ORM
            personaje = Personaje(
                nombre=datos['nombre'],
                juego=datos['juego'],
                tier=datos['tier'],
                puntuacion=datos.get('puntuacion', 50),
                descripcion=datos.get('descripcion', ''),
                habilidades=datos.get('habilidades', [])
            )
            personaje.save()  # ORM save
            
            logger.info(f"✅ Personaje creado: {personaje}")
            return jsonify({
                'mensaje': 'Personaje creado exitosamente',
                'personaje': personaje.to_dict()
            }), 201
            
        except Exception as e:
            logger.error(f"❌ Error creando personaje: {e}")
            return jsonify({'error': str(e)}), 400
    
    @app.route('/personajes', methods=['GET'])
    def listar_personajes():
        """Listar personajes con filtros opcionales"""
        try:
            # Obtener parámetros de filtro
            tier = request.args.get('tier')
            juego = request.args.get('juego')
            puntuacion_min = request.args.get('puntuacion_min', type=int)
            limite = request.args.get('limite', type=int, default=50)
            
            # Construir query usando ORM
            query = Personaje.objects
            
            if tier:
                query = query.filter(tier=tier)
            if juego:
                query = query.filter(juego__icontains=juego)
            if puntuacion_min:
                query = query.filter(puntuacion__gte=puntuacion_min)
            
            # Ejecutar query con límite
            personajes = query.limit(limite)
            
            resultado = [p.to_dict() for p in personajes]
            
            return jsonify({
                'total': len(resultado),
                'personajes': resultado,
                'filtros_aplicados': {
                    'tier': tier,
                    'juego': juego,
                    'puntuacion_min': puntuacion_min
                }
            })
            
        except Exception as e:
            logger.error(f"❌ Error listando personajes: {e}")
            return jsonify({'error': str(e)}), 500
    
    @app.route('/personajes/<nombre>', methods=['GET'])
    def obtener_personaje(nombre):
        """Obtener un personaje específico"""
        try:
            personaje = Personaje.objects(nombre=nombre).first()
            if not personaje:
                return jsonify({'error': f'Personaje "{nombre}" no encontrado'}), 404
            
            return jsonify({
                'personaje': personaje.to_dict()
            })
            
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/personajes/<nombre>', methods=['PUT'])
    def actualizar_personaje(nombre):
        """Actualizar un personaje existente"""
        try:
            personaje = Personaje.objects(nombre=nombre).first()
            if not personaje:
                return jsonify({'error': f'Personaje "{nombre}" no encontrado'}), 404
            
            datos = request.json
            if not datos:
                return jsonify({'error': 'No se proporcionaron datos'}), 400
            
            # Actualizar campos usando ORM
            for campo, valor in datos.items():
                if hasattr(personaje, campo) and campo != 'id':
                    setattr(personaje, campo, valor)
            
            personaje.save()  # ORM save
            
            logger.info(f"✅ Personaje actualizado: {personaje}")
            return jsonify({
                'mensaje': 'Personaje actualizado exitosamente',
                'personaje': personaje.to_dict()
            })
            
        except Exception as e:
            logger.error(f"❌ Error actualizando personaje: {e}")
            return jsonify({'error': str(e)}), 400
    
    @app.route('/personajes/<nombre>', methods=['DELETE'])
    def eliminar_personaje(nombre):
        """Eliminar un personaje"""
        try:
            resultado = Personaje.objects(nombre=nombre).delete()
            if resultado == 0:
                return jsonify({'error': f'Personaje "{nombre}" no encontrado'}), 404
            
            logger.info(f"✅ Personaje '{nombre}' eliminado")
            return jsonify({
                'mensaje': f'Personaje "{nombre}" eliminado exitosamente'
            })
            
        except Exception as e:
            logger.error(f"❌ Error eliminando personaje: {e}")
            return jsonify({'error': str(e)}), 400
    
    # =============================================================================
    # ENDPOINTS PARA ARMAS
    # =============================================================================
    
    @app.route('/armas', methods=['POST'])
    def crear_arma():
        """Crear una nueva arma"""
        try:
            datos = request.json
            if not datos:
                return jsonify({'error': 'No se proporcionaron datos'}), 400
            
            arma = Arma(
                nombre=datos['nombre'],
                tipo=datos['tipo'],
                juego=datos['juego'],
                tier=datos['tier'],
                daño=datos.get('daño', 100),
                rareza=datos.get('rareza', 'Común'),
                descripcion=datos.get('descripcion', '')
            )
            arma.save()
            
            logger.info(f"✅ Arma creada: {arma}")
            return jsonify({
                'mensaje': 'Arma creada exitosamente',
                'arma': arma.to_dict()
            }), 201
            
        except Exception as e:
            return jsonify({'error': str(e)}), 400
    
    @app.route('/armas', methods=['GET'])
    def listar_armas():
        """Listar armas con filtros opcionales"""
        try:
            tier = request.args.get('tier')
            tipo = request.args.get('tipo')
            limite = request.args.get('limite', type=int, default=50)
            
            query = Arma.objects
            
            if tier:
                query = query.filter(tier=tier)
            if tipo:
                query = query.filter(tipo=tipo)
            
            armas = query.limit(limite)
            resultado = [a.to_dict() for a in armas]
            
            return jsonify({
                'total': len(resultado),
                'armas': resultado
            })
            
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    # =============================================================================
    # ENDPOINTS DE UTILIDADES
    # =============================================================================
    
    @app.route('/ranking', methods=['GET'])
    def obtener_ranking():
        """Obtener ranking por tier y puntuación"""
        try:
            # Ranking de personajes por puntuación
            personajes = Personaje.objects.order_by('-puntuacion')
            
            ranking_por_tier = {}
            for tier in ['S', 'A', 'B', 'C', 'D']:
                personajes_tier = Personaje.objects(tier=tier).order_by('-puntuacion')
                ranking_por_tier[tier] = [p.to_dict() for p in personajes_tier]
            
            return jsonify({
                'ranking_general': [p.to_dict() for p in personajes[:10]],  # Top 10
                'ranking_por_tier': ranking_por_tier
            })
            
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/buscar', methods=['GET'])
    def buscar():
        """Búsqueda avanzada en personajes y armas"""
        try:
            termino = request.args.get('q', '')
            if not termino:
                return jsonify({'error': 'Parámetro de búsqueda "q" requerido'}), 400
            
            # Búsqueda en personajes usando operadores Q
            personajes = Personaje.objects(
                Q(nombre__icontains=termino) |
                Q(descripcion__icontains=termino) |
                Q(juego__icontains=termino) |
                Q(habilidades__in=[termino])
            )
            
            # Búsqueda en armas
            armas = Arma.objects(
                Q(nombre__icontains=termino) |
                Q(descripcion__icontains=termino) |
                Q(tipo__icontains=termino)
            )
            
            return jsonify({
                'termino_busqueda': termino,
                'personajes': [p.to_dict() for p in personajes],
                'armas': [a.to_dict() for a in armas],
                'total_resultados': len(personajes) + len(armas)
            })
            
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/stats', methods=['GET'])
    def estadisticas():
        """Estadísticas generales de la tierlist"""
        try:
            total_personajes = Personaje.objects.count()
            total_armas = Arma.objects.count()
            
            # Distribución por tier
            distribucion_tier = {}
            for tier in ['S', 'A', 'B', 'C', 'D']:
                distribucion_tier[tier] = Personaje.objects(tier=tier).count()
            
            # Promedio de puntuación por tier
            promedio_tier = {}
            for tier in ['S', 'A', 'B', 'C', 'D']:
                personajes_tier = Personaje.objects(tier=tier)
                if personajes_tier:
                    puntuaciones = [p.puntuacion for p in personajes_tier]
                    promedio_tier[tier] = sum(puntuaciones) / len(puntuaciones)
                else:
                    promedio_tier[tier] = 0
            
            return jsonify({
                'totales': {
                    'personajes': total_personajes,
                    'armas': total_armas
                },
                'distribucion_por_tier': distribucion_tier,
                'promedio_puntuacion_por_tier': promedio_tier
            })
            
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/demo-data', methods=['POST'])
    def crear_datos_demo():
        """Crear datos de ejemplo para la demo"""
        try:
            # Limpiar datos existentes
            Personaje.objects.delete()
            Arma.objects.delete()
            
            # Crear personajes de ejemplo
            personajes_demo = [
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
                    'puntuacion': 92,
                    'descripcion': 'Héroe de Hyrule',
                    'habilidades': ['Espada Maestra', 'Arco', 'Bombas']
                },
                {
                    'nombre': 'Sonic',
                    'juego': 'Sonic the Hedgehog',
                    'tier': 'A',
                    'puntuacion': 88,
                    'descripcion': 'El erizo más rápido',
                    'habilidades': ['Velocidad', 'Spin Dash', 'Ring Dash']
                },
                {
                    'nombre': 'Pac-Man',
                    'juego': 'Pac-Man',
                    'tier': 'B',
                    'puntuacion': 75,
                    'descripcion': 'Come fantasmas en laberintos',
                    'habilidades': ['Comer puntos', 'Power pellets']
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
            
            personajes_creados = []
            for datos in personajes_demo:
                personaje = Personaje(**datos)
                personaje.save()
                personajes_creados.append(personaje.to_dict())
            
            # Crear armas de ejemplo
            armas_demo = [
                {
                    'nombre': 'Espada Maestra',
                    'tipo': 'Espada',
                    'juego': 'The Legend of Zelda',
                    'tier': 'S',
                    'daño': 300,
                    'rareza': 'Legendario',
                    'descripcion': 'La espada que sella la oscuridad'
                },
                {
                    'nombre': 'Arco Élfico',
                    'tipo': 'Arco',
                    'juego': 'The Legend of Zelda',
                    'tier': 'A',
                    'daño': 250,
                    'rareza': 'Épico',
                    'descripcion': 'Arco mágico de los elfos'
                },
                {
                    'nombre': 'Pistola de Rayos',
                    'tipo': 'Pistola',
                    'juego': 'Space Invaders',
                    'tier': 'B',
                    'daño': 150,
                    'rareza': 'Raro',
                    'descripcion': 'Dispara rayos láser'
                }
            ]
            
            armas_creadas = []
            for datos in armas_demo:
                arma = Arma(**datos)
                arma.save()
                armas_creadas.append(arma.to_dict())
            
            return jsonify({
                'mensaje': 'Datos de demo creados exitosamente',
                'personajes_creados': len(personajes_creados),
                'armas_creadas': len(armas_creadas),
                'datos': {
                    'personajes': personajes_creados,
                    'armas': armas_creadas
                }
            })
            
        except Exception as e:
            logger.error(f"❌ Error creando datos demo: {e}")
            return jsonify({'error': str(e)}), 500
    
    return app

# =============================================================================
# PUNTO DE ENTRADA PRINCIPAL
# =============================================================================

if __name__ == '__main__':
    print("🎮 TIERLIST API - ORM CON MONGOENGINE")
    print("=" * 50)
    print("🔗 Usando mongomock (simulador de MongoDB)")
    print("💡 Para usar MongoDB real, instala MongoDB Server")
    print("=" * 50)
    
    try:
        app = crear_app()
        print("\n🌐 ENDPOINTS DISPONIBLES:")
        print("GET    /                     - Información de la API")
        print("POST   /demo-data            - Crear datos de ejemplo")
        print("GET    /personajes           - Listar personajes")
        print("POST   /personajes           - Crear personaje")
        print("GET    /personajes/<nombre>  - Obtener personaje")
        print("PUT    /personajes/<nombre>  - Actualizar personaje")
        print("DELETE /personajes/<nombre>  - Eliminar personaje")
        print("GET    /armas                - Listar armas")
        print("POST   /armas                - Crear arma")
        print("GET    /ranking              - Obtener ranking")
        print("GET    /buscar?q=<termino>   - Búsqueda avanzada")
        print("GET    /stats                - Estadísticas")
        
        print("\n🚀 Iniciando servidor en http://127.0.0.1:5000")
        print("💡 Usa Postman, curl o tu navegador para probar la API")
        print("📋 Primero ejecuta POST /demo-data para crear datos de ejemplo")
        
        app.run(debug=False, host='127.0.0.1', port=5000)
        
    except Exception as e:
        logger.error(f"❌ Error iniciando la aplicación: {e}")
    finally:
        try:
            disconnect()
            logger.info("🔌 Desconectado de la base de datos")
        except:
            pass