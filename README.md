
# Simulação de Agentes Inteligentes — Mundo do Aspirador

Este projeto implementa um **contexto de simulação** com **Ambiente**, **Agentes** e **Programa do Agente**, baseado no problema clássico *Vacuum World*.

## Como executar

```bash
python sim.py
```

### Opções adicionais:
- `--steps N` → número de passos (padrão: 200)
- `--w N` → largura do ambiente (padrão: 10)
- `--h N` → altura do ambiente (padrão: 5)
- `--dirt F` → probabilidade inicial de sujeira (padrão: 0.3)
- `--seed N` → define a semente para resultados reprodutíveis

## Estrutura
- `env.py` → ambiente da simulação
- `agents.py` → definição dos agentes
- `sim.py` → laço principal da simulação
- `artefatos/` → resultados e gráficos
