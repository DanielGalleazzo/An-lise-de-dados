
import requests 
import sys
import pandas as pd
import matplotlib.pyplot as plt

sys.stdout.reconfigure(encoding="utf-8")

usuario = "DanielGalleazzo"
chave_api = ""

headers = {
    "User-Agent": "AppName/1.0",
    "Authorization": f"Bearer {chave_api}"
}

url = "https://api.github.com/search/commits"

params = {
    "q": f"author:{usuario} author-date:2025-01-01..2025-12-31",
    "per_page": 100,
    "page": 1,
    "sort": "author-date",
    "order": "asc"
}

response = requests.get(url, headers=headers, params=params)
content = response.text

if response.status_code == 200:
    resultado = response.json()
    commits = resultado["items"]
    quantidade = 0 
    datas = []

    for commit in commits:
        data = commit["commit"]["author"]["date"] 
        mensagem = commit["commit"]["message"]
        print(data, "-", mensagem)
        datas.append(data)
        quantidade += 1

    print("Quantidade de commits:", resultado["total_count"])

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
