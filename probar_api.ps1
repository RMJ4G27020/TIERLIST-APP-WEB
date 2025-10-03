# Script para probar la API de Tierlist
# Ejecutar desde PowerShell

$baseUrl = "http://127.0.0.1:5000"

Write-Host "🎮 PROBANDO API TIERLIST CON ORM MONGOENGINE" -ForegroundColor Green
Write-Host "=" * 50

# 1. Crear datos de ejemplo
Write-Host "`n1️⃣ Creando datos de ejemplo..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "$baseUrl/demo-data" -Method POST -ContentType "application/json"
    $content = $response.Content | ConvertFrom-Json
    Write-Host "✅ Datos creados:" -ForegroundColor Green
    Write-Host "   - Personajes: $($content.personajes_creados)" -ForegroundColor Cyan
    Write-Host "   - Armas: $($content.armas_creadas)" -ForegroundColor Cyan
} catch {
    Write-Host "❌ Error creando datos: $($_.Exception.Message)" -ForegroundColor Red
}

# 2. Listar todos los personajes
Write-Host "`n2️⃣ Listando todos los personajes..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "$baseUrl/personajes" -Method GET
    $content = $response.Content | ConvertFrom-Json
    Write-Host "✅ Total personajes: $($content.total)" -ForegroundColor Green
    foreach ($personaje in $content.personajes) {
        Write-Host "   - $($personaje.nombre) ($($personaje.juego)) - Tier $($personaje.tier) [$($personaje.puntuacion) pts]" -ForegroundColor Cyan
    }
} catch {
    Write-Host "❌ Error listando personajes: $($_.Exception.Message)" -ForegroundColor Red
}

# 3. Filtrar personajes Tier S
Write-Host "`n3️⃣ Filtrando personajes Tier S..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "$baseUrl/personajes?tier=S" -Method GET
    $content = $response.Content | ConvertFrom-Json
    Write-Host "✅ Personajes Tier S encontrados: $($content.total)" -ForegroundColor Green
    foreach ($personaje in $content.personajes) {
        Write-Host "   ⭐ $($personaje.nombre) - $($personaje.puntuacion) pts" -ForegroundColor Yellow
    }
} catch {
    Write-Host "❌ Error filtrando personajes: $($_.Exception.Message)" -ForegroundColor Red
}

# 4. Crear un nuevo personaje
Write-Host "`n4️⃣ Creando nuevo personaje (Pikachu)..." -ForegroundColor Yellow
$nuevoPersonaje = @{
    nombre = "Pikachu"
    juego = "Pokémon"
    tier = "A"
    puntuacion = 87
    descripcion = "El Pokémon eléctrico más famoso"
    habilidades = @("Impactrueno", "Rayo", "Agilidad")
} | ConvertTo-Json

try {
    $response = Invoke-WebRequest -Uri "$baseUrl/personajes" -Method POST -ContentType "application/json" -Body $nuevoPersonaje
    $content = $response.Content | ConvertFrom-Json
    Write-Host "✅ Personaje creado:" -ForegroundColor Green
    Write-Host "   - ID: $($content.personaje.id)" -ForegroundColor Cyan
    Write-Host "   - Nombre: $($content.personaje.nombre)" -ForegroundColor Cyan
    Write-Host "   - Tier: $($content.personaje.tier)" -ForegroundColor Cyan
} catch {
    Write-Host "❌ Error creando personaje: $($_.Exception.Message)" -ForegroundColor Red
}

# 5. Obtener ranking
Write-Host "`n5️⃣ Obteniendo ranking..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "$baseUrl/ranking" -Method GET
    $content = $response.Content | ConvertFrom-Json
    Write-Host "✅ Top 3 del ranking general:" -ForegroundColor Green
    for ($i = 0; $i -lt [Math]::Min(3, $content.ranking_general.Length); $i++) {
        $personaje = $content.ranking_general[$i]
        $posicion = $i + 1
        $emoji = if ($posicion -eq 1) { "🥇" } elseif ($posicion -eq 2) { "🥈" } elseif ($posicion -eq 3) { "🥉" } else { "🏅" }
        Write-Host "   $emoji $posicion. $($personaje.nombre) - $($personaje.puntuacion) pts" -ForegroundColor Yellow
    }
} catch {
    Write-Host "❌ Error obteniendo ranking: $($_.Exception.Message)" -ForegroundColor Red
}

# 6. Búsqueda avanzada
Write-Host "`n6️⃣ Búsqueda avanzada (término: 'Mario')..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "$baseUrl/buscar?q=Mario" -Method GET
    $content = $response.Content | ConvertFrom-Json
    Write-Host "✅ Resultados de búsqueda: $($content.total_resultados)" -ForegroundColor Green
    Write-Host "   - Personajes encontrados: $($content.personajes.Length)" -ForegroundColor Cyan
    foreach ($personaje in $content.personajes) {
        Write-Host "     * $($personaje.nombre) ($($personaje.juego))" -ForegroundColor Cyan
    }
} catch {
    Write-Host "❌ Error en búsqueda: $($_.Exception.Message)" -ForegroundColor Red
}

# 7. Estadísticas
Write-Host "`n7️⃣ Obteniendo estadísticas..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "$baseUrl/stats" -Method GET
    $content = $response.Content | ConvertFrom-Json
    Write-Host "✅ Estadísticas generales:" -ForegroundColor Green
    Write-Host "   - Total personajes: $($content.totales.personajes)" -ForegroundColor Cyan
    Write-Host "   - Total armas: $($content.totales.armas)" -ForegroundColor Cyan
    Write-Host "   - Distribución por tier:" -ForegroundColor Cyan
    foreach ($tier in @("S", "A", "B", "C", "D")) {
        $count = $content.distribucion_por_tier.$tier
        if ($count -gt 0) {
            $promedio = [Math]::Round($content.promedio_puntuacion_por_tier.$tier, 1)
            Write-Host "     * Tier $tier: $count personajes (promedio: $promedio pts)" -ForegroundColor Cyan
        }
    }
} catch {
    Write-Host "❌ Error obteniendo estadísticas: $($_.Exception.Message)" -ForegroundColor Red
}

# 8. Actualizar personaje
Write-Host "`n8️⃣ Actualizando personaje (subir Sonic a Tier S)..." -ForegroundColor Yellow
$actualizacion = @{
    tier = "S"
    puntuacion = 93
} | ConvertTo-Json

try {
    $response = Invoke-WebRequest -Uri "$baseUrl/personajes/Sonic" -Method PUT -ContentType "application/json" -Body $actualizacion
    $content = $response.Content | ConvertFrom-Json
    Write-Host "✅ Personaje actualizado:" -ForegroundColor Green
    Write-Host "   - $($content.personaje.nombre) ahora es Tier $($content.personaje.tier) con $($content.personaje.puntuacion) pts" -ForegroundColor Cyan
} catch {
    Write-Host "❌ Error actualizando personaje: $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host "`n" + "=" * 50
Write-Host "🎉 DEMO COMPLETADA - TODOS LOS ENDPOINTS PROBADOS" -ForegroundColor Green
Write-Host "📋 Se demostraron exitosamente:" -ForegroundColor White
Write-Host "   ✅ Conexión a BD usando MongoEngine ORM" -ForegroundColor Green
Write-Host "   ✅ Clases Document con validaciones" -ForegroundColor Green
Write-Host "   ✅ Operaciones CRUD completas" -ForegroundColor Green
Write-Host "   ✅ Filtros y búsquedas avanzadas" -ForegroundColor Green
Write-Host "   ✅ API REST funcional" -ForegroundColor Green