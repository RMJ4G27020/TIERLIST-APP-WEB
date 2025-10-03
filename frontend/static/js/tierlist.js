/* =============================================================================
   TIERLIST GAMING - JAVASCRIPT FUNCIONALIDADES
   Sistema completo para ranking de personajes y armas en videojuegos
   Stack: Python Flask + MongoEngine + Bootstrap 5
   ============================================================================= */

// Configuración global
const CONFIG = {
    API_BASE_URL: 'http://127.0.0.1:5000',
    ANIMATION_DURATION: 300,
    DEBOUNCE_DELAY: 500,
    TIER_COLORS: {
        'S': '#ff4757',
        'A': '#ff9800', 
        'B': '#4caf50',
        'C': '#2196f3',
        'D': '#607d8b'
    },
    TIER_EMOJIS: {
        'S': '🏆',
        'A': '⭐',
        'B': '👍', 
        'C': '👌',
        'D': '👎'
    },
    RAREZA_EMOJIS: {
        'Legendario': '💎',
        'Épico': '🔮',
        'Raro': '⭐',
        'Común': '⚪'
    }
};

// =============================================================================
// UTILIDADES GENERALES
// =============================================================================

class Utils {
    // Debounce para optimizar búsquedas
    static debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }

    // Formatear números con separadores
    static formatNumber(num) {
        return new Intl.NumberFormat('es-ES').format(num);
    }

    // Obtener color del tier
    static getTierColor(tier) {
        return CONFIG.TIER_COLORS[tier] || '#6c757d';
    }

    // Obtener emoji del tier
    static getTierEmoji(tier) {
        return CONFIG.TIER_EMOJIS[tier] || '❓';
    }

    // Obtener emoji de rareza
    static getRarezaEmoji(rareza) {
        return CONFIG.RAREZA_EMOJIS[rareza] || '⚪';
    }

    // Mostrar notificación toast
    static showToast(message, type = 'info') {
        const toastContainer = document.getElementById('toast-container') || this.createToastContainer();
        const toast = this.createToast(message, type);
        toastContainer.appendChild(toast);
        
        const bsToast = new bootstrap.Toast(toast);
        bsToast.show();
        
        toast.addEventListener('hidden.bs.toast', () => {
            toast.remove();
        });
    }

    static createToastContainer() {
        const container = document.createElement('div');
        container.id = 'toast-container';
        container.className = 'toast-container position-fixed top-0 end-0 p-3';
        container.style.zIndex = '1050';
        document.body.appendChild(container);
        return container;
    }

    static createToast(message, type) {
        const iconMap = {
            'success': 'bi-check-circle-fill',
            'error': 'bi-exclamation-triangle-fill',
            'warning': 'bi-exclamation-triangle-fill',
            'info': 'bi-info-circle-fill'
        };

        const colorMap = {
            'success': 'text-success',
            'error': 'text-danger', 
            'warning': 'text-warning',
            'info': 'text-info'
        };

        const toast = document.createElement('div');
        toast.className = 'toast';
        toast.setAttribute('role', 'alert');
        toast.innerHTML = `
            <div class="toast-header">
                <i class="bi ${iconMap[type]} ${colorMap[type]} me-2"></i>
                <strong class="me-auto">Tierlist Gaming</strong>
                <small class="text-muted">ahora</small>
                <button type="button" class="btn-close" data-bs-dismiss="toast"></button>
            </div>
            <div class="toast-body">
                ${message}
            </div>
        `;
        return toast;
    }

    // Validar formularios
    static validateForm(formElement) {
        const inputs = formElement.querySelectorAll('input[required], select[required], textarea[required]');
        let isValid = true;

        inputs.forEach(input => {
            if (!input.value.trim()) {
                this.setFieldError(input, 'Este campo es requerido');
                isValid = false;
            } else {
                this.clearFieldError(input);
            }
        });

        return isValid;
    }

    static setFieldError(field, message) {
        field.classList.add('is-invalid');
        let feedback = field.parentNode.querySelector('.invalid-feedback');
        if (!feedback) {
            feedback = document.createElement('div');
            feedback.className = 'invalid-feedback';
            field.parentNode.appendChild(feedback);
        }
        feedback.textContent = message;
    }

    static clearFieldError(field) {
        field.classList.remove('is-invalid');
        const feedback = field.parentNode.querySelector('.invalid-feedback');
        if (feedback) {
            feedback.remove();
        }
    }

    // Loading overlay
    static showLoading() {
        const overlay = document.createElement('div');
        overlay.id = 'loading-overlay';
        overlay.className = 'loading-overlay';
        overlay.innerHTML = `
            <div class="text-center">
                <div class="spinner-border" role="status" style="width: 3rem; height: 3rem;">
                    <span class="visually-hidden">Cargando...</span>
                </div>
                <div class="mt-3">
                    <strong>Cargando...</strong>
                </div>
            </div>
        `;
        document.body.appendChild(overlay);
    }

    static hideLoading() {
        const overlay = document.getElementById('loading-overlay');
        if (overlay) {
            overlay.remove();
        }
    }
}

