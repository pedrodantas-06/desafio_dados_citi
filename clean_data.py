import pandas as pd
import numpy as np

def map_senioridade(val):
    if pd.isna(val):
        return np.nan
    s = str(val).strip().lower()
    if s == 'n/d' or s == 'nd':
        return np.nan
    if s.startswith('jr') or 'júnior' in s or s == 'junior' or s == 'jr.':
        return 'Júnior'
    if s == 'p' or 'pleno' in s:
        return 'Pleno'
    if 'sênior' in s or 'senior' in s:
        return 'Sênior'
    return np.nan


def parse_engajamento(val):
    if pd.isna(val):
        return np.nan
    s = str(val).strip()
    if s.upper() in ['N/A', 'NA', 'NAN', '']:
        return np.nan
    if s.endswith('%'):
        s = s[:-1]
    try:
        return float(s) / 100.0
    except Exception:
        return np.nan


def main():
    infile = 'Base_Membros_Desempenho.csv'
    df = pd.read_csv(infile)

    conta_inicial = len(df)
    df = df.drop_duplicates(keep='first').reset_index(drop=True)
    duplicatas_dropadas = conta_inicial - len(df)

    df['Nivel_Senioridade'] = df['Nivel_Senioridade'].replace('', np.nan)
    df['Nivel_Senioridade'] = df['Nivel_Senioridade'].apply(map_senioridade)
    try:
        moda = df['Nivel_Senioridade'].mode(dropna=True)[0]
    except IndexError:
        moda = 'Pleno'
    df['Nivel_Senioridade'] = df['Nivel_Senioridade'].fillna(moda)

    for col in ['Avaliacao_Tecnica', 'Avaliacao_Comportamental']:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    at_media = float(df['Avaliacao_Tecnica'].mean())
    ac_media = float(df['Avaliacao_Comportamental'].mean())
    df['Avaliacao_Tecnica'] = df['Avaliacao_Tecnica'].fillna(at_media)
    df['Avaliacao_Comportamental'] = df['Avaliacao_Comportamental'].fillna(ac_media)

    df['Engajamento_PIGs'] = df['Engajamento_PIGs'].apply(parse_engajamento)
    eng_media = float(df['Engajamento_PIGs'].mean())
    df['Engajamento_PIGs'] = df['Engajamento_PIGs'].fillna(eng_media)

    df['Score_Desempenho'] = (df['Avaliacao_Tecnica'] * 0.5) + (df['Avaliacao_Comportamental'] * 0.5)

    df['Status_Membro'] = np.where((df['Score_Desempenho'] >= 7.0) & (df['Engajamento_PIGs'] >= 0.8),
                                'Em Destaque', 'Padrão')

    out_csv = 'Base_Membros_Desempenho_clean.csv'
    df.to_csv(out_csv, index=False, float_format='%.2f')

    df_humano = df.copy()
    colunas_float = df_humano.select_dtypes(include=['float64', 'float32']).columns.tolist()
    for c in colunas_float:
        df_humano[c] = df_humano[c].map(lambda x: ('{:.2f}'.format(x)).replace('.', ',') if pd.notna(x) else '')
    out_humano_csv = 'Base_Membros_Desempenho_clean_human.csv'
    df_humano.to_csv(out_humano_csv, index=False)

    out_xlsx = 'Base_Membros_Desempenho_clean.xlsx'
    df.to_excel(out_xlsx, index=False)

    resumo = {
        'moda_Nivel_Senioridade': moda,
        'media_Avaliacao_Tecnica': round(at_media, 2),
        'media_Avaliacao_Comportamental': round(ac_media, 2),
        'media_Engajamento_PIGs': round(eng_media, 4),
        'count_total': len(df),
        'duplicatas_dropadas': int(duplicatas_dropadas),
        'count_em_destaque': int((df['Status_Membro'] == 'Em Destaque').sum()),
        'count_padrao': int((df['Status_Membro'] == 'Padrão').sum())
    }

    print('Arquivos gerados: ', out_csv, out_humano_csv, out_xlsx)
    print('Resumo:', resumo)

    with open('RELATORIO_padronizacao.md', 'w', encoding='utf-8') as f:
        f.write('# Relatório de Padronização e Enriquecimento\n\n')
        f.write('Este relatório resume as etapas realizadas para padronizar e enriquecer a base `Base_Membros_Desempenho.csv`.\n\n')
        f.write('## Transformações aplicadas\n')
        f.write('- Remoção de registros duplicados; mantido o primeiro registro de cada duplicata.\n')
        f.write('- Padronização de `Nivel_Senioridade` para os valores: `Júnior`, `Pleno`, `Sênior`.\n')
        f.write('- Preenchimento de valores nulos em `Nivel_Senioridade` com a moda: **{}**.\n'.format(moda))
        f.write('- Conversão de `Avaliacao_Tecnica` e `Avaliacao_Comportamental` para numérico; preenchimento de nulos com a média de cada coluna.\n')
        f.write('- Conversão de `Engajamento_PIGs` de string com porcentagem para decimal (ex: 90% -> 0.9); preenchimento de nulos com a média de engajamento.\n')
        f.write('- Cálculo de `Score_Desempenho` = (Avaliacao_Tecnica * 0.5) + (Avaliacao_Comportamental * 0.5).\n')
        f.write('- Criação da coluna `Status_Membro`: `Em Destaque` (Score >= 7.0 e Engajamento >= 0.8) ou `Padrão`.\n\n')
        f.write('## Estatísticas e valores usados\n')
        f.write('- Duplicatas removidas: **{}**\n'.format(resumo['duplicates_dropped']))
        f.write('- Moda de Nivel_Senioridade usada: **{}**\n'.format(resumo['moda_Nivel_Senioridade']))
        f.write('- Média Avaliacao_Tecnica usada para preenchimento: **{}**\n'.format(resumo['media_Avaliacao_Tecnica']))
        f.write('- Média Avaliacao_Comportamental usada para preenchimento: **{}**\n'.format(resumo['media_Avaliacao_Comportamental']))
        f.write('- Média Engajamento_PIGs (decimal) usada para preenchimento: **{}**\n'.format(resumo['media_Engajamento_PIGs']))
        f.write('- Total de registros processados (após remoção de duplicatas): **{}**\n'.format(resumo['count_total']))
        f.write('- Membros classificados como Em Destaque: **{}**\n'.format(resumo['count_em_destaque']))
        f.write('- Membros classificados como Padrão: **{}**\n'.format(resumo['count_padrao']))
        f.write('\n## Observações\n')
        f.write('- Arquivo principal salvo como `{}` (valores numéricos com ponto decimal, ideal para análises em Python/R).\n'.format(out_csv))
        f.write('- Arquivo para leitura humana salvo como `{}` (valores numéricos com vírgula decimal).\n'.format(out_humano_csv))
        f.write('- Arquivo Excel salvo como `{}`.\n'.format(out_xlsx))


if __name__ == '__main__':
    main()
