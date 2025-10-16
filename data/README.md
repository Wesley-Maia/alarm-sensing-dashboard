# Gerador de Alarmes de Equipamento de Filling

## 📋 Descrição

Sistema para geração de datasets sintéticos de alarmes de equipamentos de Filling (envase) em ambientes farmacêuticos ou industriais. O script gera dados realistas distribuídos ao longo de múltiplos anos, simulando diferentes tipos de alarmes, severidades e padrões operacionais.

## 🎯 Objetivo

Criar dados de teste para análise de alarmes industriais, permitindo:
- Análise de padrões de falhas ao longo do tempo
- Identificação de tendências por turno, mês ou categoria
- Desenvolvimento e teste de dashboards de monitoramento
- Treinamento de modelos de Machine Learning para manutenção preditiva

## 🚀 Funcionalidades

### Geração de Alarmes Multi-Anos
- Suporta geração de dados para intervalos de anos personalizados
- Detecção automática de anos bissextos
- Aproximadamente 800 alarmes por ano
- Distribuição aleatória mas realista ao longo dos 12 meses

### Tipos de Alarmes (12 categorias)

| Alarme | Severidade | Categoria |
|--------|-----------|-----------|
| Pressão Baixa | Alta | Processo |
| Temperatura Fora do Range | Crítica | Processo |
| Falha Sensor Nível | Média | Sensor |
| Velocidade Enchimento Baixa | Média | Processo |
| Erro Comunicação PLC | Alta | Elétrico |
| Vibração Excessiva | Média | Mecânico |
| Falha Bomba Dosadora | Crítica | Mecânico |
| Porta Aberta Área Estéril | Crítica | Segurança |
| Pressão Diferencial Baixa | Alta | HVAC |
| Falta de Produto | Média | Processo |
| Bloqueio Esteira | Média | Mecânico |
| Erro Peso Frasco | Alta | Qualidade |

### Severidades e Durações

- **Crítica**: 30-150 minutos
- **Alta**: 15-75 minutos
- **Média**: 5-35 minutos

### Turnos de Trabalho

- **Manhã**: 06:00 - 14:00
- **Tarde**: 14:00 - 22:00
- **Noite**: 22:00 - 06:00

## 📦 Dependências

```bash
pip install pandas numpy openpyxl
```

### Bibliotecas Utilizadas

- **pandas**: Manipulação de dados tabulares
- **numpy**: Geração de números aleatórios
- **datetime**: Manipulação de datas e horas
- **openpyxl**: Exportação para arquivos Excel

## 💻 Como Usar

### Exemplo Básico

```python
from alarm_generator import generate_alarm_dataset

# Gerar alarmes para um único ano
df_2024 = generate_alarm_dataset(2024, 2024)

# Gerar alarmes para múltiplos anos
df_multi = generate_alarm_dataset(2023, 2024)

# Visualizar primeiros registros
print(df_multi.head())
```

### Salvar em Excel

```python
import os

# Criar pasta de saída
os.makedirs('data', exist_ok=True)

# Salvar arquivo
df_multi.to_excel('data/alarmes_filling_2023_2024.xlsx', index=False)
```

## 📊 Estrutura dos Dados

### Colunas Principais

| Coluna | Tipo | Descrição |
|--------|------|-----------|
| `id` | int | Identificador único sequencial |
| `timestamp` | datetime | Data e hora do alarme |
| `alarm_type` | string | Tipo/nome do alarme |
| `severity` | string | Severidade (Crítica/Alta/Média) |
| `category` | string | Categoria do alarme |
| `duration_min` | int | Duração em minutos |
| `shift` | string | Turno (Manhã/Tarde/Noite) |

### Colunas Auxiliares

| Coluna | Tipo | Descrição |
|--------|------|-----------|
| `year` | int | Ano do alarme |
| `month` | int | Mês (1-12) |
| `month_name` | string | Nome do mês (Jan, Feb, ...) |
| `day_of_week` | int | Dia da semana (0=segunda, 6=domingo) |
| `day_name` | string | Nome do dia (Mon, Tue, ...) |
| `hour` | int | Hora (0-23) |
| `date` | date | Data sem hora |
| `year_month` | string | Ano-Mês (YYYY-MM) |

## 🔧 Características Técnicas

### Reprodutibilidade
```python
np.random.seed(42)
```
Uso de seed fixa garante que os mesmos dados sejam gerados a cada execução.

### Ordenação Cronológica
Os alarmes são gerados aleatoriamente mas ordenados cronologicamente, com IDs sequenciais.

### Validação de Entrada
```python
if start_year > end_year:
    raise ValueError("O ano inicial deve ser menor ou igual ao ano final")
```

## 📈 Exemplos de Análises

### Alarmes por Mês
```python
df.groupby('month_name')['id'].count().plot(kind='bar')
```

### Alarmes por Severidade
```python
df['severity'].value_counts()
```

### Alarmes por Turno
```python
df.groupby('shift').size()
```

### Duração Média por Categoria
```python
df.groupby('category')['duration_min'].mean()
```

## 📁 Estrutura de Arquivos

```
alarm-sensing-dashboard/
├── data/                              # Pasta de saída
│   └── alarmes_filling_2023_2024.xlsx # Arquivo gerado
│   └── alarm_generator.py             # Script principal
├── notebook                           
├── script
└── README.md                          
```

## ⚙️ Parâmetros Configuráveis

### Número de Alarmes por Ano
Altere a variável no código:
```python
num_alarms_year = 800  # Ajuste conforme necessário
```

### Seed Aleatória
Para gerar dados diferentes a cada execução:
```python
np.random.seed(None)  # ou remova a linha
```

## 🎓 Conceitos Aplicados

1. **Geração de dados sintéticos**: Criação de datasets realistas para testes
2. **Manipulação de datas**: Uso de datetime e timedelta
3. **Tratamento de anos bissextos**: Cálculo correto de dias no ano
4. **Estruturação de dados**: Uso de listas → DataFrame
5. **Exportação de dados**: Pandas para Excel

## 🐛 Troubleshooting

### Erro: "No module named 'openpyxl'"
```bash
pip install openpyxl
```

### Erro: Permissão negada ao salvar arquivo
- Verifique permissões da pasta
- Feche o arquivo se estiver aberto no Excel

### IDs fora de ordem
- Certifique-se de que a reatribuição de IDs ocorre após a ordenação

## 📝 Notas

- Os dados são completamente sintéticos e não representam alarmes reais
- A distribuição aleatória pode não refletir padrões reais de produção
- Para uso em produção, ajuste os parâmetros conforme sua realidade operacional

## 🔄 Versões Futuras

- [ ] Adicionar sazonalidade nos alarmes
- [ ] Incluir correlação entre tipos de alarmes
- [ ] Adicionar equipamentos específicos
- [ ] Dashboard interativo com Plotly/Dash
- [ ] Exportação para múltiplos formatos (CSV, JSON, Parquet)

## 👤 Autor

Desenvolvido para análise de dados industriais e treinamento em ciência de dados.

## 📄 Licença

Este projeto é de código aberto para fins educacionais e de análise.