// =============================================================================
// SERVICIO API PARA COMUNICACIÓN CON BACKEND
// =============================================================================

class APIService {
    constructor(baseUrl = CONFIG.API_BASE_URL) {
        this.baseUrl = baseUrl;
    }

    async request(endpoint, options = {}) {
        try {
            const url = `${this.baseUrl}${endpoint}`;
            const config = {
                headers: {
                    'Content-Type': 'application/json',
                    ...options.headers
                },
                ...options
            };

            const response = await fetch(url, config);
            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || `HTTP ${response.status}`);
            }

            return { success: true, data };
        } catch (error) {
            console.error('API Error:', error);
            return { success: false, error: error.message };
        }
    }

    // Métodos específicos
    async getPersonajes(filtros = {}) {
        const params = new URLSearchParams(filtros);
        return this.request(`/personajes?${params}`);
    }

    async createPersonaje(data) {
        return this.request('/personajes', {
            method: 'POST',
            body: JSON.stringify(data)
        });
    }

    async updatePersonaje(nombre, data) {
        return this.request(`/personajes/${encodeURIComponent(nombre)}`, {
            method: 'PUT',
            body: JSON.stringify(data)
        });
    }

    async deletePersonaje(nombre) {
        return this.request(`/personajes/${encodeURIComponent(nombre)}`, {
            method: 'DELETE'
        });
    }

    async getArmas(filtros = {}) {
        const params = new URLSearchParams(filtros);
        return this.request(`/armas?${params}`);
    }

    async createArma(data) {
        return this.request('/armas', {
            method: 'POST',
            body: JSON.stringify(data)
        });
    }

    async getRanking() {
        return this.request('/ranking');
    }

    async getStats() {
        return this.request('/stats');
    }

    async search(query) {
        return this.request(`/buscar?q=${encodeURIComponent(query)}`);
    }

    async createDemoData() {
        return this.request('/demo-data', { method: 'POST' });
    }
}

// =============================================================================
// GESTIÓN DE PERSONAJES
// =============================================================================

class PersonajeManager {
    constructor() {
        this.api = new APIService();
        this.initEventListeners();
    }

    initEventListeners() {
        // Formulario de filtros
        const filtroForm = document.getElementById('filtro-form');
        if (filtroForm) {
            filtroForm.addEventListener('submit', (e) => this.handleFiltros(e));
        }

        // Búsqueda en tiempo real
        const searchInput = document.querySelector('input[name="q"]');
        if (searchInput) {
            searchInput.addEventListener('input', 
                Utils.debounce((e) => this.handleSearch(e.target.value), CONFIG.DEBOUNCE_DELAY)
            );
        }

        // Botones de eliminación
        document.addEventListener('click', (e) => {
            if (e.target.matches('.btn-eliminar-personaje')) {
                this.handleEliminar(e);
            }
        });
    }

