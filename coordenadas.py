# coordenadas.py

# --- Configurações Gerais ---
texto_prompet = "Quiz repostas corretas e rapidas (retorna apenas a alternativa e o texto dela)"
tempo_resp_image = 0.5  # Tempo curto para carregar imagem/colar
tempo_resp_text = 1.5   # Tempo padrão de espera
fim_tela_scroll = "end" # Tecla para ir ao fim da tela

# --- Apps e Navegação ---
posicoes_apps = {
    "navegador": (895, 886),
    "vscode": (850, 887),
    "fmu_clique": (408, 878),
    "inicio_navegador": (280, 47) # Botão home/início do navegador
}

# Configuração da FMU (Aba específica)
fmu_aba_atalho = ["ctrl", "3"] 

# --- Inteligências Artificiais ---
# Estrutura: 'nome': {'url': '', 'primeiro_acesso': (x,y), 'chat': (x,y), 'enviar': (x,y), 'fim_tela': (x,y)}

IAS = {
    "gemini": {
        "url": "https://gemini.google.com/app",
        "primeiro_acesso": (432, 377), # gemini
        "chat": (641, 721),
        "enviar": (1305, 778),
        "fim_tela": (453, 407),
        "atalho_aba": "1"
    },
    "chatgpt": {
        "url": "https://chatgpt.com/",
        "primeiro_acesso": (522, 375), # chatgpt
        "chat": (629, 798),
        "enviar": (1286, 792),
        "fim_tela": (433, 365),
        "atalho_aba": "2"
    },
    "copilot": {
        "url": "https://copilot.microsoft.com/",
        "primeiro_acesso": (603, 368), # copilot
        "chat": (521, 743),
        "enviar": (1165, 784),
        "fim_tela": (374, 361),
        "atalho_aba": "3"
    },
    "deepseek": { # Corrigi a grafia de deepspeek para deepseek
        "url": "https://chat.deepseek.com/",
        "primeiro_acesso": (558, 369), # deepseek
        "chat": (608, 733),
        "enviar": (1288, 798),
        "fim_tela": (471, 368),
        "atalho_aba": "4"
    },
    "qwen": {
        "url": "https://chat.qwen.ai/",
        "primeiro_acesso": (436, 323), # qwen
        "chat": (592, 730),
        "enviar": (1306, 794),
        "fim_tela": (443, 381),
        "atalho_aba": "5"
    }
}