# 📦 GUÍA DE INSTALACIÓN DE MONGODB PARA WINDOWS
# ==============================================

## OPCIÓN 1: INSTALACIÓN MANUAL (RECOMENDADA)

### 1. Descargar MongoDB Community Server
1. Ve a: https://www.mongodb.com/try/download/community
2. Selecciona:
   - Version: Latest (8.0.x)
   - Platform: Windows x64
   - Package: msi
3. Descarga el archivo .msi

### 2. Instalar MongoDB
1. Ejecuta el archivo .msi descargado como Administrador
2. Sigue el asistente de instalación:
   - Service Configuration: "Install MongoDB as a Service" ✅
   - Service Name: MongoDB
   - Data Directory: C:\Program Files\MongoDB\Server\8.0\data\
   - Log Directory: C:\Program Files\MongoDB\Server\8.0\log\
3. Instala también MongoDB Compass (GUI opcional) ✅

### 3. Verificar Instalación
Abrir PowerShell como Administrador y ejecutar:
```powershell
mongod --version
mongo --version  # o mongosh --version para versiones nuevas
```

### 4. Iniciar MongoDB Service
```powershell
net start MongoDB
```

## OPCIÓN 2: USAR MONGODB ATLAS (CLOUD) 🌐

Si no puedes instalar MongoDB localmente:

1. Ve a: https://www.mongodb.com/atlas
2. Crea una cuenta gratuita
3. Crea un cluster gratuito (M0 Sandbox)
4. Obtén la cadena de conexión
5. Actualiza el código con la cadena de conexión

Ejemplo de conexión Atlas:
```python
connect(host="mongodb+srv://username:password@cluster.mongodb.net/tierlist_db")
```

## OPCIÓN 3: MONGODB PORTABLE (PARA ESTE DEMO)

Vamos a usar una versión simplificada que no requiere instalación del servicio.

## VERIFICACIÓN DE INSTALACIÓN

Una vez instalado, estos comandos deben funcionar:
```bash
mongod --version     # Servidor MongoDB
mongosh --version    # Cliente MongoDB Shell
```

## SIGUIENTE PASO

Después de la instalación, ejecutaremos:
```bash
python tierlist_orm_mongoengine.py
```