    async handleFiltros(e) {
        e.preventDefault();
        const formData = new FormData(e.target);
        const filtros = Object.fromEntries(formData.entries());
        
        Utils.showLoading();
        const result = await this.api.getPersonajes(filtros);
        Utils.hideLoading();

        if (result.success) {
            this.renderPersonajes(result.data.personajes);
            Utils.showToast(`Se encontraron ${result.data.total} personajes`, 'success');
        } else {
            Utils.showToast(`Error al filtrar: ${result.error}`, 'error');
        }
    }

    async handleSearch(query) {
        if (query.length < 2) return;

        const result = await this.api.search(query);
        if (result.success) {
            this.renderPersonajes(result.data.personajes);
        }
    }

    async handleEliminar(e) {
        e.preventDefault();
        const nombre = e.target.dataset.nombre;
        
        if (!confirm(`¿Estás seguro de eliminar a ${nombre}?`)) {
            return;
        }

        Utils.showLoading();
        const result = await this.api.deletePersonaje(nombre);
        Utils.hideLoading();

        if (result.success) {
            e.target.closest('.col-lg-4, .col-md-6').remove();
            Utils.showToast(`${nombre} eliminado correctamente`, 'success');
        } else {
            Utils.showToast(`Error al eliminar: ${result.error}`, 'error');
        }
    }

    renderPersonajes(personajes) {
        const container = document.getElementById('personajes-container');
        if (!container) return;

        if (personajes.length === 0) {
            container.innerHTML = this.getEmptyState();
            return;
        }

        container.innerHTML = personajes.map(p => this.getPersonajeCard(p)).join('');
        this.animateCards();
    }

    getPersonajeCard(personaje) {
        return `
            <div class="col-lg-4 col-md-6">
                <div class="card h-100 personaje-card">
                    <div class="card-header bg-${this.getTierBootstrapColor(personaje.tier)} text-white">
                        <div class="d-flex justify-content-between align-items-center">
                            <h5 class="card-title mb-0">
                                ${Utils.getTierEmoji(personaje.tier)} ${personaje.nombre}
                            </h5>
                            <div class="dropdown">
                                <button class="btn btn-sm btn-outline-light" type="button" data-bs-toggle="dropdown">
                                    <i class="bi bi-three-dots-vertical"></i>
                                </button>
                                <ul class="dropdown-menu">
                                    <li><a class="dropdown-item" href="/personajes/${personaje.nombre}/editar">
                                        <i class="bi bi-pencil"></i> Editar
                                    </a></li>
                                    <li><hr class="dropdown-divider"></li>
                                    <li><button class="dropdown-item text-danger btn-eliminar-personaje" 
                                               data-nombre="${personaje.nombre}">
                                        <i class="bi bi-trash"></i> Eliminar
                                    </button></li>
                                </ul>
                            </div>
                        </div>
                    </div>
                    <div class="card-body">
                        <div class="mb-3">
                            <div class="row">
                                <div class="col-6">
                                    <small class="text-muted">Juego:</small>
                                    <div class="fw-bold">${personaje.juego}</div>
                                </div>
                                <div class="col-6">
                                    <small class="text-muted">Tier:</small>
                                    <div>
                                        <span class="badge bg-${this.getTierBootstrapColor(personaje.tier)}">
                                            ${Utils.getTierEmoji(personaje.tier)} ${personaje.tier}
                                        </span>
                                    </div>
                                </div>
                            </div>
                        </div>
                        <div class="mb-3">
                            <div class="d-flex justify-content-between align-items-center mb-1">
                                <small class="text-muted">Puntuación:</small>
                                <span class="fw-bold">${personaje.puntuacion}/100</span>
                            </div>
                            <div class="progress">
                                <div class="progress-bar bg-${this.getTierBootstrapColor(personaje.tier)}" 
                                     style="width: ${personaje.puntuacion}%"></div>
                            </div>
                        </div>
                        ${personaje.descripcion ? `
                            <div class="mb-3">
                                <small class="text-muted">Descripción:</small>
                                <p class="small mb-0">${personaje.descripcion}</p>
                            </div>
                        ` : ''}
                        ${personaje.habilidades && personaje.habilidades.length > 0 ? `
                            <div class="mb-3">
                                <small class="text-muted">Habilidades:</small>
                                <div class="mt-1">
                                    ${personaje.habilidades.map(h => 
                                        `<span class="badge bg-light text-dark me-1 mb-1">${h}</span>`
                                    ).join('')}
                                </div>
                            </div>
                        ` : ''}
                    </div>
                    <div class="card-footer">
                        <div class="d-flex justify-content-between">
                            <button class="btn btn-sm btn-outline-primary" onclick="mostrarDetalles('${personaje.nombre}')">
                                <i class="bi bi-eye"></i> Detalles
                            </button>
                            <a href="/personajes/${personaje.nombre}/editar" class="btn btn-sm btn-primary">
                                <i class="bi bi-pencil"></i> Editar
                            </a>
                        </div>
                    </div>
                </div>
            </div>
        `;
    }

