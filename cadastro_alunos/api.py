from ninja import NinjaAPI, Router
from cadastro_alunos.models import TbAlunos, TbEnderecos, TbDisciplinas, TbNotas
from typing import List
from cadastro_alunos.schemas import (
    AlunosSchema, AlunoUpdate, 
    AlunoCreate, EnderecoCreate, 
    EnderecoSchema, EnderecoUpdate,
    DisciplinaCreate, DisciplinaSchema, 
    DisciplinaUpdate, NotaCreate, 
    NotaSchema, NotaUpdate
)
from django.db import IntegrityError
router = Router()

# A API é o meio de conversa entre o frontend (a parte que o usuário vê) 
# e o backend (a parte escondida que faz tudo funcionar).




#-------------------------------------------------
# CONSULTAS (GET)
#-------------------------------------------------

# Alunos
@router.get("/consultar-alunos/",
            summary="Consulta de alunos",
            description="Essa api serve para consultar todos os alunos da tabela",
            response=List[AlunosSchema])
def consultar_alunos(request):
    return list(TbAlunos.objects.all().values())


# Alunos
# @router.get("/consultar-alunos/", response=List[AlunosSchema])
# def consultar_alunos(request):
#     return list(TbAlunos.objects.all().values())

@router.get("/alunos-por-id/{aluno_id}", response=List[AlunosSchema])
def consultar_aluno_id(request, aluno_id: int):
    return list(TbAlunos.objects.filter(id=aluno_id).values())

# Endereços
@router.get("/consultar-enderecos/", response=List[EnderecoSchema])
def consultar_enderecos(request):
    return list(TbEnderecos.objects.all().values())

@router.get("/enderecos-por-id/{endereco_id}", response=EnderecoSchema)
def consultar_endereco_id(request, endereco_id: int):
    endereco = TbEnderecos.objects.filter(id=endereco_id).first()
    if endereco:
        return endereco
    return {"erro": "Endereço não encontrado"}

# Disciplinas
@router.get("/consultar-disciplinas/", response=List[DisciplinaSchema])
def consultar_disciplinas(request):
    return list(TbDisciplinas.objects.all().values())

@router.get("/disciplinas-por-id/{disciplina_id}", response=DisciplinaSchema)
def consultar_disciplina_id(request, disciplina_id: int):
    disciplina = TbDisciplinas.objects.filter(id=disciplina_id).first()
    if disciplina:
        return disciplina
    return {"erro": "Disciplina não encontrada"}

# Notas
@router.get("/consultar-notas/", response=List[NotaSchema])
def consultar_notas(request):
    return list(TbNotas.objects.all().values())

@router.get("/notas-por-id/{nota_id}", response=NotaSchema)
def consultar_nota_id(request, nota_id: int):
    nota = TbNotas.objects.filter(id=nota_id).first()
    if nota:
        return nota
    return {"erro": "Nota não encontrada"}

#-------------------------------------------------
# ATUALIZAR (PUT)
#-------------------------------------------------

# Alunos
@router.put("/alunos-por-id/{aluno_id}", response=dict)
def atualizar_aluno(request, aluno_id: int, dados: AlunoUpdate):
    atualizado = TbAlunos.objects.filter(id=aluno_id).update(**dados.dict(exclude_unset=True))
    if atualizado:
        return {"mensagem": "Aluno atualizado com sucesso."}
    return {"erro": "Aluno não encontrado."}

# Endereços
# @router.put("/enderecos-por-id/{endereco_id}", response=dict)
# def atualizar_endereco(request, endereco_id: int, dados: EnderecoUpdate):
#     atualizado = TbEnderecos.objects.filter(id=endereco_id).update(**dados.dict(exclude_unset=True))
#     if atualizado:
#         return {"mensagem": "Endereço atualizado com sucesso."}
#     return {"erro": "Endereço não encontrado."}

# PUT (substitui todos os campos)
@router.put("/enderecos-por-id/{endereco_id}", response=dict)
def atualizar_endereco_put(request, endereco_id: int, dados: EnderecoUpdate):
    atualizado = TbEnderecos.objects.filter(id=endereco_id).update(**dados.dict(exclude_unset=True))
    if atualizado:
        return {"mensagem": "Endereço atualizado com sucesso (PUT)."}
    return {"erro": "Endereço não encontrado."}

