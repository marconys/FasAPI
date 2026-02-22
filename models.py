from typing import Optional
from pydantic import BaseModel, field_validator, model_validator


class Curso(BaseModel):
    id: Optional[int] = None
    titulo: str
    aulas: int
    horas: int

    @model_validator(mode="after")
    def validar_campos(self):

        if len(self.titulo.split()) < 3:
            raise ValueError("O título deve conter pelo menos três palavras")

        if self.aulas <= 12:
            raise ValueError("As aulas devem ser maiores que 12")

        if self.horas <= 10:
            raise ValueError("As horas devem ser maiores que 10")

        return self


cursos = [
    Curso(id=1, titulo="Curso de Python", aulas=20, horas=40),
    Curso(id=2, titulo="Curso de JavaScript", aulas=15, horas=30),
    Curso(id=3, titulo="Curso de FastAPI", aulas=15, horas=20),
]
