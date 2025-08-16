import os
import shutil

# Caminho da pasta que você quer organizar
pasta_origem = "C:/Users/Bruno/Downloads"  # Altere para o seu caminho

# Dicionário com categorias e extensões
tipos_arquivos = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif"],
    "Documentos": [".pdf", ".docx", ".txt"],
    "Planilhas": [".xlsx", ".csv"],
}

# Criar as pastas se não existirem
for pasta in tipos_arquivos.keys():
    caminho = os.path.join(pasta_origem, pasta)
    os.makedirs(caminho, exist_ok=True)

# Criar pasta 'Outros'
os.makedirs(os.path.join(pasta_origem, "Outros"), exist_ok=True)

# Verifica cada arquivo na pasta
for nome_arquivo in os.listdir(pasta_origem):
    caminho_completo = os.path.join(pasta_origem, nome_arquivo)

    # Ignora pastas
    if os.path.isfile(caminho_completo):
        nome, extensao = os.path.splitext(nome_arquivo)
        encontrado = False

        # Verifica a qual tipo pertence
        for categoria, extensoes in tipos_arquivos.items():
            if extensao.lower() in extensoes:
                destino = os.path.join(pasta_origem, categoria, nome_arquivo)
                shutil.move(caminho_completo, destino)
                encontrado = True
                break

        # Se não encontrou nenhuma categoria
        if not encontrado:
            destino = os.path.join(pasta_origem, "Outros", nome_arquivo)
            shutil.move(caminho_completo, destino)

print("Organização concluída com sucesso!")  