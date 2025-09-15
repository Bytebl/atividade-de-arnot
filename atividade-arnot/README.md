# 🌡️ Projeto IoT com ThingSpeak - Dashboard de Temperatura e Umidade

Este projeto foi desenvolvido por **João Pedro** para a disciplina **Arquitetura e Protocolos IoT**, com entrega prevista para **11 de setembro de 2025**.

O objetivo é explorar a API HTTP do [ThingSpeak](https://thingspeak.com/) para coletar dados de sensores simulados ou reais, visualizar esses dados em gráficos estáticos e interativos, e construir um dashboard funcional em Python.

---

## 📌 Objetivos do Projeto

- Utilizar a API HTTP do ThingSpeak para leitura de dados de um canal público
- Gerar dados simulados em caso de ausência de dados reais
- Enviar dados simulados para o canal usando a Write API Key
- Criar gráficos estáticos com Matplotlib
- Construir um dashboard interativo com Dash + Plotly

---

## 🧰 Tecnologias Utilizadas

- **Python 3.11**
- **Bibliotecas**:
  - `requests` – comunicação com a API HTTP
  - `pandas` – manipulação de dados
  - `matplotlib` – geração de gráficos estáticos
  - `plotly` – gráficos interativos
  - `dash` – construção do dashboard web

---

## 🔗 Dados do Canal ThingSpeak

- **Channel ID**: `3076085`
- **Read API Key**: `KC19EZVJYBR5G3T`
- **Write API Key**: `CF9SASVTVQEDA1WW`
- **Field 1**: Umidade (%)
- **Field 2**: Temperatura (°C)

---

## 🚀 Como Executar o Projeto

1. Clone ou baixe o repositório
2. Execute o script principal:

```bash
python dashboard_iot.py
