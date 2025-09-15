# Instalação automática de pacotes
import subprocess
import sys

def instalar_pacote(pacote):
    subprocess.check_call([sys.executable, "-m", "pip", "install", pacote])

for pacote in ["requests", "pandas", "matplotlib", "plotly", "dash"]:
    try:
        __import__(pacote)
    except ImportError:
        print(f"Instalando pacote ausente: {pacote}")
        instalar_pacote(pacote)

# Importações principais
import requests
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
from dash import Dash, dcc, html
import datetime
import random
import time

# Dados do canal ThingSpeak
CHANNEL_ID = "3076085"
READ_API_KEY = "KC19EZVJYBR5G3T"
WRITE_API_KEY = "CF9SASVTVQEDA1WW"

# Função para buscar dados reais
def fetch_data(channel_id, api_key, results=100):
    url = f"https://api.thingspeak.com/channels/{channel_id}/feeds.json?api_key={api_key}&results={results}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Erro ao buscar dados: {e}")
        return None

# Função para gerar dados simulados
def simulate_data(num_entries=10):
    simulated_feeds = []
    base_time = datetime.datetime.now() - datetime.timedelta(minutes=num_entries * 5)
    for i in range(num_entries):
        timestamp = (base_time + datetime.timedelta(minutes=i * 5)).isoformat() + "Z"
        temperature = round(random.uniform(20.0, 30.0), 2)
        humidity = round(random.uniform(40.0, 70.0), 2)
        simulated_feeds.append({
            "created_at": timestamp,
            "field1": str(humidity),
            "field2": str(temperature)
        })
    return {
        "channel": {
            "id": CHANNEL_ID,
            "name": "joao pedro (Simulado)",
            "field1": "Umidade",
            "field2": "Temperatura"
        },
        "feeds": simulated_feeds
    }

# Enviar dados simulados para o ThingSpeak
def enviar_dados_para_thingspeak(humidity, temperature):
    url = f"https://api.thingspeak.com/update?api_key={WRITE_API_KEY}&field1={humidity}&field2={temperature}"
    try:
        response = requests.get(url)
        if response.status_code == 200 and response.text != "0":
            print(f"✔️ Dados enviados: Umidade={humidity}, Temperatura={temperature}")
        else:
            print(f"⚠️ Falha ao enviar dados: {response.text}")
    except Exception as e:
        print(f"Erro ao enviar dados: {e}")

# Processar os dados
def process_data(data):
    feeds = data["feeds"]
    df = pd.DataFrame(feeds)
    df["created_at"] = pd.to_datetime(df["created_at"])
    df["Temperatura"] = pd.to_numeric(df["field2"], errors="coerce")
    df["Umidade"] = pd.to_numeric(df["field1"], errors="coerce")
    return df.dropna()

# Gerar gráficos estáticos
def gerar_graficos(df):
    df = df.sort_values(by="created_at")

    # Temperatura
    plt.figure(figsize=(12, 6))
    plt.plot(df["created_at"], df["Temperatura"], marker='o', color='red')
    plt.title("Temperatura ao longo do tempo")
    plt.xlabel("Tempo")
    plt.ylabel("Temperatura (°C)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("temperatura_chart.png")
    plt.close()

    # Umidade
    plt.figure(figsize=(12, 6))
    plt.plot(df["created_at"], df["Umidade"], marker='o', color='blue')
    plt.title("Umidade ao longo do tempo")
    plt.xlabel("Tempo")
    plt.ylabel("Umidade (%)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("umidade_chart.png")
    plt.close()

    print("✅ Gráficos salvos como imagem com sucesso!")

# Criar dashboard interativo
def iniciar_dashboard(df):
    app = Dash(__name__)
    app.layout = html.Div([
        html.H1("Dashboard IoT - João Pedro", style={"textAlign": "center"}),

        dcc.Graph(
            figure=px.line(df, x="created_at", y="Temperatura", title="Temperatura ao longo do tempo", markers=True)
        ),
        dcc.Graph(
            figure=px.line(df, x="created_at", y="Umidade", title="Umidade ao longo do tempo", markers=True)
        )
    ])
    app.run(debug=True)

# Execução principal
if __name__ == "__main__":
    data = fetch_data(CHANNEL_ID, READ_API_KEY, results=100)

    if not data or not data.get("feeds"):
        print("⚠️ Nenhum dado real encontrado. Gerando dados simulados...")
        data = simulate_data(num_entries=10)

        # Enviar dados simulados para o ThingSpeak
        for feed in data["feeds"]:
            enviar_dados_para_thingspeak(feed["field1"], feed["field2"])
            time.sleep(15)  # Pausa para respeitar limite de envio da API

        print("⏳ Aguardando ThingSpeak atualizar os gráficos...")
        time.sleep(30)  # Tempo extra para os dados aparecerem no site
        data = fetch_data(CHANNEL_ID, READ_API_KEY, results=100)

    df = process_data(data)

    print("\n📋 Últimos dados coletados:")
    print(df[["created_at", "Temperatura", "Umidade"]].tail())

    gerar_graficos(df)
    iniciar_dashboard(df)
