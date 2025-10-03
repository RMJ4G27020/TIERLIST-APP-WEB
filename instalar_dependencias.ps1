# Script de instalación para ORM MongoEngine
# Ejecutar este script antes de usar los ejemplos

echo "🚀 INSTALANDO DEPENDENCIAS PARA ORM MONGOENGINE"
echo "=" * 50

# Actualizar pip
python -m pip install --upgrade pip

echo "\n📦 Instalando Flask..."
pip install Flask==2.3.3

echo "\n📦 Instalando MongoEngine..."
pip install mongoengine==0.27.0

echo "\n📦 Instalando PyMongo..."
pip install pymongo==4.5.0

echo "\n📦 Instalando Flask-MongoEngine..."
pip install flask-mongoengine==1.0.0

echo "\n✅ INSTALACIÓN COMPLETADA"
echo "\n📋 PAQUETES INSTALADOS:"
echo "- Flask: Framework web para crear APIs REST"
echo "- MongoEngine: ORM para MongoDB en Python"
echo "- PyMongo: Driver oficial de MongoDB para Python"
echo "- Flask-MongoEngine: Integración entre Flask y MongoEngine"

echo "\n🔧 REQUISITOS DEL SISTEMA:"
echo "- MongoDB instalado y ejecutándose en localhost:27017"
echo "- Python 3.7 o superior"

echo "\n🎯 ARCHIVOS LISTOS PARA EJECUTAR:"
echo "- ejemplo_simple_orm.py: Ejemplo básico con los 3 puntos esenciales"
echo "- tierlist_orm_mongoengine.py: Aplicación Flask completa con API REST"