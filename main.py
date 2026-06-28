# Aqui você importa a função que está no outro arquivo
from gerador import gerar_senha

if __name__ == "__main__": 
    print("=== Gerador de Senhas ===")
    tamanho = int(input("Digite o tamanho da senha: "))
    senha = gerar_senha(tamanho)
    print(f"Sua senha gerada é {senha}")