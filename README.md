# 🍀 EUROM

Generador de combinaciones de Euromillones basado en el histórico de sorteos. Aplicación web con criterios estadísticos (Hots, Colds, Equilibrado y Aleatorio), multiidioma (español, inglés, francés) y desplegada en Streamlit Cloud.

**Demo:** [https://eurom-generator.streamlit.app](https://eurom-generator.streamlit.app)

## ✨ Características

- **4 criterios de generación:**
  - 🔥 **Hots:** prioriza los números y estrellas más frecuentes del histórico (con un par/terna de alta afinidad estadística).
  - ❄️ **Colds:** prioriza los menos frecuentes.
  - ⚖️ **Equilibrado:** mezcla de Hots y Colds.
  - 🎲 **Aleatorio puro:** sin criterio estadístico.
- **Multiidioma:** español, inglés y francés.
- **Consulta del histórico:** por número de sorteos o por rango de fechas.
- **Filtro σ:** los criterios Hots y Colds usan un umbral de significación estadística (media ± 1.5σ).
- **Aviso de juego responsable:** modal al cargar la app.
- **Diseño limpio y coherente:** badges, tarjetas, botones verdes, fondo crema.

## 🛠️ Stack

- **Python 3.x**
- **Streamlit** (frontend)
- **Supabase** (PostgreSQL, BBDD remota)
- **python-dotenv** (gestión de secretos en local)

## 🚀 Ejecutar en local

### 1. Clonar el repositorio

```bash
git clone https://github.com/agardun/eurom-app.git
cd eurom-app