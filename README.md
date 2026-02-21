# Gun Simulator (ficción)

Prototipo de diseño para un juego narrativo/procedural sobre una tienda de armas ficticia.

## Objetivo del juego

El jugador gestiona una tienda y debe recomendar el ítem más adecuado para cada cliente según sus necesidades, presupuesto, experiencia y contexto narrativo.

> **Nota:** Todo el contenido de este repositorio está orientado a ficción y diseño de juego.

## Estructura inicial

- `data/weapons.json`: catálogo base de ítems y estadísticas.
- `src/gunshop_game.py`: lógica de recomendación + generación procedural de clientes.
- `tests/test_matching.py`: pruebas básicas de emparejamiento.
- `docs/game_design.md`: plan de diseño y próximos pasos.

## Ejecutar demo

```bash
python3 src/gunshop_game.py
```

## Ejecutar pruebas

```bash
python3 -m unittest discover -s tests -v
```
