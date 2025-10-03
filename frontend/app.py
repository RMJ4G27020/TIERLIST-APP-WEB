# =============================================================================
# FRONTEND FLASK - TIERLIST DE PERSONAJES Y ARMAS
# =============================================================================
# 
# Stack completo en Python:
# 🐍 Backend: Flask + MongoEngine + MongoDB
# 🐍 Frontend: Flask + Jinja2 Templates + WTForms
# 🔗 Comunicación: API REST interna

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SelectField, TextAreaField, FieldList, FormField
from wtforms.validators import DataRequired, NumberRange, Length
import requests
import logging
from datetime import datetime

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# =============================================================================
# CONFIGURACIÓN DE LA APLICACIÓN FRONTEND
# =============================================================================

def crear_app_frontend():
    """Factory para crear la aplicación Flask frontend"""
    app = Flask(__name__)
    
    # Configuración
    app.config['SECRET_KEY'] = 'tierlist-frontend-secret-key-2024'
    app.config['API_BASE_URL'] = 'http://127.0.0.1:5000'  # URL del backend API
    
    # Context processor para datetime
    @app.context_processor
    def inject_datetime():
        return {'datetime': datetime, 'now': datetime.now()}
    
    return app

# =============================================================================
# FORMULARIOS FLASK-WTF
# =============================================================================

class PersonajeForm(FlaskForm):
    """Formulario para crear/editar personajes"""
    nombre = StringField('Nombre', validators=[
        DataRequired(message='El nombre es requerido'),
        Length(min=2, max=100, message='El nombre debe tener entre 2 y 100 caracteres')
    ])
    juego = StringField('Juego', validators=[
        DataRequired(message='El juego es requerido'),
        Length(min=2, max=100, message='El juego debe tener entre 2 y 100 caracteres')
    ])
    tier = SelectField('Tier', choices=[
        ('S', 'S - Excelente'),
        ('A', 'A - Muy bueno'), 
        ('B', 'B - Bueno'),
        ('C', 'C - Regular'),
        ('D', 'D - Malo')
    ], validators=[DataRequired(message='Selecciona un tier')])
    puntuacion = IntegerField('Puntuación', validators=[
        DataRequired(message='La puntuación es requerida'),
        NumberRange(min=0, max=100, message='La puntuación debe estar entre 0 y 100')
    ])
    descripcion = TextAreaField('Descripción', validators=[
        Length(max=500, message='La descripción no puede exceder 500 caracteres')
    ])
    habilidades = TextAreaField('Habilidades', description='Separar con comas (ej: Salto, Fuego, Velocidad)')

class ArmaForm(FlaskForm):
    """Formulario para crear/editar armas"""
    nombre = StringField('Nombre', validators=[
        DataRequired(message='El nombre es requerido'),
        Length(min=2, max=100, message='El nombre debe tener entre 2 y 100 caracteres')
    ])
    tipo = SelectField('Tipo', choices=[
        ('Espada', 'Espada'),
        ('Arco', 'Arco'),
        ('Magia', 'Magia'),
        ('Hacha', 'Hacha'),
        ('Lanza', 'Lanza'),
        ('Pistola', 'Pistola'),
        ('Rifle', 'Rifle')
    ], validators=[DataRequired(message='Selecciona un tipo')])
    juego = StringField('Juego', validators=[
        DataRequired(message='El juego es requerido'),
        Length(min=2, max=100, message='El juego debe tener entre 2 y 100 caracteres')
    ])
    tier = SelectField('Tier', choices=[
        ('S', 'S - Excelente'),
        ('A', 'A - Muy bueno'),
        ('B', 'B - Bueno'), 
        ('C', 'C - Regular'),
        ('D', 'D - Malo')
    ], validators=[DataRequired(message='Selecciona un tier')])
    daño = IntegerField('Daño', validators=[
        DataRequired(message='El daño es requerido'),
        NumberRange(min=1, max=1000, message='El daño debe estar entre 1 y 1000')
    ])
    rareza = SelectField('Rareza', choices=[
        ('Común', 'Común'),
        ('Raro', 'Raro'),
        ('Épico', 'Épico'),
        ('Legendario', 'Legendario')
    ])
    descripcion = TextAreaField('Descripción', validators=[
        Length(max=500, message='La descripción no puede exceder 500 caracteres')
    ])

