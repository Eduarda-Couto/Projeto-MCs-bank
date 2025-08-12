print ("Bem-vindo ao banco MCs Bank")

contas_validas = ["001" , "002" , "003" , "004" , "005" , "006", "007", "008", "009", "010"]
dados_clientes = {}  # Dicionário para armazenar CPF e endereço por conta

# Função usando *args e **kwargs para armazenar dados do cliente
def cadastrar_dados(codigo_conta, *args, **kwargs):
    """
    *args -> CPF, outros dados livres
    **kwargs -> dados nomeados como rua, numero, cidade, estado
    """
    dados_clientes[codigo_conta] = {
        "cpf": args[0] if len(args) > 0 else None,
        "outros": args[1:] if len(args) > 1 else [],
        "endereco": kwargs
    }


menu_inicial = """
[c] Conta
[n] Nova Conta

=> """

nova_conta = input("Digite o seu nome:")

while True:
      
      acesso = input(menu_inicial)

      if acesso == "c":
         conta = input("Digite o seu código bancário:")

         if conta in contas_validas:
           print("\nConta encontrada! Acesso autorizado.")
           break
       
         else: 
           print("Não encontramos seu cadastro! Crie uma conta")

      elif acesso == "n":
    # Gera o próximo número de conta automaticamente
           ultimo_codigo = max(int(c) for c in contas_validas)
           novo_codigo = str(ultimo_codigo + 1).zfill(3)  # Ex: 010 + 1 = 011

           contas_validas.append(novo_codigo)
           print(f"✅ Conta criada para {nova_conta} com sucesso!")
           print(f"🆔 Seu novo código bancário é: {novo_codigo}")
           break
       
       

menu = """ 
 [d] Depositar
 [s] Sacar
 [e] Extrato
 [q] Sair

=> """


saldo = 0
limite = 500
extrato = ""
numero_saques = 0
Limite_saques = 3

while True:

    opção = input(menu)

    if opção == "d": 
        valor = float(input("informe o valor do deposito: "))
        if valor > 0:
            saldo += valor 
            extrato += f"Deposito: R$ {valor:.2f}\n" 
        else: 
            print("Operação falhou o valor informado é invalido.")

    elif opção == "s":
        valor = float(input("Informe o valor de saque:"))

        excedeu_saldo = valor > saldo

        excedeu_limite = valor > limite 

        excedeu_saques = numero_saques >= Limite_saques
        
        if excedeu_saldo:
            print("Operação falhou! Você não tem saldo suficiente.")

        elif excedeu_limite:
            print("Operação falhou! O valor de saque excede o limite")

        elif excedeu_saques:
            print("Operação falhou! Número máximo de saques excedido" )

        elif valor > 0:
            saldo -= valor
            extrato += f"Saque: R$ {valor:.2f}\n"
            numero_saques >= 1    
        
        else: 
            print("Operação falhou! O valor informado é invalido")

    elif opção == "e":
        print("\n################## EXTRATO ######################")
        print(" Não foram realizadas movimentações" if not extrato else extrato)
        print( f"\nSaldo: R$ {saldo:.2f}")
        print("########################################################")
 
    elif opção == "q":
        break
    else:
        print("Operação inválida")

print("\n📋 Dados dos clientes cadastrados:")
for conta, dados in dados_clientes.items():
    print(f"Conta: {conta} | CPF: {dados['cpf']} | Endereço: {dados['endereco']}")