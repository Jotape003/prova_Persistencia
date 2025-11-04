# pip install httpx
import httpx

BASE_URL = "http://127.0.0.1:8000"

def listar_alunos():
    resp = httpx.get(f"{BASE_URL}/alunos")
    print(resp.json())

def obter_aluno(nome):
    resp = httpx.get(f"{BASE_URL}/alunos/{nome}")
    return resp.json()

def atualizar_alunos(nome, nota):
    resp = httpx.post(
        f"{BASE_URL}/alunos",
        json={"nome": nome, "nota": nota}
    )
    print(resp.json())




listar_alunos()
atualizar_alunos('Jp', 10)
atualizar_alunos('Jeferson', 2)
listar_alunos()
aluno = obter_aluno('Jp')
if aluno:
    print("Aluno Jp:", aluno)