    getTierBootstrapColor(tier) {
        const colorMap = {
            'S': 'danger',
            'A': 'warning',
            'B': 'success', 
            'C': 'info',
            'D': 'secondary'
        };
        return colorMap[tier] || 'secondary';
    }

    getEmptyState() {
        return `
            <div class="col-12">
                <div class="text-center py-5">
                    <i class="bi bi-person-x display-1 text-muted"></i>
                    <h3 class="mt-3">No se encontraron personajes</h3>
                    <p class="text-muted">No hay personajes que coincidan con los criterios de búsqueda.</p>
                    <a href="/personajes/nuevo" class="btn btn-primary">
                        <i class="bi bi-plus-circle"></i> Crear personaje
                    </a>
                </div>
            </div>
        `;
    }

    animateCards() {
        const cards = document.querySelectorAll('.personaje-card');
        cards.forEach((card, index) => {
            card.style.opacity = '0';
            card.style.transform = 'translateY(20px)';
            setTimeout(() => {
                card.style.transition = 'all 0.3s ease';
                card.style.opacity = '1';
                card.style.transform = 'translateY(0)';
            }, index * 50);
        });
    }
}

// =============================================================================
// GESTIÓN DE FORMULARIOS CON VISTA PREVIA
// =============================================================================

class FormManager {
    constructor() {
        this.initFormValidation();
        this.initPreviewUpdates();
    }

    initFormValidation() {
        const forms = document.querySelectorAll('form[novalidate]');
        forms.forEach(form => {
            form.addEventListener('submit', (e) => {
                if (!Utils.validateForm(form)) {
                    e.preventDefault();
                    Utils.showToast('Por favor corrige los errores en el formulario', 'error');
                }
            });
        });
    }

    initPreviewUpdates() {
        // Escuchar cambios en formularios de personajes y armas
        const inputs = document.querySelectorAll('#nombre, #juego, #tier, #puntuacionInput, #tipo, #dañoInput, #rareza');
        inputs.forEach(input => {
            input.addEventListener('input', this.updatePreview.bind(this));
            input.addEventListener('change', this.updatePreview.bind(this));
        });
    }

    updatePreview() {
        // Esta función se sobrescribe en las páginas específicas
        if (window.actualizarVisualizacion) {
            window.actualizarVisualizacion();
        }
    }
}

// =============================================================================
// GESTIÓN DEL DASHBOARD
// =============================================================================

class DashboardManager {
    constructor() {
        this.api = new APIService();
        this.initDashboard();
    }

    async initDashboard() {
        await this.loadStats();
        await this.loadRecentActivity();
        this.initRefreshButton();
    }

    async loadStats() {
        const result = await this.api.getStats();
        if (result.success) {
            this.updateStatsCards(result.data);
            this.updateCharts(result.data);
        }
    }

    updateStatsCards(stats) {
        const elements = {
            'personajes-count': stats.totales?.personajes || 0,
            'armas-count': stats.totales?.armas || 0,
            'tier-s-count': stats.distribucion_por_tier?.S || 0,
            'promedio-general': stats.promedio_puntuacion_general?.toFixed(1) || '0.0'
        };

        Object.entries(elements).forEach(([id, value]) => {
            const element = document.getElementById(id);
            if (element) {
                this.animateNumber(element, value);
            }
        });
    }

