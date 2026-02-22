from typing import Any, Dict, Optional, List

from fastapi import FastAPI, HTTPException, status, Path, Query, Header, Depends
from time import sleep

from models import Curso, cursos


def fake_db():
    try:
        print("Conectando ao banco de dados...")
        sleep(1)  # Simula o tempo de conexão
    finally:
        print("Desconectando do banco de dados...")
        sleep(1)  # Simula o tempo de desconexão


app = FastAPI(
    title="API de Cursos",
    version="1.0",
    description="Uma API para estudo do FastAPI",
)


@app.get(
    "/cursos",
    description="Retorna todos os cursos disponíveis",
    summary="Listar cursos",
    response_description="Lista de cursos",
    response_model=List[Curso],
)
async def listar_cursos(db: Any = Depends(fake_db)):
    return cursos


# usando o Path para validar o ID do curso, garantindo que seja um número inteiro entre 1 e 3
@app.get("/cursos/{curso_id}")
async def obter_curso_by_id(
    curso_id: int = Path(
        title="ID do curso", description="Deve ser entre 1 e 3", gt=0, lt=4
    ),
    db: Any = Depends(fake_db),
):
    try:
        curso = cursos[curso_id]
        return curso
    except KeyError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Curso não encontrado"
        )


@app.get("/cursos/titulo/{titulo}")
async def obter_curso_by_titulo(titulo: str, db: Any = Depends(fake_db)):
    for curso in cursos.values():
        if curso["titulo"].lower() == titulo.lower():
            return curso

    raise HTTPException(status_code=404, detail="Curso não encontrado")


@app.post("/cursos", response_model=Curso, status_code=status.HTTP_201_CREATED)
async def criar_curso(curso: Curso, db: Any = Depends(fake_db)):
    # Gera próximo ID seguro para o curso
    if curso.id is None:
        curso.id = len(cursos) + 1

    # Verifica se já existe um curso com o mesmo ID
    if curso.id in cursos:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Curso com id {curso.id} já existe",
        )

    cursos.append(curso)
    return curso


@app.put("/cursos/{curso_id}")
async def atualizar_curso(curso_id: int, curso: Curso, db: Any = Depends(fake_db)):
    if curso_id not in cursos:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Curso não encontrado"
        )

    curso.id = curso_id  # Garante que o ID do curso seja consistente
    cursos[curso_id] = curso
    return curso


@app.delete("/cursos/{curso_id}")
async def deletar_curso(curso_id: int, db: Any = Depends(fake_db)):
    if curso_id not in cursos:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Curso com id {curso_id} não encontrado",
        )

    del cursos[curso_id]
    return {"detail": f"Curso com id {curso_id} deletado com sucesso"}


# exemplo de endpoint que utiliza Query e Header para realizar uma operação de soma, com um valor opcional
@app.get("/calculadora")
async def calcular(
    a: int,
    b: int,
    x: str = Header(default=None),
    c: Optional[int] = Query(None, description="Valor opcional para soma"),
):
    soma: int = a + b
    if c is not None:
        soma += c

    return {"resultado": soma, "x": x}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="localhost", port=8000, reload=True)
