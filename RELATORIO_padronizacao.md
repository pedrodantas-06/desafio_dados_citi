# Relatório de Padronização e Enriquecimento

Este relatório resume as etapas realizadas para padronizar e enriquecer a base `Base_Membros_Desempenho.csv`.

## Transformações aplicadas
- Remoção de registros duplicados; mantido o primeiro registro de cada duplicata.
- Padronização de `Nivel_Senioridade` para os valores: `Júnior`, `Pleno`, `Sênior`.
- Preenchimento de valores nulos em `Nivel_Senioridade` com a moda: **Pleno**.
- Conversão de `Avaliacao_Tecnica` e `Avaliacao_Comportamental` para numérico; preenchimento de nulos com a média de cada coluna.
- Conversão de `Engajamento_PIGs` de string com porcentagem para decimal (ex: 90% -> 0.9); preenchimento de nulos com a média de engajamento.
- Cálculo de `Score_Desempenho` = (Avaliacao_Tecnica * 0.5) + (Avaliacao_Comportamental * 0.5).
- Criação da coluna `Status_Membro`: `Em Destaque` (Score >= 7.0 e Engajamento >= 0.8) ou `Padrão`.

## Estatísticas e valores usados
- Duplicatas removidas: **0**
- Moda de Nivel_Senioridade usada: **Pleno**
- Média Avaliacao_Tecnica usada para preenchimento: **7.86**
- Média Avaliacao_Comportamental usada para preenchimento: **7.95**
- Média Engajamento_PIGs (decimal) usada para preenchimento: **0.8156**
- Total de registros processados (após remoção de duplicatas): **253**
- Membros classificados como Em Destaque: **139**
- Membros classificados como Padrão: **114**

## Observações
- Arquivo principal salvo como `Base_Membros_Desempenho_clean.csv` (valores numéricos com ponto decimal, ideal para análises em Python/R).
- Arquivo para leitura humana salvo como `Base_Membros_Desempenho_clean_human.csv` (valores numéricos com vírgula decimal).
- Arquivo Excel salvo como `Base_Membros_Desempenho_clean.xlsx`.
