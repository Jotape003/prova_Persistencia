from bs4 import BeautifulSoup

def resultado_jogada(j1: str, j2: str):
    vence = {
        'Pedra': 'Tesoura',
        'Tesoura': 'Papel',
        'Papel': 'Pedra'
    }

    if vence.get(j1) == j2:
        return 'j1'
    else:
        return 'j2'


with open("jogadas.html", encoding="utf-8") as f:
    soup = BeautifulSoup(f, "html.parser")

table = soup.find("table", {"id": "jogadas"})
rows = table.find_all("tr")

j1_vitorias = 0

for idx, row in enumerate(rows[1:], start=1):
    tds = row.find_all("td")

    j1 = tds[0].get_text()
    j2 = tds[1].get_text()

    res = resultado_jogada(j1, j2)
    if res == 'j1':
        j1_vitorias += 1

print(f"J1 vitórias: {j1_vitorias}")