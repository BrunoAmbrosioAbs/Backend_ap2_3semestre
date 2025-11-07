# from cadastro_alunos.models import TbAlunos, TbEnderecos
# import pandas as pd 

# qs = TbAlunos.objects.all().values()
# df_alunos = pd.DataFrame(qs)

# qs = TbEnderecos.objects.all().values()
# df_enderecos = pd.DataFrame(qs)

# TbAlunos.objects.filter(id=1).values()
# TbAlunos.objects.create(**{ 
#                            'matricula': '9999', 
#                            'nome': 'Laerte Django', 
#                            'email': 'laerteemail@exemplo.com', 
#                            'endereco_id': None, 
#                            'nome_mae': 'Laerte Mae'})


# TbAlunos.objects.filter(nome_mae= "Dona Maria").delete()
# TbAlunos.objects.filter(id=1).update(**{"nome_mae": "Dona Maria"})

