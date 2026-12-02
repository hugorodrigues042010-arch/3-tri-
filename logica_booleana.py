# Revisando Lógica booleana

# ----Simulador de critério Escolares----

# 1. dados de exemplo do aluno
nota_final = 7.5
frequencia = 0.85
# frequencia decimal (85%)
historico_ruim = False # Histórico ruim do aluno (True ou False)
eh_alerta = True # O aluno é atleta (True ou False)

print('===Analise Cadastral do Aluno===')

#----------
#Cenário 1: operador AND (aprovação Regular)
#Critério: Nota maior ou igual a 7.0 E frequencia maior ou igual a 75%
#----------
passou_por_media =nota_final >= 7.0
passou_por_frequencia = frequencia >= 0.75
aprovado_regular = passou_por_media and passou_por_frequencia

print(f"Passou por média:{passou_por_media}")
print(f"Passou por frequencia:{passou_por_frequencia}")
print(f"Aprovado Regular;{aprovado_regular}")

#----------
#Cenário 2: Operador OR(Bolsa de Iniciativa)
#Críterio:Nota fantástica(>=9.0) Ou ser atleta da escola
#----------
nota_fantastica = nota_final >= 9.0
eh_atleta = eh_atleta = True  #Já é um valor booleana
bolsa_incetativo = nota_fantastica or eh_atleta

print(f"Nota fantastica: {nota_fantastica}")
print(f"É atleta{eh_atleta}")
print(f"Bolsa incetativo:{bolsa_incetativo}")

#---------
#Cenário 3: Operador Not (ficha limpa)
#Critério: O aluno NÃO pode ter um historico ruim para ser o monitor
#------- 
pode_ser_monitor = not  historico_ruim
print(f"3. Elegível para monitor:{pode_ser_monitor}")

#---------
#Cenário 4: misturado tudo (Aprovação de aluno atleta)  
#Critério: (Nota >= 6.0 E Presença >= 70%)E ser atleta
#--------

Aprovacao_especial = (nota_final >= 6.0 and frequencia >= 0.70) and eh_atleta
print(f"4. Aprovado pelo critério especial de atleta? {Aprovacao_especial}")