# PATCH (atualiza apenas os campos enviados)
@router.patch("/enderecos-por-id/{endereco_id}", response=dict)
def atualizar_endereco_patch(request, endereco_id: int, dados: EnderecoUpdate):
    endereco = TbEnderecos.objects.filter(id=endereco_id).first()
    if not endereco:
        return {"erro": "Endereço não encontrado."}

    for campo, valor in dados.dict(exclude_unset=True).items():
        setattr(endereco, campo, valor)
    endereco.save()

    return {"mensagem": "Endereço atualizado com sucesso (PATCH)."}


# Disciplinas
@router.put("/disciplinas-por-id/{disciplina_id}", response=dict)
def atualizar_disciplina(request, disciplina_id: int, dados: DisciplinaUpdate):
    atualizado = TbDisciplinas.objects.filter(id=disciplina_id).update(**dados.dict(exclude_unset=True))
    if atualizado:
        return {"mensagem": "Disciplina atualizada com sucesso."}
    return {"erro": "Disciplina não encontrada."}

# Notas
@router.put("/notas-por-id/{nota_id}", response=dict)
def atualizar_nota(request, nota_id: int, dados: NotaUpdate):
    atualizado = TbNotas.objects.filter(id=nota_id).update(**dados.dict(exclude_unset=True))
    if atualizado:
        return {"mensagem": "Nota atualizada com sucesso."}
    return {"erro": "Nota não encontrada."}

#-------------------------------------------------
# CADASTRAR (POST)
#-------------------------------------------------

# Alunos
# @router.post("/aluno-cadastrado/", response=dict)
# def cadastrar_aluno(request, dados: AlunoCreate):
#     total = TbAlunos.objects.count() + 1
#     matricula_gerada = f"A{total:04d}"
#     aluno = TbAlunos.objects.create(
#         matricula=matricula_gerada,
#         nome=dados.nome,
#         email=dados.email,
#         nome_mae=dados.nome_mae,
#         endereco_id=dados.endereco_id
#     )
#     return {"mensagem": "Aluno cadastrado com sucesso", "id": aluno.id, "matricula": matricula_gerada}

@router.post("/aluno-cadastrado/")
def cadastrar_aluno(request, dados: AlunoCreate):
    # Gera matrícula automaticamente (ex: A0001, A0002, etc)
    ultimo = TbAlunos.objects.order_by('-id').first()
    nova_matricula = f"A{(ultimo.id + 1) if ultimo else 1:04d}"

    # Cria o aluno com matrícula gerada
    TbAlunos.objects.create(
        matricula=nova_matricula,
        **dados.dict()
    )

    return {"mensagem": f"Aluno cadastrado com sucesso! Matrícula: {nova_matricula}"}

# Endereços
@router.post("/endereco-cadastrado/", response=dict)
def cadastrar_endereco(request, dados: EnderecoCreate):
    endereco = TbEnderecos.objects.create(**dados.dict())
    return {"mensagem": "Endereço cadastrado com sucesso", "id": endereco.id}

# Disciplinas
@router.post("/disciplina-cadastrada/", response=dict)
def cadastrar_disciplina(request, dados: DisciplinaCreate):
    disciplina = TbDisciplinas.objects.create(**dados.dict())
    return {"mensagem": "Disciplina cadastrada com sucesso", "id": disciplina.id}

# Notas
@router.post("/nota-cadastrada/", response=dict)
def cadastrar_nota(request, dados: NotaCreate):
    nota = TbNotas.objects.create(**dados.dict())
    return {"mensagem": "Nota cadastrada com sucesso", "id": nota.id}

#-------------------------------------------------
# DELETAR (DELETE)
#-------------------------------------------------

# Alunos
@router.delete("/aluno-deletar/{aluno_id}", response=dict)
def deletar_aluno(request, aluno_id: int):
    deletado, _ = TbAlunos.objects.filter(id=aluno_id).delete()
    if deletado:
        return {"mensagem": "Aluno deletado com sucesso"}
    return {"erro": "Aluno não encontrado"}

