import os
import shutil
from transformers import pipeline

# Caminho da pasta que você quer organizar
pasta_origem = "C:/Users/Bruno/Downloads"  # Altere para o seu caminho

# Categorias que vamos usar
categorias = ["imagem", "documento", "planilha", "áudio", "vídeo", "código", "outro"]

# Cria subpastas se não existirem
for cat in categorias:
    caminho = os.path.join(pasta_origem, cat.capitalize())
    os.makedirs(caminho, exist_ok=True)

# Carrega o modelo de classificação zero-shot
print("Carregando modelo de IA...")
classificador = pipeline("zero-shot-classification", model="typeform/distilbert-base-uncased-mnli")

# Função IA para classificar pelo nome do arquivo
def classificar_por_nome_ia(nome_arquivo):
    resultado = classificador(nome_arquivo, categorias)
    return resultado["labels"][0]  # Retorna a melhor categoria

# Organiza os arquivos
print("Organizando arquivos com IA...")
for nome_arquivo in os.listdir(pasta_origem):
    caminho_completo = os.path.join(pasta_origem, nome_arquivo)

    # Ignora pastas
    if os.path.isfile(caminho_completo):
        categoria = classificar_por_nome_ia(nome_arquivo)
        pasta_destino = os.path.join(pasta_origem, categoria.capitalize())

        try:
            shutil.move(caminho_completo, os.path.join(pasta_destino, nome_arquivo))
            print(f"Movido: {nome_arquivo} → {categoria.capitalize()}")
        except Exception as e:
            print(f"Erro ao mover {nome_arquivo}: {e}")

print("\nOrganização concluída com sucesso!")
