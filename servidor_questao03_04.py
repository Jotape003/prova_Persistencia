# Aqui eu farei as questôes 3 e 4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd


app = FastAPI()

contador_id = 1
alunos_df = pd.DataFrame()

class Aluno(BaseModel):
    nome: str
    nota: float

@app.get("/alunos/{nome}")
def obter_nota(nome: str):
    if "nome" not in alunos_df.columns or alunos_df.empty:
        raise HTTPException(status_code=404, detail=f"Aluno nome:{nome}, não encontrado")
    filtro = alunos_df["nome"] == nome
    aluno = alunos_df[filtro]
    if aluno.empty:
        raise HTTPException(status_code=404, detail=f"Aluno nome:{nome}, não encontrado")
    return aluno.to_dict(orient="records")[0]

@app.post("/alunos")
def adicionar_aluno(aluno: Aluno):
    global alunos_df, contador_id

    nome = aluno.nome
    nota = aluno.nota

    if "nome" not in alunos_df.columns:
        alunos_df = pd.DataFrame(columns=["id", "nome", "nota"])

    filtro = alunos_df["nome"] == nome
    if filtro.any():
        idx = alunos_df.index[filtro][0]
        alunos_df.loc[idx, ["nome", "nota"]] = [nome, nota]
        return {
            "mensagem": f"Aluno {nome} atualizado com sucesso!",
            "aluno": alunos_df.loc[idx].to_dict()
        }
    else:
        novo_aluno = {"id": contador_id, "nome": nome, "nota": nota}
        alunos_df = pd.concat([alunos_df, pd.DataFrame([novo_aluno])], ignore_index=True)
        contador_id += 1
        return {"mensagem": "Aluno criado com sucesso!", "aluno": novo_aluno}
    
@app.get("/alunos")
def listar_alunos():
    return alunos_df.to_dict(orient = "records")
