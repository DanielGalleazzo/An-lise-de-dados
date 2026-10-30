import requests 
import sys
import pandas as pd
import matplotlib.pyplot as plt

sys.stdout.reconfigure(encoding="utf-8")

usuario = "DanielGalleazzo"
repositorio = "An-lise-de-dados"
chave_api = ""

headers = {
    "User-Agent": "AppName/1.0",
    "Authorization": f"Bearer {chave_api}"
}

url = f"https://api.github.com/repos/{usuario}/{repositorio}/commits"

params = {
    "author": usuario,
    "since": "2025-11-28T00:00:00Z",
    "until": "2026-10-17T23:59:59Z",
    "per_page": 100,
    "page": 1
}

response = requests.get(url, headers=headers, params=params)
content = response.text

if response.status_code == 200:
    commits = response.json()
    quantidade = 0 
    datas = []

    for commit in commits:
        
        data = commit["commit"]["author"]["date"] 
        mensagem = commit["commit"]["message"] #realmente, fazer essa chamada foi bem mais simples que em C
        print(data, "-", mensagem)
        datas.append(data)
        quantidade += 1


    params["page"] += 1
    print("Quantidade de commits:" , quantidade)

    df = pd.DataFrame({"Data": pd.to_datetime(datas, utc=True)})
    df["Data"] = df["Data"].dt.date

    commits_por_dia = df.groupby("Data").size()

    plt.figure(figsize=(12, 6))
    plt.plot(commits_por_dia.index, commits_por_dia.values)
    plt.grid(True)
    plt.tight_layout()
    plt.show()

else:
    print("Erro:", response.status_code)
    print(response.text)

