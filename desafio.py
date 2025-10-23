# Leitura dos dados
alunos = int(input("Digite a quantidade de alunos: "))
monitores = int(input("Digite a quantidade de monitores: "))
convidados = int(input("Digite a quantidade de convidados: "))

# Cálculo do total de pessoas
total = alunos + monitores + convidados

# Verificações
if total > 100:
    print("⚠️ O total de pessoas excede o número de ingressos disponíveis (100).")
elif convidados > 20:
    print("⚠️ O número de convidados excede o limite permitido de 20.")
else:
    print("✅ Tudo certo! O evento pode acontecer normalmente.")
    print(f"Total de pessoas: {total} (Alunos: {alunos}, Monitores: {monitores}, Convidados: {convidados})")