    animateNumber(element, targetValue) {
        const duration = 1000;
        const startValue = parseInt(element.textContent) || 0;
        const difference = targetValue - startValue;
        const startTime = performance.now();

        const updateNumber = (currentTime) => {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);
            const currentValue = Math.floor(startValue + (difference * progress));
            
            element.textContent = currentValue;
            
            if (progress < 1) {
                requestAnimationFrame(updateNumber);
            } else {
                element.textContent = targetValue;
            }
        };

        requestAnimationFrame(updateNumber);
    }

    updateCharts(stats) {
        // Implementar gráficos si se necesitan
        console.log('Stats para gráficos:', stats);
    }

    async loadRecentActivity() {
        // Cargar actividad reciente
        const rankingResult = await this.api.getRanking();
        if (rankingResult.success) {
            this.updateRecentActivity(rankingResult.data);
        }
    }

    updateRecentActivity(data) {
        const container = document.getElementById('recent-activity');
        if (!container || !data.ranking_general) return;

        const recentItems = data.ranking_general.slice(0, 5);
        container.innerHTML = recentItems.map(item => `
            <div class="list-group-item">
                <div class="d-flex justify-content-between align-items-center">
                    <div>
                        <strong>${item.nombre}</strong>
                        <small class="text-muted d-block">${item.juego}</small>
                    </div>
                    <span class="badge bg-${this.getTierBootstrapColor(item.tier)}">
                        ${Utils.getTierEmoji(item.tier)} ${item.tier}
                    </span>
                </div>
            </div>
        `).join('');
    }

    getTierBootstrapColor(tier) {
        const colorMap = {
            'S': 'danger',
            'A': 'warning',
            'B': 'success',
            'C': 'info', 
            'D': 'secondary'
        };
        return colorMap[tier] || 'secondary';
    }

    initRefreshButton() {
        const refreshBtn = document.getElementById('refresh-dashboard');
        if (refreshBtn) {
            refreshBtn.addEventListener('click', () => {
                Utils.showLoading();
                this.initDashboard().finally(() => {
                    Utils.hideLoading();
                    Utils.showToast('Dashboard actualizado', 'success');
                });
            });
        }
    }
}

// =============================================================================
// GESTIÓN DE BÚSQUEDA AVANZADA
// =============================================================================

class SearchManager {
    constructor() {
        this.api = new APIService();
        this.initSearchForm();
    }

    initSearchForm() {
        const searchForm = document.getElementById('search-form');
        const searchInput = document.querySelector('input[name="q"]');

        if (searchInput) {
            searchInput.addEventListener('input', 
                Utils.debounce((e) => this.performSearch(e.target.value), CONFIG.DEBOUNCE_DELAY)
            );
        }

        if (searchForm) {
            searchForm.addEventListener('submit', (e) => {
                e.preventDefault();
                const query = new FormData(e.target).get('q');
                this.performSearch(query);
            });
        }
    }

    async performSearch(query) {
        if (!query || query.length < 2) {
            this.clearResults();
            return;
        }

        const container = document.getElementById('search-results');
        if (container) {
            container.innerHTML = '<div class="text-center"><div class="spinner-border"></div></div>';
        }

        const result = await this.api.search(query);
        
        if (result.success) {
            this.displayResults(result.data);
        } else {
            this.displayError(result.error);
        }
    }

    displayResults(data) {
        const container = document.getElementById('search-results');
        if (!container) return;

        if (data.total_resultados === 0) {
            container.innerHTML = this.getNoResultsHTML();
            return;
        }

        const html = `
            <div class="row">
                <div class="col-12 mb-3">
                    <h5>Resultados de búsqueda (${data.total_resultados})</h5>
                </div>
                ${data.personajes.length > 0 ? `
                    <div class="col-md-6">
                        <h6><i class="bi bi-people-fill"></i> Personajes (${data.personajes.length})</h6>
                        <div class="list-group">
                            ${data.personajes.map(p => this.getPersonajeResultHTML(p)).join('')}
                        </div>
                    </div>
                ` : ''}
                ${data.armas.length > 0 ? `
                    <div class="col-md-6">
                        <h6><i class="bi bi-shield-fill"></i> Armas (${data.armas.length})</h6>
                        <div class="list-group">
                            ${data.armas.map(a => this.getArmaResultHTML(a)).join('')}
                        </div>
                    </div>
                ` : ''}
            </div>
        `;

        container.innerHTML = html;
    }

