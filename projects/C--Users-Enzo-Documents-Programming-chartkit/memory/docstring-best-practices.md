# Docstring Best Practices - Pesquisa 2025

## Estilo: Google Style (recomendado)

Melhor balanco entre legibilidade, suporte IDE e espaco. Suportado por VSCode/Pylance e PyCharm.

## Regras Principais

### 1. NUNCA duplicar tipos que ja estao em type hints
```python
# ERRADO - redundante
def process(data: list[str], limit: int = 10) -> bool:
    """Args:
        data (list[str]): List of strings
    """

# CERTO - DRY
def process(data: list[str], limit: int = 10) -> bool:
    """Args:
        data: Input strings to validate and normalize
    """
```

### 2. Documentar o "por que", nao o "o que"
```python
# RUIM
Args:
    padding: The padding value

# BOM
Args:
    padding: Espaco extra em pixels para evitar sobreposicao apos collision resolution
```

### 3. Quando pular docstring
- Getters/setters triviais
- Metodos privados (`_method`) obvios
- Funcoes de 1-3 linhas onde nome + type hints ja explicam tudo
- Wrappers simples

### 4. Quando incluir docstring
- API publica com comportamento nao-obvio
- Side effects importantes
- Exceptions que o caller precisa tratar
- Algoritmos complexos

### 5. O que IDEs mostram no hover
- VSCode/Pylance: signature com type hints + docstring abaixo (separados)
- PyCharm: Quick Documentation renderiza Google/NumPy/Sphinx
- Ambos exibem types da signature separadamente -> repetir no docstring = poluicao visual

## Como Libraries Famosas Fazem

| Library | Estilo | Duplica tipos? | Nivel de detalhe |
|---------|--------|----------------|------------------|
| httpx | Minimalista | Nao | Apenas 1 linha descritiva |
| Pydantic | Google | Nao | Args sem tipos, foco no proposito |
| Rich | Google | Sim (legado) | Completo com tipos |
| pandas | NumPy | Sim | Extremamente detalhado |

**Tendencia moderna:** httpx e pydantic (nao duplicam tipos) representam a direcao atual.

## Formato Padrao para Chartkit

```python
def metodo_publico(self, param: str, *, config: Config | None = None) -> Result:
    """Descricao concisa de uma linha.

    Detalhes adicionais apenas se necessario - comportamento nao-obvio,
    side effects, ou contexto importante.

    Args:
        param: Descricao do proposito (sem tipo)
        config: Sobrescreve config padrao para esta operacao

    Returns:
        Descricao do que representa o retorno

    Raises:
        ValueError: Quando param esta fora dos limites aceitos
    """
```
