endereço_da_maquina = input("Ip da maquina? ")

usuario = input("Qual seu usuario? ")
if usuario == "R0B3R74":
    print("Usuario valido, digite sua senha: ")
    senha = input("Por favor qual sua senha? ")    
    if senha == "senha123":
        print("Login efetuado com sucesso! ")
    else:
        print("Senha invalida, tente novamente! ")
        usuario = input("Qual seu usuario? ")
        if usuario == "R0B3R74":
            print("Usuario valido, digite sua senha: ")
            senha = input("Por favor qual sua senha? ")    
            if senha == "senha123":
                print("Login efetuado com sucesso! ")
            else:
                print("Senha invalida, excedeu o limite de tentativas ")
                print(f"Seu ip e {endereço_da_maquina} foi bloqueado temporariamente ")
        else:
            print("Usuario invalido, excedeu o limite de tentativas ")
            print(f"Seu ip e {endereço_da_maquina} foi bloqueado temporariamente ")
else:
    print("Usuario invalido, tente novamente! ")
    usuario = input("Qual seu usuario? ")
    if usuario == "R0B3R74":
        print("Usuario valido, digite sua senha: ")
        senha = input("Por favor qual sua senha? ")    
        if senha == "senha123":
            print("Login efetuado com sucesso! ")
        else:
            print("Senha invalida, excedeu limite de tentativa ")
            print(f"Seu ip {endereço_da_maquina} foi bloqueado temporariamente ")

    else:
        print("Usuario invalido, excedeu limite de tentativa ")
        print(f"Seu ip {endereço_da_maquina} foi bloqueado temporariamente ")


