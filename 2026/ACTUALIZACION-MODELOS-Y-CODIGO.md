# Guía de actualización 2026 → 2027: código, SDKs y modelos recientes

Los 31 videos de la primera iteración de **AI Native Dev** siguen vigentes en fundamentos, arquitectura y flujo de trabajo. Este documento resume qué actualizamos en el código de referencia (`2026/week1` a `2026/week4`) y cómo encajan los modelos actuales cuando desarrollas con agentes hoy.

---

## 1. Qué cambió en el código frente a los videos

| Componente | En el video original | En el repositorio actualizado |
| :--- | :--- | :--- |
| **SDK de Google en JS/TS** (`TraveLens`, `Rent-My-Gear`) | `@google/generative-ai` (deprecado) | `@google/genai` (`new GoogleGenAI({ apiKey })`) |
| **Modelo de texto y JSON** (`PawsMatch`, `TraveLens`, `TraderPulse`) | `gemini-2.0-flash` / `gemini-3-flash-preview` | `gemini-3.8-flash` (configurable vía `GEMINI_MODEL`) |
| **Modelo de imágenes** (`Rent-My-Gear`) | `gemini-2.0-flash-exp` (retirado) | `gemini-nano-banana-2.1` (configurable vía `GEMINI_IMAGE_MODEL`) |
| **Salida estructurada** (`PawsMatch`, `TraderPulse`) | Limpieza manual de bloques Markdown | `response_mime_type="application/json"` + `response_schema` con Pydantic |
| **Entorno Docker y Node** (`TraderPulse`) | `node:18-alpine` / `node:20-alpine` | `node:22-alpine`, que piden Next.js 16, Vite 8 y Vitest (4 en TraderPulse y Rent-My-Gear, 5 en PawsMatch) |
| **Variables de entorno** | Sin plantilla en algunos proyectos | `.env.example` incluido en las 4 semanas y modo demo cuando falta API key |

---

## 2. Panorama de modelos recientes (2026–2027)

En la Unidad 1 los videos mencionan la generación que existía al grabar el curso (Gemini 3 Pro, Claude Opus 4.5, GPT-5.2). El principio de ingeniería no cambia —tú controlas el contexto, el contrato y las pruebas—, pero la generación actual de modelos cambia la velocidad, el costo y el tamaño de tarea que puedes delegar en una sola corrida:

| Familia / Modelo | Perfil técnico | Cuándo conviene usarlo en este curso |
| :--- | :--- | :--- |
| **Gemini 3.8 Flash** (`gemini-3.8-flash`) | Baja latencia, salida JSON estructurada confiable y excelente relación costo/velocidad. | Llamadas en tiempo real dentro de tus apps (`TraveLens`, `TraderPulse`, generación masiva de datos en `PawsMatch`). |
| **Nano Banana 2.1** (`gemini-nano-banana-2.1`) | Generación y edición de imagen nativa de alta fidelidad. | Activos visuales bajo demanda en `Rent-My-Gear` (`imageService.ts`) y prototipos con contenido visual. |
| **Neon** (Gemini 4 Neon) | Modelo multimodal de frontera para desarrollo agéntico, planificación de múltiples archivos y contexto extenso. | Refactorizaciones entre módulos, revisión arquitectónica y diseño de planes antes de tocar código. |
| **Argon** | Variante orientada a razonamiento profundo y verificación rigurosa sobre código complejo o especificaciones largas. | Depuración de bugs difíciles, diseño de suites de pruebas (Unidad 3) y auditoría de contratos backend/frontend. |
| **Carbon** | Perfil equilibrado para ejecución diaria de tareas de ingeniería con buena velocidad y precisión sostenida. | Implementación iterativa de componentes, endpoints y correcciones durante el SDLC (Unidad 2). |
| **Hydrogen** | Modelo ligero de respuesta muy rápida y bajo costo por token. | Tareas repetitivas de alto volumen: clasificación, extracción de campos, autocompletado y scripts auxiliares. |
| **Opus 5.5** (Claude) | Modelo de frontera para arquitectura, razonamiento largo en código y sesiones complejas de terminal. | Sesiones largas en Claude Code para diseñar sistemas, escribir specs y revisar PRs críticos. |
| **Sol 6.2** | Generación reciente orientada a ejecución de código, herramientas y seguimiento estricto de instrucciones. | Flujos agénticos con múltiples herramientas, generación de pruebas y automatización de despliegues (Unidad 4). |

### Regla práctica para no quedar atado a un modelo
1. **Nunca fijes el nombre del modelo en cinco archivos distintos.** Léelo siempre desde una variable de entorno (`GEMINI_MODEL`, `GEMINI_IMAGE_MODEL`) con un valor por defecto claro.
2. **Separa el *Engine* del *Harness*.** El modelo razona; tu repositorio, tus tests y tu `AGENTS.md` verifican. Si cambias de `Carbon` a `Neon`, de `Claude Opus 5.5` a `GPT-6.2 Sol` o de `Hydrogen` a `gemini-3.8-flash`, tus pruebas deben seguir siendo el juez.
3. **Usa el modelo adecuado para cada etapa:** modelos ligeros (`Hydrogen`, `gemini-3.8-flash`) dentro de la aplicación en producción; modelos de razonamiento (`Neon`, `Argon`, `Claude Opus 5.5`, `GPT-6.2 Sol`) en tu entorno de desarrollo para planear, implementar y verificar.

---

## 3. Setup rápido sin fricción

```bash
# Requisitos base recomendados
node -v   # >= 22.x
python3 --version  # >= 3.12
```

1. Copia el `.env.example` del proyecto que estés trabajando a `.env.local` (Next.js) o `.env` (Python/FastAPI).
2. Si todavía no tienes una API key activa, los proyectos arrancan igual y se pueden probar sin gastar cuota: `PawsMatch` trae sus perfiles ya generados, `TraveLens` muestra destinos de ejemplo cuando falta la llave de Unsplash (el plan con IA queda vacío hasta que agregues `GEMINI_API_KEY`) y `TraderPulse` devuelve un sentimiento simulado.
3. Antes de enviar tu repositorio al auto-grader del campus, corre siempre:
   - `npm run lint` y `npm run build`
   - `npm test` (en las 4 apps corre Vitest una vez; en PawsMatch pasa aunque todavía no tengas pruebas)
   - Revisa la guía práctica y checklist de tu unidad en `2026/week*/GUIA-PRACTICA-*.md`.
