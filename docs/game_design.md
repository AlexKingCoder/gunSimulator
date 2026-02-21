# Diseño base del juego

## 1) Colección de ítems (armas ficticias)

Cada ítem del catálogo debería tener:

- `id`: identificador único.
- `name`: nombre mostrado en tienda.
- `price`: coste para validar presupuesto.
- `range`: corto/medio/largo alcance.
- `recoil`: nivel de control requerido.
- `noise`: firma sonora percibida.
- `concealability`: facilidad de transporte discreto.
- `reliability`: probabilidad de funcionamiento consistente.
- `complexity`: dificultad de uso/mantenimiento.
- `tags`: etiquetas temáticas (`defensa`, `coleccion`, `competicion`, etc.).

Con esto puedes construir builds equilibradas y evitar que un único ítem gane siempre.

## 2) IA de cliente procedural

La IA de cliente puede generarse en dos capas:

1. **Perfil estructurado** (para lógica):
   - presupuesto
   - experiencia (novato/intermedio/experto)
   - uso previsto
   - preferencia de alcance
   - aversión al ruido
   - necesidad de discreción

2. **Capa narrativa** (para inmersión):
   - nombre/ocupación/persona
   - frase de entrada
   - matiz de personalidad
   - evento aleatorio de la visita

El motor usa el perfil estructurado para puntuar catálogo y la capa narrativa para mostrar diálogo.

## Loop básico de juego

1. Aparece cliente procedural.
2. El jugador revisa catálogo filtrado.
3. El jugador recomienda un ítem.
4. Se calcula satisfacción (ajuste + precio + expectativas).
5. Se actualizan reputación, ingresos y desbloqueos.

## Métricas sugeridas

- `customer_satisfaction`
- `daily_revenue`
- `repeat_customers`
- `reputation_tier`

## Próximos hitos

- Sistema de inventario limitado y reposición.
- Eventos diarios (inspecciones, ofertas, rumores).
- Dificultad progresiva por perfiles más ambiguos.
- Modo historia con NPCs recurrentes.
