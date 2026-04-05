import requests
import re
import sys

def download_wetransfer(url, output_file):
    session = requests.Session()

    # 1. Obter a página inicial para pegar tokens
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    }
    response = session.get(url, headers=headers)
    if response.status_code != 200:
        print(f"Failed to get URL: {response.status_code}")
        return False

    html = response.text

    # Extrair os dados necessários (depende da estrutura atual da página, pode falhar se o site mudou muito, mas vale tentar)
    # Procurar pela API do WeTransfer
    print("Tentando usar api publica do wetransfer ou pacote unoffcial")

download_wetransfer(sys.argv[1], sys.argv[2])
