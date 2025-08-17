contador = 0

def incrementar_contador():
    global contador  
    contador += 1  
    mensagem = "Contador atualizado!"  
    print(f"{mensagem} O valor do contador é: {contador}")


incrementar_contador()


try:
    print(mensagem) 
except NameError as e:
    print(f"Erro: {e}")