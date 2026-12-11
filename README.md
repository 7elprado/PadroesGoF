# Organizador de Pastas

Move os arquivos soltos de uma pasta para subpastas (por tipo ou por mês).

Padrões de projeto (https://refactoring.guru/pt-br/design-patterns):
- **Strategy**: `PorTipo` e `PorMes` (estrategias.py)
- **Observer**: `MostrarNaTela` e `SalvarNoLog` (observadores.py)

## Arquivos

- `main.py`          programa principal (monta tudo e dá a partida)
- `organizador.py`   classe Organizador (coordena o trabalho)
- `estrategias.py`   regras de escolha da pasta
- `observadores.py`  reações quando um arquivo é movido
- `resetar_teste.py` recria a pasta_teste bagunçada

## Como rodar no VS Code

Abra esta pasta no VS Code, aperte F5 e escolha:
1. Resetar pasta de teste
2. Organizar por tipo
3. Organizar por mês

## Pelo terminal

    python resetar_teste.py
    python main.py pasta_teste
    python main.py pasta_teste --por mes
