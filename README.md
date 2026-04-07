# Análise de Tráfego e Congestionamento — São Paulo

## Visão Geral

Este projeto tem como objetivo analisar padrões de congestionamento na cidade de São Paulo, identificando horários críticos, regiões mais impactadas e comportamentos recorrentes no tráfego urbano.

A análise simula cenários reais de tomada de decisão em mobilidade urbana, como os enfrentados por órgãos públicos responsáveis pela gestão rodoviária.

---

## Objetivos

* Identificar padrões de congestionamento ao longo do tempo
* Detectar horários de pico
* Analisar variações por região
* Comparar comportamento entre dias úteis e finais de semana
* Identificar anomalias no tráfego

---

## Dataset

O dataset contém registros de congestionamento com informações como:

* Data
* Hora
* Região
* Tamanho do congestionamento (`congestion_size`)

Os dados representam medições reais de tráfego urbano em São Paulo.

---

## Tecnologias Utilizadas

* Python

  * pandas
  * numpy
  * matplotlib
  * seaborn
* Power BI
* Jupyter Notebook

---

## Etapas da Análise

### 1. Tratamento de Dados

* Remoção de valores nulos
* Conversão de datas e horários
* Criação de variáveis derivadas (hora, dia da semana, fim de semana)

### 2. Análise Exploratória (EDA)

* Distribuição do congestionamento
* Análise por hora do dia
* Comparação entre dias da semana
* Avaliação por região

### 3. Detecção de Anomalias

* Identificação de picos fora do padrão utilizando desvio padrão

### 4. Visualização

* Gráficos de linha (padrão por hora)
* Gráficos de barras (regiões)
* Boxplots (distribuição)
* Heatmap (dia x hora)

### 5. Dashboard (Power BI)

Painel interativo contendo:

* KPIs principais
* Análise temporal
* Regiões críticas
* Heatmap de congestionamento
* Filtros dinâmicos

---

## Principais Insights

* **Horários de pico:** concentração de congestionamento nos períodos de início da manhã e final da tarde
* **Regiões críticas:** determinadas regiões apresentam maior recorrência de congestionamentos
* **Padrão semanal:** dias úteis possuem maior intensidade de tráfego em comparação aos finais de semana
* **Anomalias:** picos atípicos indicam possíveis eventos como acidentes ou interrupções viárias

---

## Aplicação Prática

Os resultados desta análise podem apoiar:

* Planejamento de infraestrutura viária
* Gestão de tráfego em tempo real
* Definição de estratégias operacionais
* Redução de congestionamentos e melhoria da mobilidade urbana

---

## Estrutura do Projeto

analise-trafego-rodoviario/
├── dashboard
│   └── dashboard_transito_sp.pbix
├── data
│   └── sp_traffic_congestions.csv
└── notebook
    └── analise_trafego.ipynb
├── README.md

---

## Como Executar

1. Clone o repositório
2. Instale as dependências:

   ```bash
   pip install pandas numpy matplotlib seaborn
   ```
3. Execute o notebook em Jupyter ou Google Colab
4. Abra o arquivo `.pbix` no Power BI para visualizar o dashboard

---

## Diferenciais do Projeto

* Uso de dados reais de mobilidade urbana
* Análise orientada à tomada de decisão
* Construção de dashboard interativo
* Estrutura próxima a projetos corporativos

---

## Autor

Projeto desenvolvido por Ricardo Reis Paiva

---