    getPersonajeResultHTML(personaje) {
        return `
            <div class="list-group-item">
                <div class="d-flex justify-content-between align-items-center">
                    <div>
                        <h6 class="mb-1">${personaje.nombre}</h6>
                        <small class="text-muted">${personaje.juego}</small>
                    </div>
                    <div>
                        <span class="badge bg-${this.getTierBootstrapColor(personaje.tier)}">
                            ${Utils.getTierEmoji(personaje.tier)} ${personaje.tier}
                        </span>
                        <div class="text-end mt-1">
                            <small class="text-muted">${personaje.puntuacion}/100</small>
                        </div>
                    </div>
                </div>
            </div>
        `;
    }

    getArmaResultHTML(arma) {
        return `
            <div class="list-group-item">
                <div class="d-flex justify-content-between align-items-center">
                    <div>
                        <h6 class="mb-1">${arma.nombre}</h6>
                        <small class="text-muted">${arma.tipo} - ${arma.juego}</small>
                    </div>
                    <div>
                        <span class="badge bg-${this.getTierBootstrapColor(arma.tier)}">
                            ${Utils.getTierEmoji(arma.tier)} ${arma.tier}
                        </span>
                        <div class="text-end mt-1">
                            <small class="text-muted">${arma.daño} pts</small>
                        </div>
                    </div>
                </div>
            </div>
        `;
    }

    getTierBootstrapColor(tier) {
        const colorMap = {
            'S': 'danger',
            'A': 'warning',
            'B': 'success',
            'C': 'info',
            'D': 'secondary'
        };
        return colorMap[tier] || 'secondary';
    }

    getNoResultsHTML() {
        return `
            <div class="text-center py-4">
                <i class="bi bi-search display-4 text-muted"></i>
                <h4 class="mt-3">No se encontraron resultados</h4>
                <p class="text-muted">Intenta con otros términos de búsqueda</p>
            </div>
        `;
    }

    displayError(error) {
        const container = document.getElementById('search-results');
        if (container) {
            container.innerHTML = `
                <div class="alert alert-danger">
                    <i class="bi bi-exclamation-triangle"></i>
                    Error en la búsqueda: ${error}
                </div>
            `;
        }
    }

    clearResults() {
        const container = document.getElementById('search-results');
        if (container) {
            container.innerHTML = '';
        }
    }
}

// =============================================================================
// INICIALIZACIÓN GLOBAL
// =============================================================================

document.addEventListener('DOMContentLoaded', function() {
    console.log('🎮 Tierlist Gaming - Frontend Iniciado');
    
    // Inicializar componentes según la página
    const page = document.body.dataset.page || '';
    
    // Componentes globales
    const formManager = new FormManager();
    
    // Componentes específicos por página
    if (page === 'dashboard' || window.location.pathname === '/') {
        new DashboardManager();
    }
    
    if (page === 'personajes' || window.location.pathname.includes('/personajes')) {
        new PersonajeManager();
    }
    
    if (page === 'buscar' || window.location.pathname.includes('/buscar')) {
        new SearchManager();
    }
    
    // Funciones globales para compatibilidad
    window.mostrarDetalles = function(nombre) {
        Utils.showToast(`Mostrando detalles de ${nombre}`, 'info');
        // Implementar modal de detalles
    };
    
    window.Utils = Utils;
    window.APIService = APIService;
    
    // Confirmar carga
    Utils.showToast('Sistema iniciado correctamente', 'success');
});

// =============================================================================
// EXPORT PARA MÓDULOS
// =============================================================================

if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        Utils,
        APIService,
        PersonajeManager,
        FormManager,
        DashboardManager,
        SearchManager
    };
}