# Endereços
@router.delete("/endereco-deletar/{endereco_id}", response=dict)
def deletar_endereco(request, endereco_id: int):
    deletado, _ = TbEnderecos.objects.filter(id=endereco_id).delete()
    if deletado:
        return {"mensagem": "Endereço deletado com sucesso"}
    return {"erro": "Endereço não encontrado"}

# Disciplinas
@router.delete("/disciplina-deletar/{disciplina_id}", response=dict)
def deletar_disciplina(request, disciplina_id: int):
    deletado, _ = TbDisciplinas.objects.filter(id=disciplina_id).delete()
    if deletado:
        return {"mensagem": "Disciplina deletada com sucesso"}
    return {"erro": "Disciplina não encontrada"}

# Notas
@router.delete("/nota-deletar/{nota_id}", response=dict)
def deletar_nota(request, nota_id: int):
    deletado, _ = TbNotas.objects.filter(id=nota_id).delete()
    if deletado:
        return {"mensagem": "Nota deletada com sucesso"}
    return {"erro": "Nota não encontrada"}

# ============================================
# RELATÓRIO DO ALUNO
# ============================================

@router.get("/relatorio-aluno/{aluno_id}")
def relatorio_aluno(request, aluno_id: int):
    # Busca os dados do aluno
    aluno = TbAlunos.objects.filter(id=aluno_id).values().first()
    if not aluno:
        return {"erro": "Aluno não encontrado"}

    # Busca os endereços do aluno
    enderecos = list(TbEnderecos.objects.filter(tbalunos__id=aluno_id).values())

    # Busca as notas do aluno com a disciplina relacionada
    notas_qs = TbNotas.objects.filter(aluno_id=aluno_id).select_related('disciplina')

    # Monta a lista de disciplinas a partir das notas
    disciplinas = [
        {
            "id": nota.disciplina.id,
            "disciplina": nota.disciplina.disciplina,
            "carga": nota.disciplina.carga,
            "semestre": nota.disciplina.semestre
        } for nota in notas_qs
    ]

    # Monta a lista de notas
    notas = [
        {
            "id": nota.id,
            "aluno_id": nota.aluno.id,
            "disciplina_id": nota.disciplina.id,
            "nota": nota.nota
        } for nota in notas_qs
    ]

    return {
        "aluno": aluno,
        "enderecos": enderecos,
        "disciplinas": disciplinas,
        "notas": notas,
    }



# montar o relatorio na visao do professor. 
# pegar a disciplina e retornar todos os alunos com as suas respectivas notas 

# ============================================
# RELATÓRIO POR DISCIPLINA (VISÃO DO PROFESSOR)
# ============================================

@router.get("/relatorio-disciplina/{disciplina_id}")
def relatorio_disciplina(request, disciplina_id: int):
    """
    Retorna todos os alunos de uma disciplina e suas respectivas notas.
    Além disso, calcula a média geral da turma.
    """

    # Verifica se a disciplina existe
    disciplina = TbDisciplinas.objects.filter(id=disciplina_id).first()
    if not disciplina:
        return {"erro": "Disciplina não encontrada"}

    # Busca todas as notas relacionadas à disciplina (com os dados do aluno)
    notas_qs = TbNotas.objects.filter(disciplina_id=disciplina_id).select_related('aluno')

    if not notas_qs.exists():
        return {"erro": "Nenhum aluno encontrado para esta disciplina"}

    # Lista de alunos e notas
    alunos_notas = [
        {
            "id_aluno": nota.aluno.id,
            "nome_aluno": nota.aluno.nome,
            "nota": nota.nota
        }
        for nota in notas_qs
    ]

    # Calcula a média geral
    media_geral = sum([a["nota"] for a in alunos_notas]) / len(alunos_notas)

    # Monta o retorno final
    return {
        "disciplina": {
            "id": disciplina.id,
            "nome": disciplina.disciplina,
            "semestre": disciplina.semestre,
            "carga": disciplina.carga,
        },
        "alunos": alunos_notas,
        "media_geral": round(media_geral, 2),
    }

