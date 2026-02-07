# Chartkit - Aprendizados

## Arquitetura de Colisao (collision.py) - Engine v2

Engine generica agnostica a tipos, sem dependencias externas (adjustText removido).

### API Publica
- `register_moveable(ax, artist)`: registra Artist reposicionavel
- `register_fixed(ax, artist)`: registra obstaculo fixo
- `register_passive(ax, artist)`: exclui Artist da auto-deteccao de obstaculos
- `resolve_collisions(ax)`: resolve todas as colisoes

### Algoritmo em 3 fases
1. **Moveables vs Fixed** (`_resolve_against_fixed`): para cada moveable, calcula menor deslocamento (UP/DOWN/LEFT/RIGHT) respeitando eixo configurado e limites do axes.
2. **Moveables vs Moveables** (`_resolve_between_moveables`): push-apart iterativo ate convergir ou max_iterations.
3. **Connectors** (`_add_connectors`): linhas guia para moveables deslocados > threshold.

### Registros no Axes
- `ax._charting_labels`: lista de Text objects (moveables)
- `ax._charting_obstacles`: lista de Line2D objects (fixed)
- `ax._charting_passive`: lista de Artists excluidos da auto-deteccao

### Auto-deteccao de obstaculos
- `_collect_obstacles` auto-detecta `ax.patches` como obstaculos (bars, boxes)
- Exclui: moveables, passivos, e obstaculos ja registrados
- `axhspan()` cria Polygon em `ax.patches` - sem `register_passive`, banda vira obstaculo gigante

### ax.text() vs ax.annotate()
- `ax.text()` usa `transData` nativamente - `get_position()`/`set_position()` em data coords
- `ax.annotate(textcoords="offset points")` usa transform customizado incompativel com reposicionamento programatico

### CollisionConfig
- `movement`: "y", "x", ou "xy"
- `obstacle_padding_px`: 8.0, `label_padding_px`: 4.0
- `max_iterations`: 50, `connector_threshold_px`: 30.0

## Pipeline de Rendering (engine.py)

```
1. Style -> 2. Data -> 3. Y formatter -> 4. Plot (line/bar + highlights)
-> 5. Metrics (ATH/ATL/MA/hline/band) -> 6. resolve_collisions(ax)
-> 7. Title/Footer -> 8. Output
```

## Detalhes Tecnicos matplotlib

- `axhline()` cria Line2D com bbox de ~0px altura.

### CRITICO: Bbox.expanded() com dimensao zero
- `Bbox.expanded(sw, sh)` calcula `delta = (factor * dim - dim) / 2`. Se `dim = 0`, delta = 0 SEMPRE.
- `expanded()` NUNCA consegue inflar uma dimensao zero, independente do fator.
- Para elementos degenerados (axhline, etc.), usar `Bbox.from_extents` com padding absoluto.
- `get_window_extent(renderer)` funciona para qualquer Artist.
- `ax.transData.inverted().transform((x_px, y_px))` converte display -> data coords.

### CRITICO: date2num em floats
- `date2num(20453.0)` retorna `2.367e-07` (quase zero = 1970-01-01)!
- `date2num` faz dupla-conversao em floats ja convertidos.
- SEMPRE checar `isinstance(x, Number)` antes de chamar `date2num`.
- Sem esse guard, posicoes de labels viram x=1970, causando linhas sombra diagonais.

### CRITICO: transform roundtrip em date axes
- `transData.transform() -> inverted().transform()` com dx_px=0 pode causar drift no X.
- SEMPRE pinar a coordenada que nao deve mudar: `final_x = num_x if dx_px == 0 else new_data[0]`.

### CRITICO: ax.plot() expande limites
- `ax.plot()` auto-expande xlim/ylim para incluir novos dados.
- Em connectors, salvar/restaurar limites: `xlim = ax.get_xlim()` antes, `ax.set_xlim(xlim)` depois.

## result.save() e paths
- `result.save("relativo.png")` concatena com charts_path da config
- Para salvar em local arbitrario, usar path absoluto (`Path(__file__).parent / "nome.png"`)

## Docstrings - ver [docstring-best-practices.md](docstring-best-practices.md)