class FiltroForm(FlaskForm):
    """Formulario para filtros de búsqueda"""
    tier = SelectField('Filtrar por Tier', choices=[
        ('', 'Todos los tiers'),
        ('S', 'Tier S'),
        ('A', 'Tier A'),
        ('B', 'Tier B'),
        ('C', 'Tier C'),
        ('D', 'Tier D')
    ])
    juego = StringField('Filtrar por Juego')
    puntuacion_min = IntegerField('Puntuación mínima', validators=[
        NumberRange(min=0, max=100, message='Debe estar entre 0 y 100')
    ])

# =============================================================================
# SERVICIO PARA COMUNICACIÓN CON API
# =============================================================================

class TierlistAPIService:
    """Servicio para comunicarse con la API REST del backend"""
    
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({'Content-Type': 'application/json'})
    
    def _handle_response(self, response):
        """Maneja las respuestas de la API"""
        try:
            response.raise_for_status()
            return True, response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Error en API: {e}")
            try:
                error_data = response.json()
                return False, error_data.get('error', str(e))
            except:
                return False, str(e)
    
    def crear_datos_demo(self):
        """Crear datos de ejemplo"""
        try:
            response = self.session.post(f'{self.base_url}/demo-data')
            return self._handle_response(response)
        except Exception as e:
            return False, str(e)
    
    def obtener_personajes(self, filtros=None):
        """Obtener lista de personajes con filtros opcionales"""
        try:
            params = {}
            if filtros:
                if filtros.get('tier'):
                    params['tier'] = filtros['tier']
                if filtros.get('juego'):
                    params['juego'] = filtros['juego']
                if filtros.get('puntuacion_min'):
                    params['puntuacion_min'] = filtros['puntuacion_min']
            
            response = self.session.get(f'{self.base_url}/personajes', params=params)
            return self._handle_response(response)
        except Exception as e:
            return False, str(e)
    
    def obtener_personaje(self, nombre):
        """Obtener un personaje específico"""
        try:
            response = self.session.get(f'{self.base_url}/personajes/{nombre}')
            return self._handle_response(response)
        except Exception as e:
            return False, str(e)
    
    def crear_personaje(self, datos):
        """Crear un nuevo personaje"""
        try:
            response = self.session.post(f'{self.base_url}/personajes', json=datos)
            return self._handle_response(response)
        except Exception as e:
            return False, str(e)
    
    def actualizar_personaje(self, nombre, datos):
        """Actualizar un personaje existente"""
        try:
            response = self.session.put(f'{self.base_url}/personajes/{nombre}', json=datos)
            return self._handle_response(response)
        except Exception as e:
            return False, str(e)
    
    def eliminar_personaje(self, nombre):
        """Eliminar un personaje"""
        try:
            response = self.session.delete(f'{self.base_url}/personajes/{nombre}')
            return self._handle_response(response)
        except Exception as e:
            return False, str(e)
    
    def obtener_armas(self, filtros=None):
        """Obtener lista de armas"""
        try:
            params = {}
            if filtros:
                if filtros.get('tier'):
                    params['tier'] = filtros['tier']
                if filtros.get('tipo'):
                    params['tipo'] = filtros['tipo']
            
            response = self.session.get(f'{self.base_url}/armas', params=params)
            return self._handle_response(response)
        except Exception as e:
            return False, str(e)
    
    def crear_arma(self, datos):
        """Crear una nueva arma"""
        try:
            response = self.session.post(f'{self.base_url}/armas', json=datos)
            return self._handle_response(response)
        except Exception as e:
            return False, str(e)
    
    def obtener_ranking(self):
        """Obtener ranking de personajes"""
        try:
            response = self.session.get(f'{self.base_url}/ranking')
            return self._handle_response(response)
        except Exception as e:
            return False, str(e)
    
    def obtener_estadisticas(self):
        """Obtener estadísticas generales"""
        try:
            response = self.session.get(f'{self.base_url}/stats')
            return self._handle_response(response)
        except Exception as e:
            return False, str(e)
    
    def buscar(self, termino):
        """Realizar búsqueda avanzada"""
        try:
            response = self.session.get(f'{self.base_url}/buscar', params={'q': termino})
            return self._handle_response(response)
        except Exception as e:
            return False, str(e)

