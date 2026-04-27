# Test de Inteligencias Múltiples

Aplicación web con Flask + SQLite. Los resultados se guardan en una base de datos real accesible desde cualquier dispositivo.

---

## Estructura del proyecto

```
test-inteligencias/
├── app.py               ← servidor Flask
├── requirements.txt     ← dependencias Python
├── Procfile             ← para Railway y Render
├── .gitignore
└── templates/
    └── index.html       ← el test completo
```

---

## Opción A — Subir a Railway (recomendado)

1. Crea una cuenta gratuita en https://railway.app
2. Instala Git si no lo tienes: https://git-scm.com
3. Abre una terminal en la carpeta del proyecto y ejecuta:

```bash
git init
git add .
git commit -m "primer commit"
```

4. En Railway: New Project → Deploy from GitHub repo
5. Conecta tu repositorio de GitHub con el código
6. Railway detecta el Procfile automáticamente y despliega
7. Te da una URL pública tipo: https://tu-app.railway.app

---

## Opción B — Subir a Render

1. Crea una cuenta gratuita en https://render.com
2. Sube el código a GitHub igual que arriba
3. En Render: New → Web Service → conecta tu repo
4. Configuración:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
5. Render despliega y te da una URL pública

---

## Probar en tu computadora primero

```bash
pip install flask flask-cors gunicorn
python app.py
```

Abre http://localhost:5000 en tu navegador.

---

## Base de datos

El archivo `test.db` se crea automáticamente al iniciar.  
Tabla: `resultados` con columnas: id, nombre, fecha, total_v, resultados (JSON).

### Ver los datos directamente

```bash
sqlite3 test.db
SELECT nombre, fecha, total_v FROM resultados;
.quit
```
