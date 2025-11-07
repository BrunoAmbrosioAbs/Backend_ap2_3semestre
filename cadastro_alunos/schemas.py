from typing import Optional
from ninja import Schema

# ele valida a entrada e a saida das entradas dos dados 
# ele comunica com o frontend 
# ele garante que os dados trocados estejam corretos e organizados.

class AlunosSchema(Schema):
    nome: str
    email: Optional[str]
    nome_mae: Optional[str]

class AlunoUpdate(Schema):
    nome: Optional[str] = None
    email: Optional[str] = None
    nome_mae: Optional[str] = None
    endereco_id: Optional[int] = None

class AlunoCreate(Schema):
    nome: str
    email: Optional[str] = None
    nome_mae: Optional[str] = None
    endereco_id: Optional[int] = None

class AlunoDelete(Schema):
    id: int

####################################################
#enderecos
####################################################

class EnderecoSchema(Schema):
    id: int
    cep: Optional[str] = None
    endereco: str
    bairro: Optional[str] = None   # <- permite nulo
    cidade: str
    estado: str
    regiao: Optional[str] = None   # <- permite nulo

# Schema para criar endereço
class EnderecoCreate(Schema):
    cep: str
    endereco: str
    bairro: str
    cidade: str
    estado: str
    regiao: Optional[str] = None  # campo opcional

# Schema para atualizar endereço
class EnderecoUpdate(Schema):
    cep: Optional[str] = None
    endereco: Optional[str] = None
    bairro: Optional[str] = None
    cidade: Optional[str] = None
    estado: Optional[str] = None
    regiao: Optional[str] = None




####################################################
#disciplina
####################################################

class DisciplinaSchema(Schema):
    id: int
    disciplina: Optional[str] = None
    carga: Optional[int] = None
    semestre: Optional[int] = None

class DisciplinaCreate(Schema):
    disciplina: Optional[str] = None
    carga: Optional[int] = None
    semestre: Optional[int] = None

class DisciplinaUpdate(Schema):
    disciplina: Optional[str] = None
    carga: Optional[int] = None
    semestre: Optional[int] = None



####################################################
#notas
####################################################

class NotaSchema(Schema):
    aluno_id: Optional[int]
    disciplina_id: Optional[int]
    nota: Optional[float]

class NotaCreate(Schema):
    aluno_id: Optional[int] = None
    disciplina_id: Optional[int] = None
    nota: Optional[float] = None

class NotaUpdate(Schema):
    aluno_id: Optional[int] = None
    disciplina_id: Optional[int] = None
    nota: Optional[float] = None