# =============================================================================
# RUTAS DEL FRONTEND
# =============================================================================

def crear_rutas(app):
    """Crear todas las rutas del frontend"""
    
    # Inicializar servicio API
    api_service = TierlistAPIService(app.config['API_BASE_URL'])
    
    @app.route('/')
    def index():
        """Página principal - Dashboard con resumen"""
        try:
            # Obtener datos para el dashboard
            exito_stats, stats = api_service.obtener_estadisticas()
            exito_ranking, ranking = api_service.obtener_ranking()
            
            if not exito_stats:
                stats = {'totales': {'personajes': 0, 'armas': 0}}
            if not exito_ranking:
                ranking = {'ranking_general': []}
            
            return render_template('index.html', 
                                 stats=stats, 
                                 ranking=ranking,
                                 titulo="Dashboard - Tierlist")
        except Exception as e:
            flash(f'Error cargando dashboard: {e}', 'error')
            return render_template('index.html', 
                                 stats={'totales': {'personajes': 0, 'armas': 0}},
                                 ranking={'ranking_general': []},
                                 titulo="Dashboard - Tierlist")
    
    @app.route('/personajes')
    def listar_personajes():
        """Página para listar todos los personajes"""
        form = FiltroForm()
        filtros = {}
        
        # Aplicar filtros si existen
        if request.args.get('tier'):
            filtros['tier'] = request.args.get('tier')
            form.tier.data = request.args.get('tier')
        if request.args.get('juego'):
            filtros['juego'] = request.args.get('juego')
            form.juego.data = request.args.get('juego')
        if request.args.get('puntuacion_min'):
            try:
                filtros['puntuacion_min'] = int(request.args.get('puntuacion_min'))
                form.puntuacion_min.data = int(request.args.get('puntuacion_min'))
            except ValueError:
                pass
        
        # Obtener personajes de la API
        exito, resultado = api_service.obtener_personajes(filtros)
        
        if exito:
            personajes = resultado.get('personajes', [])
            total = resultado.get('total', 0)
        else:
            flash(f'Error cargando personajes: {resultado}', 'error')
            personajes = []
            total = 0
        
        return render_template('personajes/listar.html',
                             personajes=personajes,
                             total=total,
                             form=form,
                             filtros=filtros,
                             titulo="Lista de Personajes")
    
    @app.route('/personajes/nuevo', methods=['GET', 'POST'])
    def crear_personaje():
        """Página para crear un nuevo personaje"""
        form = PersonajeForm()
        
        if form.validate_on_submit():
            # Preparar datos del formulario
            habilidades = []
            if form.habilidades.data:
                habilidades = [h.strip() for h in form.habilidades.data.split(',') if h.strip()]
            
            datos = {
                'nombre': form.nombre.data,
                'juego': form.juego.data,
                'tier': form.tier.data,
                'puntuacion': form.puntuacion.data,
                'descripcion': form.descripcion.data or '',
                'habilidades': habilidades
            }
            
            # Crear personaje via API
            exito, resultado = api_service.crear_personaje(datos)
            
            if exito:
                flash(f'¡Personaje "{datos["nombre"]}" creado exitosamente!', 'success')
                return redirect(url_for('listar_personajes'))
            else:
                flash(f'Error creando personaje: {resultado}', 'error')
        
        return render_template('personajes/crear.html',
                             form=form,
                             titulo="Crear Nuevo Personaje")
    
    @app.route('/personajes/<nombre>/editar', methods=['GET', 'POST'])
    def editar_personaje(nombre):
        """Página para editar un personaje existente"""
        form = PersonajeForm()
        
        if request.method == 'GET':
            # Cargar datos del personaje
            exito, resultado = api_service.obtener_personaje(nombre)
            if not exito:
                flash(f'Error cargando personaje: {resultado}', 'error')
                return redirect(url_for('listar_personajes'))
            
            personaje = resultado.get('personaje', {})
            
            # Llenar formulario con datos existentes
            form.nombre.data = personaje.get('nombre', '')
            form.juego.data = personaje.get('juego', '')
            form.tier.data = personaje.get('tier', 'A')
            form.puntuacion.data = personaje.get('puntuacion', 50)
            form.descripcion.data = personaje.get('descripcion', '')
            
            habilidades = personaje.get('habilidades', [])
            form.habilidades.data = ', '.join(habilidades) if habilidades else ''
        
        if form.validate_on_submit():
            # Preparar datos actualizados
            habilidades = []
            if form.habilidades.data:
                habilidades = [h.strip() for h in form.habilidades.data.split(',') if h.strip()]
            
            datos = {
                'nombre': form.nombre.data,
                'juego': form.juego.data,
                'tier': form.tier.data,
                'puntuacion': form.puntuacion.data,
                'descripcion': form.descripcion.data or '',
                'habilidades': habilidades
            }
            
            # Actualizar via API
            exito, resultado = api_service.actualizar_personaje(nombre, datos)
            
            if exito:
                flash(f'¡Personaje "{datos["nombre"]}" actualizado exitosamente!', 'success')
                return redirect(url_for('listar_personajes'))
            else:
                flash(f'Error actualizando personaje: {resultado}', 'error')
        
        return render_template('personajes/editar.html',
                             form=form,
                             nombre=nombre,
                             titulo=f"Editar {nombre}")
    
    @app.route('/personajes/<nombre>/eliminar', methods=['POST'])
    def eliminar_personaje(nombre):
        """Eliminar un personaje"""
        exito, resultado = api_service.eliminar_personaje(nombre)
        
        if exito:
            flash(f'¡Personaje "{nombre}" eliminado exitosamente!', 'success')
        else:
            flash(f'Error eliminando personaje: {resultado}', 'error')
        
        return redirect(url_for('listar_personajes'))
    
    @app.route('/armas')
    def listar_armas():
        """Página para listar todas las armas"""
        # Obtener armas de la API
        exito, resultado = api_service.obtener_armas()
        
        if exito:
            armas = resultado.get('armas', [])
            total = resultado.get('total', 0)
        else:
            flash(f'Error cargando armas: {resultado}', 'error')
            armas = []
            total = 0
        
        return render_template('armas/listar.html',
                             armas=armas,
                             total=total,
                             titulo="Lista de Armas")
    
    @app.route('/armas/nueva', methods=['GET', 'POST'])
    def crear_arma():
        """Página para crear una nueva arma"""
        form = ArmaForm()
        
        if form.validate_on_submit():
            datos = {
                'nombre': form.nombre.data,
                'tipo': form.tipo.data,
                'juego': form.juego.data,
                'tier': form.tier.data,
                'daño': form.daño.data,
                'rareza': form.rareza.data,
                'descripcion': form.descripcion.data or ''
            }
            
            # Crear arma via API
            exito, resultado = api_service.crear_arma(datos)
            
            if exito:
                flash(f'¡Arma "{datos["nombre"]}" creada exitosamente!', 'success')
                return redirect(url_for('listar_armas'))
            else:
                flash(f'Error creando arma: {resultado}', 'error')
        
        return render_template('armas/crear.html',
                             form=form,
                             titulo="Crear Nueva Arma")
    
    @app.route('/ranking')
    def ver_ranking():
        """Página del ranking completo"""
        exito, resultado = api_service.obtener_ranking()
        
        if exito:
            ranking_general = resultado.get('ranking_general', [])
            ranking_por_tier = resultado.get('ranking_por_tier', {})
        else:
            flash(f'Error cargando ranking: {resultado}', 'error')
            ranking_general = []
            ranking_por_tier = {}
        
        return render_template('ranking.html',
                             ranking_general=ranking_general,
                             ranking_por_tier=ranking_por_tier,
                             titulo="Ranking Completo")
    
    @app.route('/estadisticas')
    def ver_estadisticas():
        """Página de estadísticas detalladas"""
        exito, resultado = api_service.obtener_estadisticas()
        
        if exito:
            stats = resultado
        else:
            flash(f'Error cargando estadísticas: {resultado}', 'error')
            stats = {
                'totales': {'personajes': 0, 'armas': 0},
                'distribucion_por_tier': {},
                'promedio_puntuacion_por_tier': {}
            }
        
        return render_template('estadisticas.html',
                             stats=stats,
                             titulo="Estadísticas Detalladas")
    
    @app.route('/buscar')
    def buscar():
        """Página de búsqueda avanzada"""
        termino = request.args.get('q', '').strip()
        resultados = {'personajes': [], 'armas': [], 'total_resultados': 0}
        
        if termino:
            exito, resultado = api_service.buscar(termino)
            if exito:
                resultados = resultado
            else:
                flash(f'Error en búsqueda: {resultado}', 'error')
        
        return render_template('buscar.html',
                             termino=termino,
                             resultados=resultados,
                             titulo="Búsqueda Avanzada")
    
    @app.route('/demo-data', methods=['POST'])
    def crear_datos_demo():
        """Crear datos de ejemplo"""
        exito, resultado = api_service.crear_datos_demo()
        
        if exito:
            flash('¡Datos de ejemplo creados exitosamente!', 'success')
        else:
            flash(f'Error creando datos de ejemplo: {resultado}', 'error')
        
        return redirect(url_for('index'))
    
    @app.route('/api/personajes/mover-tier', methods=['POST'])
    def mover_personaje_tier():
        """API endpoint para mover personaje a otro tier (drag & drop)"""
        try:
            data = request.get_json()
            nombre = data.get('nombre')
            nuevo_tier = data.get('tier')
            
            if not nombre or not nuevo_tier:
                return jsonify({'error': 'Faltan parámetros requeridos'}), 400
            
            # Actualizar tier via API
            exito, resultado = api_service.actualizar_personaje(nombre, {'tier': nuevo_tier})
            
            if exito:
                return jsonify({'mensaje': f'Personaje movido a tier {nuevo_tier}', 'exito': True})
            else:
                return jsonify({'error': resultado, 'exito': False}), 400
                
        except Exception as e:
            return jsonify({'error': str(e), 'exito': False}), 500

