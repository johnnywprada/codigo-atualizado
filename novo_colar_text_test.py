import pyautogui
import time
import pyperclip

# --- CONFIGURAÇÕES ---
PAUSE_TROCA_ABA = 0.5  # Tempo para o navegador trocar a aba
PAUSE_CARREGAR = 15    # Tempo para esperar as IAs responderem (o "sleep" chato, mas necessário)
PAUSE_CURTO = 0.5      # Pausa entre cliques rápidos

# Coordenadas do Consolidador (DeepSeek na aba 7 - conforme seu código original)
CONSOLIDATOR_TAB = "7"
DEEPSEEK_CHAT_AREA = (550, 589) # Onde clica para focar
DEEPSEEK_ENTER = (1169, 657)    # Onde envia

# DICIONÁRIO DE CONFIGURAÇÃO DAS IAS
# Estrutura: "Nome": {"aba": "N", "chat": (x,y), "enviar": (x,y), "fim_msg": (x,y), "copiar": (x,y)}
ias = {
    "GEMINI": {
        "aba": "1", "chat": (596, 579), "enviar": (1183, 635), 
        "fim_msg": (418, 374), "copiar": (613, 489)
    },
    "CHATGPT": {
        "aba": "2", "chat": (432, 655), "enviar": (1171, 664), 
        "fim_msg": (381, 324), "copiar": (437, 475)
    },
    "COPILOT": {
        "aba": "3", "chat": (443, 595), "enviar": (1044, 644), 
        "fim_msg": (285, 346), "copiar": (466, 525)
    },
    "DEEPSEEK": {
        "aba": "4", "chat": (550, 589), "enviar": (1169, 657), 
        "fim_msg": (391, 291), "copiar": (442, 520)
    },
    "QWEN": {
        "aba": "5", "chat": (529, 580), "enviar": (1186, 656), 
        "fim_msg": (392, 237), "copiar": (459, 416)
    }
}

# --- INÍCIO DO PROCESSO ---

# 1. Clicar no navegador (garantir foco)
navegador = (288, 745)
pyautogui.click(navegador)
time.sleep(PAUSE_CURTO)

# --- FASE 1: ENVIAR PERGUNTAS ---
print("--- Iniciando Envio ---")

# O texto da pergunta JÁ DEVE estar na área de transferência antes de rodar o script
# Ou você pode definir aqui: pyperclip.copy(texto_da_prova)

for nome, dados in ias.items():
    print(f"Enviando para {nome}...")
    pyautogui.hotkey("ctrl", dados["aba"])
    time.sleep(PAUSE_TROCA_ABA)
    
    pyautogui.click(dados["chat"])
    pyautogui.hotkey("ctrl", "v")
    time.sleep(PAUSE_CURTO)
    pyautogui.click(dados["enviar"])

# --- FASE 2: AGUARDAR RESPOSTAS ---
print(f"Aguardando {PAUSE_CARREGAR} segundos para as respostas...")
time.sleep(PAUSE_CARREGAR)

# --- FASE 3: COLETAR E CONSOLIDAR ---
print("--- Reiniciando Coleta com Lógica Segura ---")

for nome, dados in ias.items():
    # 1. No Consolidador: Escreve quem é a próxima IA
    pyautogui.hotkey("ctrl", CONSOLIDATOR_TAB)
    time.sleep(PAUSE_TROCA_ABA)
    pyautogui.click(DEEPSEEK_CHAT_AREA)
    
    cabecalho = f"Resposta do {nome} É:\n"
    pyperclip.copy(cabecalho)
    pyautogui.hotkey("ctrl", "v")
    # Não dá enter ainda, só prepara o terreno
    pyautogui.hotkey("shift", "enter")
    
    # 2. Vai na IA buscar a resposta
    pyautogui.hotkey("ctrl", dados["aba"])
    time.sleep(PAUSE_TROCA_ABA)
    
    pyautogui.click(dados["fim_msg"])
    pyautogui.press("end")
    time.sleep(0.5)
    pyautogui.click(dados["copiar"]) # Copiou para o clipboard
    time.sleep(0.5)
    
    # 3. Volta no Consolidador e cola a resposta
    pyautogui.hotkey("ctrl", CONSOLIDATOR_TAB)
    time.sleep(PAUSE_TROCA_ABA)
    # pyautogui.click(DEEPSEEK_CHAT_AREA)
    pyautogui.hotkey("ctrl", "v")
    pyautogui.hotkey("shift", "enter")
    pyautogui.hotkey("shift", "enter") # Espaço para a próxima

# --- FASE FINAL: ENVIAR PARA CONSOLIDAR ---
pyautogui.click(DEEPSEEK_ENTER)

# Voltar para FMU (Seu código original)
fmu_navegador = (328, 741)
pyautogui.click(fmu_navegador)