# =============================================================================
# FUNCIÓN PRINCIPAL PARA CREAR LA APLICACIÓN COMPLETA
# =============================================================================

def crear_app_completa():
    """Crear la aplicación Flask frontend completa"""
    app = crear_app_frontend()
    crear_rutas(app)
    
    # Filtros personalizados para Jinja2
    @app.template_filter('tier_color')
    def tier_color(tier):
        """Filtro para asignar colores a los tiers"""
        colores = {
            'S': 'danger',   # Rojo
            'A': 'warning',  # Amarillo
            'B': 'success',  # Verde
            'C': 'info',     # Azul
            'D': 'secondary' # Gris
        }
        return colores.get(tier, 'secondary')
    
    @app.template_filter('tier_emoji')
    def tier_emoji(tier):
        """Filtro para asignar emojis a los tiers"""
        emojis = {
            'S': '🏆',
            'A': '⭐',
            'B': '👍',
            'C': '👌',
            'D': '👎'
        }
        return emojis.get(tier, '❓')
    
    return app

# =============================================================================
# PUNTO DE ENTRADA PRINCIPAL
# =============================================================================

if __name__ == '__main__':
    print("🌐 FRONTEND FLASK - TIERLIST DE PERSONAJES Y ARMAS")
    print("=" * 60)
    print("🐍 Stack completo en Python:")
    print("   - Backend: Flask + MongoEngine + MongoDB")
    print("   - Frontend: Flask + Jinja2 + WTForms") 
    print("   - Comunicación: API REST")
    print("=" * 60)
    
    try:
        app = crear_app_completa()
        
        print("\n🌐 PÁGINAS DISPONIBLES:")
        print("http://127.0.0.1:8000/                 - Dashboard principal")
        print("http://127.0.0.1:8000/personajes       - Lista de personajes")
        print("http://127.0.0.1:8000/personajes/nuevo - Crear personaje")
        print("http://127.0.0.1:8000/armas            - Lista de armas")
        print("http://127.0.0.1:8000/armas/nueva      - Crear arma")
        print("http://127.0.0.1:8000/ranking          - Ranking completo")
        print("http://127.0.0.1:8000/estadisticas     - Estadísticas detalladas")
        print("http://127.0.0.1:8000/buscar           - Búsqueda avanzada")
        
        print("\n🚀 Iniciando frontend en http://127.0.0.1:8000")
        print("💡 Asegúrate de que el backend esté ejecutándose en el puerto 5000")
        
        # Ejecutar en puerto diferente al backend
        app.run(debug=True, host='127.0.0.1', port=8000)
        
    except Exception as e:
        logger.error(f"❌ Error iniciando frontend: {e}")
        import traceback
        traceback.print_exc()